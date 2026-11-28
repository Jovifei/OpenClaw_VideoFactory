# Feishu / Lark CLI integration

> **Scope: Phase 2 only.** Phase 1 local topic/reference-video creation does
> not require, start, configure or test OpenClaw, Feishu, lark-cli, Gateway,
> Binding or Cron. This document becomes active only after the local video
> factory is proven and Jovi separately authorizes Feishu integration.

## Selected project

Official repository: `larksuite/cli`.

It is used as a controlled tool layer for Codex/OpenClaw. It does not replace the OpenClaw Feishu channel.

## Enabled skill subset

- `lark-shared`
- `lark-im`
- `lark-event`
- `lark-drive` (optional)
- `lark-doc` (optional)
- `lark-markdown` (optional)
- local wrapper: `feishu-video-factory-operator`

## Message flow

```text
Feishu message/file
  → OpenClaw Feishu channel
  → sender/chat allowlist
  → command parser or reference-video ingest
  → video factory job

Video factory result
  → delivery directory
  → lark-cli im +messages-send
  → Feishu private chat/group
```

## Avoiding duplicate event consumption

OpenClaw is the primary inbound channel. `lark-cli event consume` is only used if:

- OpenClaw cannot expose a required attachment event;
- debugging event payloads;
- a dedicated, deduplicated listener is explicitly configured.

Every inbound message is deduplicated by `message_id`.

## Delivery artifacts

- topic card: Markdown message;
- cover: image;
- final video: video plus cover;
- long logs: file or exact text;
- quality report: Markdown summary plus JSON file where useful.

## Security

- Use bot identity by default.
- Keep credentials in SecretRef or the OS keychain.
- Use relative paths.
- Use dry-run for new flows.
- Use idempotency keys.
- Never auto-confirm high-risk writes.
