---
title: "Media Editor: Feature Catalog"
description: "Unified current-state inventory of the Media Editor tools, runtime interfaces, package behavior, and quality gates."
last_updated: "2026-10-04"
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Media Editor"
  - "media editing tools"
  - "feature catalog"
---

# Media Editor: Feature Catalog

## Overview

The Media Editor edits, converts and optimizes existing image, video and audio files. A terminal agent, the Media Editor skill or a Claude Project drives it through the media-editor command, an MCP server or local ffmpeg.

| Category | Features | Details |
|---|---|---|
| [Image tools](#image-tools) | 8 | [features--image-tools.md](features--image-tools.md) |
| [Audio tools](#audio-tools) | 6 | [features--audio-tools.md](features--audio-tools.md) |
| [Video format tools](#video-format-tools) | 11 | [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md), [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md) |
| [Video editing tools](#video-editing-tools) | 9 | [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md), [features--video-editing-tools-overlays.md](features--video-editing-tools-overlays.md) |
| [Media utility tools](#media-utility-tools) | 6 | [features--media-utility-tools.md](features--media-utility-tools.md) |
| [Shared tool behavior](#shared-tool-behavior) | 7 | [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md) |
| [Command line](#command-line) | 4 | [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md) |
| [Distribution](#distribution) | 4 | [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md) |
| [Skill behavior](#skill-behavior) | 5 | [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md) |
| [Project behavior](#project-behavior) | 4 | [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md) |
| [Quality gates](#quality-gates) | 5 | [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md) |

---

## Image tools

| Feature | What it does |
|---|---|
| [Image resize](features--image-tools.md#image-resize) | Makes one image a chosen width, height, or both and saves one new file. |
| [Image convert](features--image-tools.md#image-convert) | Changes one image to jpeg, png, webp, or avif, with quality and byte-size limits. |
| [Image crop](features--image-tools.md#image-crop) | Cuts one rectangular region out of an image, inside the image bounds. |
| [Image compress](features--image-tools.md#image-compress) | Shrinks one jpeg, png, webp, or avif image in its own format. |
| [Image rotate](features--image-tools.md#image-rotate) | Turns one image by an angle in degrees and fills new corners with a background colour. |
| [Image flip](features--image-tools.md#image-flip) | Mirrors one image horizontally, vertically, or both ways without changing its size. |
| [Image probe](features--image-tools.md#image-probe) | Reads the properties of one image and can return a small JPEG preview. |
| [Image batch resize](features--image-tools.md#image-batch-resize) | Resizes one image into one to twenty listed sizes in a single call. |

---

## Audio tools

| Feature | What it does |
|---|---|
| [Audio extract](features--audio-tools.md#audio-extract) | Extracts the audio track from a video or audio file into a file of its own. |
| [Audio convert](features--audio-tools.md#audio-convert) | Changes the container of one audio file. |
| [Audio convert properties](features--audio-tools.md#audio-convert-properties) | Changes an audio file's container and can set its bitrate, sample rate and channel count. |
| [Audio set bitrate](features--audio-tools.md#audio-set-bitrate) | Re-encodes one audio file at a target bitrate. |
| [Audio set sample rate](features--audio-tools.md#audio-set-sample-rate) | Re-encodes one audio file at a target sample rate. |
| [Audio set channels](features--audio-tools.md#audio-set-channels) | Re-encodes one audio file at a target channel count. |

---

## Video format tools

| Feature | What it does |
|---|---|
| [Video convert](features--video-format-tools-video-properties.md#video-convert) | Changes the container of one video, trying a stream copy first and re-encoding both streams only when the new container rejects the copy. |
| [Video convert properties](features--video-format-tools-audio-properties.md#video-convert-properties) | Changes a video's container and can set its resolution, codecs, bitrates, frame rate and audio properties. |
| [Video set resolution](features--video-format-tools-video-properties.md#video-set-resolution) | Scales one video to a target picture size, given as a width and height or as a single height. |
| [Video set codec](features--video-format-tools-video-properties.md#video-set-codec) | Re-encodes the picture of one video as libx264, libx265 or libvpx-vp9. |
| [Video set bitrate](features--video-format-tools-video-properties.md#video-set-bitrate) | Re-encodes the picture of one video at a target bitrate from 1k to 100M. |
| [Video set frame rate](features--video-format-tools-video-properties.md#video-set-frame-rate) | Re-encodes the picture of one video at a target frame rate above 0 and at most 240. |
| [Video set aspect ratio](features--video-format-tools-video-properties.md#video-set-aspect-ratio) | Fits one video to a target width-to-height ratio by padding or by cropping. |
| [Video set audio codec](features--video-format-tools-audio-properties.md#video-set-audio-codec) | Re-encodes the audio track of one video as aac, libmp3lame or libopus and copies the picture when it can. |
| [Video set audio bitrate](features--video-format-tools-audio-properties.md#video-set-audio-bitrate) | Re-encodes the audio track of one video at a target bitrate and copies the picture when it can. |
| [Video set audio sample rate](features--video-format-tools-audio-properties.md#video-set-audio-sample-rate) | Re-encodes the audio track of one video at a target sample rate in hertz and copies the picture when it can. |
| [Video set audio channels](features--video-format-tools-audio-properties.md#video-set-audio-channels) | Re-encodes the audio track of one video at a target channel count and copies the picture when it can. |

---

## Video editing tools

| Feature | What it does |
|---|---|
| [Video trim](features--video-editing-tools-timeline.md#video-trim) | Cuts one video to the span between a start time and an end time. |
| [Video concat](features--video-editing-tools-timeline.md#video-concat) | Joins two or more videos into one file in the order they are given. |
| [Video set speed](features--video-editing-tools-timeline.md#video-set-speed) | Changes how fast a video plays, with the audio tempo following the same factor. |
| [Video add subtitles](features--video-editing-tools-overlays.md#video-add-subtitles) | Burns a SubRip subtitle file into a video and writes one new MP4 file. |
| [Video add text overlay](features--video-editing-tools-overlays.md#video-add-text-overlay) | Draws timed text overlays over a video and writes one new MP4 file. |
| [Video add image overlay](features--video-editing-tools-overlays.md#video-add-image-overlay) | Places one scaled image over a video for a time span and writes one new MP4 file. |
| [Video add b roll](features--video-editing-tools-overlays.md#video-add-b-roll) | Overlays timed clips onto a main video with optional fades and writes one new MP4 file. |
| [Video add fade](features--video-editing-tools-timeline.md#video-add-fade) | Adds one fade from black at the start or one fade to black at the end of a video. |
| [Video hls ladder](features--video-editing-tools-timeline.md#video-hls-ladder) | Encodes one video into an HLS ladder of playlists and segments for streaming. |

---

## Media utility tools

| Feature | What it does |
|---|---|
| [Media health](features--media-utility-tools.md#media-health) | Reports the server version, the binaries found, their encoders and filters and the folders and limits in effect. |
| [Media probe](features--media-utility-tools.md#media-probe) | Reads container and stream metadata of one image, audio or video file with ffprobe and returns a small JPEG frame when preview is on. |
| [Media rename](features--media-utility-tools.md#media-rename) | Gives one file inside the export folder a readable name slugged to lowercase words joined by hyphens and never overwrites an existing file. |
| [Media repair](features--media-utility-tools.md#media-repair) | Diagnoses a damaged video or audio file with ffprobe and rewrites it by remux, reencode or an automatic copy with re-encode fallback. |
| [Media remove silence](features--media-utility-tools.md#media-remove-silence) | Finds silent stretches in an audio or video file and keeps the loud parts, so the result plays back to back. |
| [Media setup ffmpeg](features--media-utility-tools.md#media-setup-ffmpeg) | Finds ffmpeg and ffprobe and downloads a pinned build of a missing one after the user consents to the planned download. |

---

## Shared tool behavior

| Feature | What it does |
|---|---|
| [Output naming](features--project-shared-behavior-and-quality.md#output-naming) | Media Editor derives stable output names from the input and operation or from a name the caller supplies. |
| [Output placement](features--project-shared-behavior-and-quality.md#output-placement) | Writing tools place one result in the export root and can group multi-file results in numbered folders. |
| [Path guard and allowed folders](features--project-shared-behavior-and-quality.md#path-guard-and-allowed-folders) | Media Editor resolves input files only inside configured allowed roots and checks them again before a process uses them. |
| [Error codes and result shape](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape) | Successful calls return a structured result with tool, outputs, warnings and elapsedMs while failures carry a code, message and details object. |
| [Persistent probe cache](features--project-shared-behavior-and-quality.md#persistent-probe-cache) | Probe results are cached under the configured data folder and reused only when the binary identity still matches. |
| [Preview image](features--project-shared-behavior-and-quality.md#preview-image) | Probe tools can return a small JPEG preview for image and video input, scaled inside a 512-pixel longest edge. |
| [FFmpeg resolution and pinned builds](features--project-shared-behavior-and-quality.md#ffmpeg-resolution-and-pinned-builds) | Media Editor finds ffmpeg and ffprobe through configured, bundled, installed and system candidates and keeps pinned build metadata for supported platforms. |

---

## Command line

| Feature | What it does |
|---|---|
| [Media editor command](features--command-line-distribution-and-skill.md#media-editor-command) | Runs the Media Editor tools from the terminal: list the tools, print one schema, check health or run one tool. |
| [Argument input](features--command-line-distribution-and-skill.md#argument-input) | Takes a tool call's JSON arguments from exactly one of --args, --args-file or standard input. |
| [Runtime options](features--command-line-distribution-and-skill.md#runtime-options) | Sets the allowed folders, the output folder, the data folder and the timeout of one CLI process. |
| [Stdout contract exit codes and signal cleanup](features--command-line-distribution-and-skill.md#stdout-contract-exit-codes-and-signal-cleanup) | Writes one JSON result to stdout, sends logs to stderr and returns a distinct exit code for each outcome. |

---

## Distribution

| Feature | What it does |
|---|---|
| [MCP server entry](features--command-line-distribution-and-skill.md#mcp-server-entry) | Starts the runtime tool roster as an MCP server on stdio for hosts that speak the MCP protocol. |
| [Claude Desktop extension bundle](features--command-line-distribution-and-skill.md#claude-desktop-extension-bundle) | Packages the MCP server with its pinned ffmpeg and ffprobe build as a Claude Desktop extension. |
| [Claude Code plugin](features--command-line-distribution-and-skill.md#claude-code-plugin) | Ships the Media Editor skill and CLI shims into Claude Code without an MCP server registration. |
| [Bundle and plugin build scripts](features--command-line-distribution-and-skill.md#bundle-and-plugin-build-scripts) | Builds the Desktop extension bundles and the Claude Code plugin and runs the tests on pinned binaries. |

---

## Skill behavior

| Feature | What it does |
|---|---|
| [Skill route order](features--command-line-distribution-and-skill.md#skill-route-order) | Tries the media-editor command first, then hand-written ffmpeg guidance, then advice when neither route can run. |
| [Tool check behavior](features--command-line-distribution-and-skill.md#tool-check-behavior) | Verifies the command or local ffmpeg capabilities before reporting a result and reports a missing binary before processing. |
| [Skill naming and placement gate](features--command-line-distribution-and-skill.md#skill-naming-and-placement-gate) | Asks one question before the first write to confirm output names and one destination for the requested outputs. |
| [Plain-language routing](features--command-line-distribution-and-skill.md#plain-language-routing) | Routes a plain-word request in English or Dutch to image, audio, video, streaming, repair or one question. |
| [Skill export delivery](features--command-line-distribution-and-skill.md#skill-export-delivery) | Delivers the result path after a write, reads the file back when supported and tells a write apart from advice or a refusal. |

---

## Project behavior

| Feature | What it does |
|---|---|
| [Project kernel and knowledge files](features--project-shared-behavior-and-quality.md#project-kernel-and-knowledge-files) | The Claude Project package combines a Custom Instructions kernel with knowledge files for the hosted Project surface. |
| [Desktop extension route](features--project-shared-behavior-and-quality.md#desktop-extension-route) | Claude Desktop connects to the Media Editor MCP server through the extension bundle and supplies its configured allowed and output directories. |
| [Project no-execution truth](features--project-shared-behavior-and-quality.md#project-no-execution-truth) | Without connected tools the Project gives an exact command and check and never claims to edit or save a file. |
| [Project naming and placement gate](features--project-shared-behavior-and-quality.md#project-naming-and-placement-gate) | Before a connected Project tool writes, one question confirms readable names and one output location for the requested files. |

---

## Quality gates

| Feature | What it does |
|---|---|
| [Router contract fixtures and differential](features--project-shared-behavior-and-quality.md#router-contract-fixtures-and-differential) | A benchmark checks how plain requests route against fixtures and compares the contract with the current skill router. |
| [Rule parity script](features--project-shared-behavior-and-quality.md#rule-parity-script) | The rule parity script compares selected skill rules with their Claude Project counterparts and reports parity findings. |
| [Twin divergence grader and report check](features--project-shared-behavior-and-quality.md#twin-divergence-grader-and-report-check) | The grader compares skill and Project scenario outcomes for declared twin pairs and checks the report for reply lint findings. |
| [Parity wrappers](features--project-shared-behavior-and-quality.md#parity-wrappers) | The parity directory exposes Media Editor wrapper commands for shared parity, query, residency and receipt checks. |
| [Runtime test suites and pinned run](features--project-shared-behavior-and-quality.md#runtime-test-suites-and-pinned-run) | The Vitest suites cover runtime modules, server dispatch, every tool family, CLI behavior and package builds, plus a pinned ffmpeg runner. |
