---
title: "Media Editor ffmpeg Build Licences"
description: "One licence text per pinned ffmpeg build, one file per platform."
trigger_phrases:
  - "ffmpeg build licences"
  - "pinned ffmpeg licence"
---

# ffmpeg Build Licences

> The licence of each pinned ffmpeg build, one file per platform.

---

## 1. OVERVIEW

Each platform's bundle carries its own ffmpeg build, and each build has its own licence. A file here is named `<platform>-LICENSE.txt`, such as `darwin-arm64-LICENSE.txt`.

The bundle build leaves this folder out of the bundle. It copies only the file for the platform being built, as `licenses/ffmpeg-LICENSE.txt`. `media_setup_ffmpeg` copies the same file beside an ffmpeg it installs.

| File | Platform |
| --- | --- |
| `darwin-arm64-LICENSE.txt` | macOS on Apple silicon |
| `darwin-x64-LICENSE.txt` | macOS on Intel |
| `linux-arm64-LICENSE.txt` | Linux on ARM |
| `linux-x64-LICENSE.txt` | Linux on x64 |
| `win32-x64-LICENSE.txt` | Windows on x64 |

---

## 2. USAGE

Replace a platform's file whenever its pinned build changes, so the licence always matches the build it ships with.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../README.md`](../README.md) | The other third-party licences |
