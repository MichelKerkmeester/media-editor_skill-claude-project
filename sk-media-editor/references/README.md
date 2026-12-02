---
title: "Media Editor References"
description: "The workflow references for the tools, the command line, image, video and audio operations, setup, routing and the conversation flow."
trigger_phrases:
  - "media editor references"
  - "media editor skill references"
---

# References

> How each part of the skill works, one topic per file.

---

## 1. OVERVIEW

These files hold the workflow: which tool does what, how to run it and what to say. `../ROUTER.md` loads the ones a request needs.

| File | What it covers |
| --- | --- |
| [`cli.md`](./cli.md) | Running the tools through the `media-editor` command, with the health check, exit codes and the fallback |
| [`tools.md`](./tools.md) | The 40 tools by group, the 15 error codes and the settings |
| [`image-operations.md`](./image-operations.md) | The eight image tools, then the ffmpeg commands for the same operations |
| [`video-and-audio-operations.md`](./video-and-audio-operations.md) | The video and audio tools, then the ffmpeg commands for the same operations |
| [`setup.md`](./setup.md) | Guided setup of the extension, the command and ffmpeg |
| [`media-framework.md`](./media-framework.md) | The MEDIA method and its quality gates |
| [`interactive-intelligence.md`](./interactive-intelligence.md) | Conversation flow, state and response templates |
| [`router-contract.md`](./router-contract.md) | The Smart Router as running Python, the algorithm the route fixtures check |

---

## 2. USAGE

Change a reference and its Claude Project mirror together, as `../../SYNC.md` describes. Keep recipes in `../assets/`, so a reference stays about the workflow.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../assets/README.md`](../assets/README.md) | The recipes these references point to |
| [`../SKILL.md`](../SKILL.md) | The rules these references serve |
