---
title: "Media Editor: Media utility tools"
description: "Feature catalog for the media utility tools category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Media health"
  - "media health"
  - "media_health"
  - "Media probe"
  - "media probe"
  - "media_probe"
  - "Media rename"
  - "media rename"
  - "media_rename"
  - "Media repair"
  - "media repair"
  - "media_repair"
  - "Media remove silence"
  - "media remove silence"
  - "media_remove_silence"
  - "Media setup ffmpeg"
  - "media setup ffmpeg"
  - "media_setup_ffmpeg"
---

# Media Editor: Media utility tools

[All features](feature-catalog.md) · [Media health](#media-health) · [Media probe](#media-probe) · [Media rename](#media-rename) · [Media repair](#media-repair) · [Media remove silence](#media-remove-silence) · [Media setup ffmpeg](#media-setup-ffmpeg)

---

## Media health

Use this to check what the Media Editor can do on this computer before you process a file. It reports the server version, where ffmpeg and ffprobe were found, which encoders and filters they offer, the image engine versions and the folders and limits in effect. It runs without reading any media file and reports local paths.

**Example:** `media-editor health`

### How it works

- The tool takes no arguments.
- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_health`.
- The call succeeds as a report when binaries are missing. Missing ffmpeg or ffprobe is reported in the returned fields.
- Its `nextStep` field names `media_setup_ffmpeg` when a binary is missing and is null otherwise, so the command line and MCP clients read the same next step.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

### Limits

- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/health.ts](../../../runtime/src/tools/media/health.ts) | Code | Registers the tool schema and builds the report. |
| [src/core/capabilities.ts](../../../runtime/src/core/capabilities.ts) | Code | Lists the encoders and filters each binary offers. |
| [src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Code | Finds where ffmpeg and ffprobe are installed. |
| [runtime/tests/tools/media/health.vitest.ts](../../../runtime/tests/tools/media/health.vitest.ts) | Test | Reports the live binaries and answers when a binary is missing. |

### Related

- [Media setup ffmpeg](#media-setup-ffmpeg) - The next step the report names when a binary is missing.

---

## Media probe

Use this to see what a file contains before you edit or name it. With ffprobe it reads the container and stream metadata of one image, audio or video file: format name, duration, size and bit rate, plus the codec, pixel size, frame rate, sample rate and channel layout of every stream. With preview it also returns one small JPEG frame, to name the file by what it shows. It writes nothing, creates no output folder and never changes the input.

**Example:** `media-editor media_probe --args '{"inputPath":"/abs/path/clip.mp4"}'`

### How it works

- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_probe`.
- Preview failure is a warning and does not discard metadata.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The tool takes these inputs:

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| preview | Optional boolean | true also returns a small JPEG of the content, at most 512 pixels on the longest side, so the picture can be seen before naming the file. A video gives one frame. Audio has no picture. Defaults to false. |

### Limits

- The input must be readable by ffprobe.
- The handler declares these MediaError codes: `PROCESS_FAILED`.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/probe.ts](../../../runtime/src/tools/media/probe.ts) | Code | Registers the tool schema and reads container and stream metadata. |
| [src/tools/media/preview.ts](../../../runtime/src/tools/media/preview.ts) | Code | Builds the small JPEG preview the preview option returns. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Reads the stream properties from the ffprobe output. |
| [runtime/tests/tools/media/probe.vitest.ts](../../../runtime/tests/tools/media/probe.vitest.ts) | Test | Probes video, audio and image files and reports their streams. |
| [runtime/tests/tools/media/preview.vitest.ts](../../../runtime/tests/tools/media/preview.vitest.ts) | Test | Returns the scaled JPEG preview and warns when there is no picture. |

### Related

- [Media rename](#media-rename) - Gives the file the readable name the preview helps you choose.

---

## Media rename

Use this to give one image, video or audio file inside the export folder a readable name. A generic name such as "CleanShot 2026-10-03 at 16.46.54-converted.webp" becomes "team-offsite-hero.webp" for the name "team offsite hero". The name is slugged to lowercase words joined by hyphens. The file keeps its extension and its folder. An existing file is never overwritten. Files outside the export folder are refused.

### How it works

- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_rename`.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The tool takes these inputs:

| Input | Schema limit | Role |
|---|---|---|
| path | Required string, at least 1 characters | Absolute path of the file to rename, inside the export folder. |
| newName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Readable name of 1 to 64 characters, without a folder. A trailing extension is dropped, because the file keeps its own. |

### Limits

- The source must be a supported image, video, audio, playlist or segment inside the export root.
- The handler declares these MediaError codes: `OUTPUT_EXISTS`, `UNSUPPORTED_FORMAT`.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/rename.ts](../../../runtime/src/tools/media/rename.ts) | Code | Registers the tool schema and renames one export file. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Slugifies the readable name and validates the export root. |
| [src/core/path-guard.ts](../../../runtime/src/core/path-guard.ts) | Code | Keeps the renamed path inside the export root. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines the readable-name input schema. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/media/rename.vitest.ts](../../../runtime/tests/tools/media/rename.vitest.ts) | Test | Renames to a readable slug and refuses overwrites and outside files. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Media repair

Use this to repair a damaged or partly readable video or audio file. It diagnoses the file with ffprobe, then rewrites it with a matching ffmpeg pass into one new file.

**Example:** `media-editor media_repair --args '{"inputPath":"/abs/path/clip.mp4","outputName":"repaired"}'`

### How it works

- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_repair`.
- The strategy remux copies the streams into a fresh container, which repairs a missing or broken index or timestamp table.
- The strategy reencode rebuilds the streams as H.264 and AAC (AAC alone for audio), which repairs damaged or cut-short streams.
- The strategy auto copies first, decodes the copy once and re-encodes when the copy fails or still has decode errors.
- It writes one new file into the export root and never changes the input.
- The new file lands in a new numbered folder when subfolder is true or in the existing folder named by targetFolder.
- Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The tool takes these inputs:

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| strategy | Optional string, one of auto, remux, reencode, default "auto" | How the file is rewritten. remux copies the streams into a fresh container, which repairs a missing or broken index or timestamp table, reencode rebuilds the streams as H.264 and AAC (AAC alone for audio), which repairs damaged or cut-short streams, auto copies first, decodes the copy once, and re-encodes when the copy fails or still has decode errors. Defaults to auto. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The diagnosis must find at least one audio or video stream.
- The handler declares these MediaError codes: `PROCESS_FAILED`, `UNSUPPORTED_FORMAT`.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/repair.ts](../../../runtime/src/tools/media/repair.ts) | Code | Registers the tool schema, diagnoses with ffprobe and rewrites the file. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ordered ffmpeg attempts, copying first and re-encoding on failure. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines the shared output name input. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/media/repair-diagnose.vitest.ts](../../../runtime/tests/tools/media/repair-diagnose.vitest.ts) | Test | Reads the ffprobe diagnosis of a damaged file. |
| [runtime/tests/tools/media/repair-strategies.vitest.ts](../../../runtime/tests/tools/media/repair-strategies.vitest.ts) | Test | Tries remux, reencode and the auto copy with its re-encode fallback. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Media remove silence

