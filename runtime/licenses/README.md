---
title: "Media Editor Third-Party Licences"
description: "The licence texts of the third-party code and builds the Media Editor runtime ships."
trigger_phrases:
  - "media editor licences"
  - "third party licences"
---

# Licences

> The licence of each third-party package and ffmpeg build the runtime carries.

---

## 1. OVERVIEW

Each file here is the full licence text of one dependency the runtime ships. The bundle build copies this folder into every `.mcpb` bundle, apart from `ffmpeg-builds/`. It then adds three files for the one build that bundle carries: `ffmpeg-LICENSE.txt`, `ffmpeg-SOURCE.md` and `node-modules.txt`.

| File | Covers |
| --- | --- |
| `ffmpeg-static-LICENSE.txt` | The `ffmpeg-static` package |
| `ffprobe-static-LICENSE.txt` | The `ffprobe-static` package |
| `libvips-LICENSE.txt` | libvips, the image library inside `sharp` |
| `mcp-sdk-LICENSE.txt` | The Model Context Protocol SDK |
| `sharp-LICENSE.txt` | The `sharp` image package |
| `zod-LICENSE.txt` | The `zod` schema package |

---

## 2. STRUCTURE

```text
licenses/
├── ffmpeg-builds/   one licence per pinned ffmpeg build, by platform
└── *-LICENSE.txt    one licence per dependency
```

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`ffmpeg-builds/README.md`](./ffmpeg-builds/README.md) | The per-platform ffmpeg build licences |
| [`../THIRD_PARTY_NOTICES`](../THIRD_PARTY_NOTICES) | The combined notices file |
| [`../README.md`](../README.md) | The runtime package |
