"""Check local Markdown links, heading anchors and docs index coverage offline."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit


ENTRYPOINTS = ('README.md', 'START_HERE_CODEX.md', 'MUST_RUN.md', 'AGENTS.md',
               'tasks/todo.md', 'tasks/lessons.md', 'handoff/codex/CURRENT_HANDOFF.md')


def visible_lines(text: str):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if marker:
            run = marker[1]
            if fence is None:
                fence = run
            elif run[0] == fence[0] and len(run) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield number, line


def links(text: str):
    lines = [(number, re.sub(r'(`+).*?\1', '', line)) for number, line in visible_lines(text)]
    definitions = {}
    for number, line in lines:
        match = re.match(r'^\s*\[([^\]]+)\]:\s*(<[^>]+>|\S+)', line)
        if match:
            definitions[match[1].casefold()] = match[2].strip('<>')
            yield number, match[2].strip('<>')
    for number, line in lines:
        if re.match(r'^\s*\[[^\]]+\]:', line):
            continue
        for match in re.finditer(r'!?\[[^\]\n]*\]\((<[^>]+>|[^\s()]*(?:\([^()]*\)[^\s()]*)*)(?:\s+"[^"]*")?\)', line):
            yield number, match[1].strip('<>')
        for match in re.finditer(r'\[([^\]]+)\]\[([^\]]*)\]', line):
            label = (match[2] or match[1]).casefold()
            if label not in definitions:
                yield number, 'missing-reference:' + label


def anchors(text: str) -> set[str]:
    result, counts = set(), {}
    for _, line in visible_lines(text):
        match = re.match(r'^\s{0,3}#{1,6}\s+(.+?)(?:\s+#+\s*)?$', line)
        if not match:
            continue
        heading = re.sub(r'<[^>]+>', '', match[1]).lower()
        slug = ''.join(c for c in heading if c in '-_ ' or unicodedata.category(c)[0] in 'LN')
        slug = slug.replace(' ', '-')
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug + (f'-{count}' if count else ''))
    result.update(re.findall(r'<(?:a|span)\b[^>]*(?:id|name)=["\']([^"\']+)', text))
    return result


def check(root: Path) -> dict:
    root = root.resolve()
    docs = sorted((root / 'docs').rglob('*.md'))
    files = sorted(set(docs + [root / p for p in ENTRYPOINTS if (root / p).is_file()]))
    errors, edges = [], {}
    if not (root / 'docs/README.md').is_file():
        errors.append({'file': 'docs/README.md', 'line': 1, 'reason': 'missing docs index'})
    anchor_cache = {}
    checked = 0
    for source in files:
        edges[source] = set()
        for line, target in links(source.read_text(encoding='utf-8-sig')):
            parts = urlsplit(target)
            if parts.scheme == 'missing-reference':
                errors.append({'file': source.relative_to(root).as_posix(), 'line': line, 'target': target, 'reason': 'undefined reference'})
                continue
            if parts.scheme or parts.netloc:
                continue
            checked += 1
            path = unquote(parts.path)
            destination = ((root / path.lstrip('/')) if path.startswith('/') else (source.parent / path)).resolve() if path else source
            reason = None
            if not destination.is_relative_to(root):
                reason = 'outside repository'
            elif not destination.exists():
                reason = 'missing target'
            else:
                edges[source].add(destination)
                if parts.fragment and destination.suffix.lower() == '.md':
                    if destination not in anchor_cache:
                        anchor_cache[destination] = anchors(destination.read_text(encoding='utf-8-sig'))
                    if unquote(parts.fragment) not in anchor_cache[destination]:
                        reason = 'missing heading anchor'
            if reason:
                errors.append({'file': source.relative_to(root).as_posix(), 'line': line, 'target': target, 'reason': reason})
    reachable, pending = set(), [root / 'docs/README.md']
    while pending:
        source = pending.pop()
        if source in reachable:
            continue
        reachable.add(source)
        pending.extend(edges.get(source, set()) - reachable)
    for path in docs:
        if path not in reachable:
            errors.append({'file': path.relative_to(root).as_posix(), 'line': 1, 'reason': 'not reachable from docs/README.md'})
    return {'status': 'FAIL' if errors else 'PASS', 'markdown_files': len(files),
            'docs_files': len(docs), 'local_links_checked': checked, 'errors': errors,
            'external_urls': 'NOT_CHECKED_OFFLINE'}


def check_package(root: Path) -> list[dict]:
    tracked = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z']).decode('utf-8').split('\0')[:-1]
    manifest = (root / 'FILE_MANIFEST.txt').read_text(encoding='utf-8-sig').splitlines()
    errors = []
    if sorted(tracked) != manifest:
        errors.append({'file': 'FILE_MANIFEST.txt', 'reason': 'tracked file list mismatch'})
    for path in (root / 'docs').rglob('*.md'):
        if path.relative_to(root).as_posix() not in tracked:
            errors.append({'file': path.relative_to(root).as_posix(), 'reason': 'document not tracked; local-only success is insufficient'})
    checksums = (root / 'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines()
    expected_paths = set(tracked) - {'SHA256SUMS.txt'}
    seen = set()
    for line in checksums:
        digest, separator, path = line.partition('  ')
        if not separator or path in seen or path not in expected_paths:
            errors.append({'file': 'SHA256SUMS.txt', 'reason': 'invalid/duplicate checksum entry', 'target': path})
            continue
        seen.add(path)
        target = root / path
        if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != digest:
            errors.append({'file': 'SHA256SUMS.txt', 'reason': 'checkout checksum mismatch', 'target': path})
    if seen != expected_paths:
        errors.append({'file': 'SHA256SUMS.txt', 'reason': 'checksum coverage mismatch'})
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--report', type=Path)
    parser.add_argument('--check-package', action='store_true', help='also verify staged tracked list and checkout checksums')
    args = parser.parse_args()
    report = check(args.root)
    if args.check_package:
        report['errors'].extend(check_package(args.root.resolve()))
        report['status'] = 'FAIL' if report['errors'] else 'PASS'
        report['package'] = 'CHECKED'
    if args.report:
        target = args.report.resolve()
        if not target.is_relative_to(args.root.resolve()):
            parser.error('report must be inside the project')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False))
    return int(bool(report['errors']))


if __name__ == '__main__':
    raise SystemExit(main())
