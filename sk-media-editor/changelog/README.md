---
title: "Media Editor Changelog"
description: "Release notes for the sk-media-editor skill, one file per version."
trigger_phrases:
  - "media editor changelog"
  - "sk-media-editor release notes"
---

# Changelog

> Release notes for the `sk-media-editor` skill, one file per version.

---

## 1. OVERVIEW

Each release gets one file named after its version, such as `v1.1.0.0.md`. Releases before `v1.0.0.0` are pre-releases. The files follow `sk-create-changelog` in the Skilled repository: a short summary, a list of changes and an upgrade note.

---

## 2. CONTENTS

| File | Release |
| --- | --- |
| [`v1.1.3.0.md`](./v1.1.3.0.md) | safer packages inside the extension |
| [`v1.1.2.0.md`](./v1.1.2.0.md) | A plain opening for `AGENTS.md` |
| [`v1.1.1.0.md`](./v1.1.1.0.md) | plain words are the only way in |
| [`v1.1.0.0.md`](./v1.1.0.0.md) | The skill moves off MCP and asks before it writes |
| [`v1.0.0.0.md`](./v1.0.0.0.md) | Readable names and a tidy export folder |
| [`v0.8.0.0.md`](./v0.8.0.0.md) | Tool groups and the router contract |
| [`v0.7.0.0.md`](./v0.7.0.0.md) | One media folder |
| [`v0.6.0.0.md`](./v0.6.0.0.md) | Tools first, then ffmpeg, then advice |
| [`v0.5.3.0.md`](./v0.5.3.0.md) | The referral rule sits in the skill prompt |
| [`v0.5.2.0.md`](./v0.5.2.0.md) | Generation boundaries share one failure |
| [`v0.5.1.0.md`](./v0.5.1.0.md) | Find the input and name no generator |
| [`v0.4.0.0.md`](./v0.4.0.0.md) | Exact commands and one Project kernel |
| [`v0.3.0.0.md`](./v0.3.0.0.md) | Down MCP servers fall back to ffmpeg |
| [`v0.2.1.0.md`](./v0.2.1.0.md) | The kernel and README match the skill |
| [`v0.2.0.0.md`](./v0.2.0.0.md) | The skill folder settles its name |
| [`v0.1.0.0.md`](./v0.1.0.0.md) | Both runtimes share one brain |

---

## 3. USAGE

Add a file for each release. Check the shape from the Skilled repository root:

```bash
python3 .skilled/skills/sk-doc/sk-create-changelog/scripts/check_changelog_shape.py "<path to this folder>"/v*.md
```

Expected output: one `PASS` line per file and `fail=0` in the summary.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../README.md`](../README.md) | The skill README |
| [Skilled](https://github.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops) | The framework whose changelog standard these files follow |
