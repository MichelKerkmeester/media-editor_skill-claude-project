---
title: "Media Editor System Spec Track"
description: "The spec folders that built and maintain the Media Editor system. They ship with the repository."
trigger_phrases:
  - "media editor system specs"
  - "system spec track"
---

# System

> The plans and records behind every change to the Media Editor system.

---

## 1. OVERVIEW

Each numbered folder is one piece of work on the system, with its spec, plan, tasks and summary. They ship with the repository, so anyone can read why the system works the way it does.

| Folder | Work |
| --- | --- |
| [`001-media-editor-alignment/`](./001-media-editor-alignment/) | Bringing the system to the packaging standards first proven on Product Owner |
| [`002-media-editor-ffmpeg-fallback/`](./002-media-editor-ffmpeg-fallback/) | An ffmpeg fallback, so a missing tool no longer blocks the work |
| [`003-media-editor-extension/`](./003-media-editor-extension/) | The Media Editor server and its Claude extension |
| [`004-media-editor-tool-alignment/`](./004-media-editor-tool-alignment/) | Aligning the skill and Project with the system's own tools |
| [`005-media-editor-cli-runtime/`](./005-media-editor-cli-runtime/) | The runtime rename, the command-line-only skill and naming hardening |
| [`006-user-guide-and-readme/`](./006-user-guide-and-readme/) | The user guide rewrite and the README alignment |

---

## 2. USAGE

Start a new folder with the next number for new work on the system. Move a finished folder into `z_archive/`.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`z_archive/README.md`](./z_archive/README.md) | Finished system spec folders |
| [`../README.md`](../README.md) | Both spec tracks |
