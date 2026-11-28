from pathlib import Path
import hashlib
import subprocess

from scripts.check_documentation import anchors, check, check_package, links


def document(root: Path, path: str, text: str):
    destination = root / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding='utf-8')


def test_moved_file_reports_old_relative_link(tmp_path):
    document(tmp_path, 'docs/README.md', '[Moved](guides/file.md)\n')
    document(tmp_path, 'docs/guides/file.md', '[Old](../missing.md)\n')
    report = check(tmp_path)
    assert report['status'] == 'FAIL'
    assert report['errors'][0]['target'] == '../missing.md'


def test_heading_unicode_spaces_and_duplicate_anchors(tmp_path):
    document(tmp_path, 'docs/README.md', '[ok](<a file.md#提交步骤>)\n[again](<a file.md#提交步骤-1>)\n')
    document(tmp_path, 'docs/a file.md', '# 提交步骤\n# 提交步骤\n')
    assert check(tmp_path)['status'] == 'PASS'


def test_missing_heading_fails(tmp_path):
    document(tmp_path, 'docs/README.md', '[Wrong](#absent)\n')
    assert check(tmp_path)['errors'][0]['reason'] == 'missing heading anchor'


def test_code_examples_and_external_urls_are_not_local_targets():
    text = '```md\n[Example](not-a-file.md)\n```\n`[Example](not-a-file.md)`\n[Site](https://example.com)'
    assert list(links(text)) == [(5, 'https://example.com')]


def test_unindexed_document_fails(tmp_path):
    document(tmp_path, 'docs/README.md', '# Docs\n')
    document(tmp_path, 'docs/orphan.md', '# Unindexed\n')
    assert check(tmp_path)['errors'][0]['reason'] == 'not reachable from docs/README.md'


def test_reference_link_and_image_are_checked(tmp_path):
    document(tmp_path, 'docs/README.md', '[Guide][g]\n[g]: guide.md\n![Image](missing.png)\n')
    document(tmp_path, 'docs/guide.md', '# Guide\n')
    assert [e['target'] for e in check(tmp_path)['errors']] == ['missing.png']


def test_undefined_reference_fails(tmp_path):
    document(tmp_path, 'docs/README.md', '[Guide][unknown]\n')
    assert check(tmp_path)['errors'][0]['reason'] == 'undefined reference'


def test_link_to_file_with_parentheses(tmp_path):
    document(tmp_path, 'docs/README.md', '[File](guide(old).md)\n')
    document(tmp_path, 'docs/guide(old).md', '# Old\n')
    assert check(tmp_path)['status'] == 'PASS'


def test_heading_inline_code_keeps_anchor_text():
    assert 'use-python-now' in anchors('# Use `python` now\n')


def test_wrong_project_root_cannot_pass(tmp_path):
    assert check(tmp_path)['errors'][0]['reason'] == 'missing docs index'


def test_package_uses_unicode_paths_and_actual_bytes(tmp_path):
    subprocess.run(['git', 'init', '-q', str(tmp_path)], check=True)
    document(tmp_path, 'docs/版本记录.md', 'version\n')
    document(tmp_path, 'FILE_MANIFEST.txt', 'FILE_MANIFEST.txt\nSHA256SUMS.txt\ndocs/版本记录.md\n')
    document(tmp_path, 'SHA256SUMS.txt', '')
    subprocess.run(['git', '-C', str(tmp_path), 'add', '--', '.'], check=True)
    paths = ['FILE_MANIFEST.txt', 'docs/版本记录.md']
    checksums = ''.join(hashlib.sha256((tmp_path / p).read_bytes()).hexdigest() + '  ' + p + '\n' for p in paths)
    (tmp_path / 'SHA256SUMS.txt').write_text(checksums, encoding='utf-8')
    assert check_package(tmp_path) == []
    document(tmp_path, 'docs/local-only.md', 'not staged\n')
    assert check_package(tmp_path)[0]['reason'] == 'document not tracked; local-only success is insufficient'
    (tmp_path / 'docs/local-only.md').unlink()
    (tmp_path / 'docs/版本记录.md').write_text('changed', encoding='utf-8')
    assert check_package(tmp_path)[0]['reason'] == 'checkout checksum mismatch'