Use this to cut the silent stretches out of an audio or video file, so the loud parts play back to back. A file with no audio stream is refused.

### How it works

- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_remove_silence`.
- It writes one new file into the export root and never changes the input.
- The new file lands in a new numbered folder when subfolder is true or in the existing folder named by targetFolder.
- Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The tool takes these inputs:

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| silenceThresholdDb | Optional number, -100 to 0, default -30 | Level in dBFS below which sound counts as silence. Use a value from -100 to 0. Defaults to -30. |
| minSilenceDurationMs | Optional integer, 1 to 600000, default 500 | Shortest silent stretch to remove, in milliseconds. Use a whole number from 1 to 600000. Defaults to 500. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream and a readable duration.
- If every stretch is silent at the selected threshold, the call is rejected.
- Shared path, capability, process and output failures use the codes in the error reference.

The handler declares these MediaError codes: `INVALID_INPUT`, `UNSUPPORTED_FORMAT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `all-silent` | Every stretch is silent at the selected threshold. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/remove-silence.ts](../../../runtime/src/tools/media/remove-silence.ts) | Code | Registers the tool schema and cuts the silent stretches. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg passes that write the kept segments. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Finds the audio stream and its duration. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines the shared output name input. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/remove-silence.vitest.ts](../../../runtime/tests/tools/composition/remove-silence.vitest.ts) | Test | Pairs silent stretches and keeps the loud segments. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Media setup ffmpeg

Use this to install ffmpeg or ffprobe when one is missing. It finds ffmpeg and ffprobe and downloads a pinned build of either one that is missing after the user consents. The first call returns the planned download, with its URL, size, SHA-256 and destination, for the user to review. Pass `consent: true` only after the user accepts it.

**Example:** `media-editor media_setup_ffmpeg --args '{}'`

### How it works

- The handler is registered in the runtime tool registry.
- Its published schema is available through `media-editor describe media_setup_ffmpeg`.
- The tool reports the pinned URL, size, SHA-256 and destination before installation.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The tool takes these inputs:

| Input | Schema limit | Role |
|---|---|---|
| component | Optional string, one of ffmpeg, ffprobe, both, default "both" | Which binary to check and, when one is missing, offer to install: ffmpeg, ffprobe or both. Both checks ffmpeg first and then ffprobe. |
| consent | Optional boolean, default false | Pass true only after the user has seen the planned download for every missing component, including its URL, size, SHA-256 and destination, and accepted it. Without it the call writes nothing. |

### Limits

- Missing user consent, unsupported platform, missing license text, download failure, checksum mismatch and post-install resolution failure are explicit errors.
- Shared path, capability, process and output failures use the codes in the error reference.

The handler declares these MediaError codes: `CHECKSUM_MISMATCH`, `CONSENT_REQUIRED`, `DOWNLOAD_FAILED`, `INTERNAL`, `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `unsupported-platform` | No pinned build exists for this operating system and architecture. |
| `INTERNAL` | `licence-missing` | The pinned build license text is unavailable. |
| `INTERNAL` | `install-not-resolved` | The installed binary could not be resolved after placement. |
| `DOWNLOAD_FAILED` | `write` | The installed binary could not be read back. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/media/setup-ffmpeg.ts](../../../runtime/src/tools/media/setup-ffmpeg.ts) | Code | Registers the tool schema and installs a pinned build after consent. |
| [src/core/artifact-download.ts](../../../runtime/src/core/artifact-download.ts) | Code | Downloads the pinned build and checks its SHA-256. |
| [src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Code | Finds where ffmpeg and ffprobe are installed. |
| [src/core/pinned-builds.ts](../../../runtime/src/core/pinned-builds.ts) | Code | Holds the pinned build table with URLs, digests and versions. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/media/setup-ffmpeg.vitest.ts](../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts) | Test | Plans the downloads without consent, installs with consent and refuses a bad digest. |

### Related

- [Media health](#media-health) - Names this tool as the next step when a binary is missing.
