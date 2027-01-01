---
title: "Media Editor: MEDIA UTILITY TOOLS"
description: "Feature catalog for the MEDIA UTILITY TOOLS category of the sk-media-editor skill."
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

# Media Editor: MEDIA UTILITY TOOLS

## Media health

**Media health (media_health)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Reports the server version, where ffmpeg and ffprobe were found, which encoders and filters they offer, the image engine versions, and the folders and limits in effect. It runs without reading any media file. It reports local paths.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_health. The call succeeds as a report when binaries are missing. Missing ffmpeg or ffprobe is reported in the returned fields. Its `nextStep` field names `media_setup_ffmpeg` when a binary is missing and is null otherwise, so the command line and MCP clients read the same next step.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| none | No input fields | The tool takes no arguments. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/health.ts](../../../runtime/src/tools/media/health.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/capabilities.ts](../../../runtime/src/core/capabilities.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Shared | Shared behavior directly used by this handler. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/health.vitest.ts](../../../runtime/tests/tools/media/health.vitest.ts) | Vitest | Exercises media_health behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Media probe

**Media probe (media_probe)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Reads container and stream metadata from one image, audio or video file with ffprobe: format name, duration, size and bit rate, plus the codec, pixel size, frame rate, sample rate and channel layout of every stream. With preview it also returns one small JPEG frame, to name the file by what it shows. It writes nothing, creates no output folder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_probe. The input must be readable by ffprobe. Preview failure is a warning and does not discard metadata.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| preview | Optional boolean | true also returns a small JPEG of the content, at most 512 pixels on the longest side, so the picture can be seen before naming the file. A video gives one frame. Audio has no picture. Defaults to false. |

#### Error conditions

The handler declares these MediaError codes: `PROCESS_FAILED`.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/probe.ts](../../../runtime/src/tools/media/probe.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/media/preview.ts](../../../runtime/src/tools/media/preview.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared behavior directly used by this handler. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/probe.vitest.ts](../../../runtime/tests/tools/media/probe.vitest.ts) | Vitest | Exercises media_probe behavior through the test suite. |
| [runtime/tests/tools/media/preview.vitest.ts](../../../runtime/tests/tools/media/preview.vitest.ts) | Vitest | Exercises media_probe behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Media rename

**Media rename (media_rename)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Gives one image, video or audio file inside the export folder a readable name. A generic name such as "CleanShot 2026-10-03 at 16.46.54-converted.webp" becomes "team-offsite-hero.webp" for the name "team offsite hero". The name is slugged to lowercase words joined by hyphens, the file keeps its extension and its folder, and an existing file is never overwritten. Files outside the export folder are refused.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_rename. The source must be a supported image, video, audio, playlist, or segment inside the export root. The destination keeps the extension, and an existing file is refused rather than overwritten.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| path | Required string, at least 1 characters | Absolute path of the file to rename, inside the export folder. |
| newName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Readable name of 1 to 64 characters, without a folder. A trailing extension is dropped, because the file keeps its own. |

#### Error conditions

The handler declares these MediaError codes: `OUTPUT_EXISTS`, `UNSUPPORTED_FORMAT`.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/rename.ts](../../../runtime/src/tools/media/rename.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/path-guard.ts](../../../runtime/src/core/path-guard.ts) | Shared | Shared behavior directly used by this handler. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/rename.vitest.ts](../../../runtime/tests/tools/media/rename.vitest.ts) | Vitest | Exercises media_rename behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Media repair

**Media repair (media_repair)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Diagnoses a damaged or partly readable video or audio file with ffprobe, then rewrites it with a matching ffmpeg pass: remux copies the streams into a fresh container, which repairs a missing or broken index or timestamp table. Reencode rebuilds the streams as H.264 and AAC (AAC alone for audio), which repairs damaged or cut-short streams. It writes one new file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_repair. The diagnosis must find at least one audio or video stream. Strategy selects remux, reencode, or an automatic copy followed by decode check and a reencode fallback. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| strategy | Optional string, one of auto, remux, reencode, default "auto" | How the file is rewritten. remux copies the streams into a fresh container, which repairs a missing or broken index or timestamp table, reencode rebuilds the streams as H.264 and AAC (AAC alone for audio), which repairs damaged or cut-short streams, auto copies first, decodes the copy once, and re-encodes when the copy fails or still has decode errors. Defaults to auto. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `PROCESS_FAILED`, `UNSUPPORTED_FORMAT`.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/repair.ts](../../../runtime/src/tools/media/repair.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared behavior directly used by this handler. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/repair-diagnose.vitest.ts](../../../runtime/tests/tools/media/repair-diagnose.vitest.ts) | Vitest | Exercises media_repair behavior through the test suite. |
| [runtime/tests/tools/media/repair-strategies.vitest.ts](../../../runtime/tests/tools/media/repair-strategies.vitest.ts) | Vitest | Exercises media_repair behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Media remove silence

**Media remove silence (media_remove_silence)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Finds silent stretches in an audio or video file and keeps the loud parts, so the result plays back to back. A file with no audio stream is refused. It writes one new file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_remove_silence. The input must contain an audio stream and a readable duration. If every stretch is silent at the selected threshold, the call is rejected. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| silenceThresholdDb | Optional number, -100 to 0, default -30 | Level in dBFS below which sound counts as silence. Use a value from -100 to 0. Defaults to -30. |
| minSilenceDurationMs | Optional integer, 1 to 600000, default 500 | Shortest silent stretch to remove, in milliseconds. Use a whole number from 1 to 600000. Defaults to 500. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`, `UNSUPPORTED_FORMAT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `all-silent` | Every stretch is silent at the selected threshold. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/remove-silence.ts](../../../runtime/src/tools/media/remove-silence.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared behavior directly used by this handler. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/composition/remove-silence.vitest.ts](../../../runtime/tests/tools/composition/remove-silence.vitest.ts) | Vitest | Exercises media_remove_silence behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Media setup ffmpeg

**Media setup ffmpeg (media_setup_ffmpeg)**

Finds ffmpeg and ffprobe, and downloads a pinned build of either one that is missing after the user consents. The first call returns the planned download, with its URL, size, SHA-256 and destination, for the user to review, and `consent: true` must only be passed after the user accepts it.

<!-- sk-doc-template: skill_asset_feature_catalog -->

Finds ffmpeg and ffprobe, and downloads a pinned build of either one that is missing after the user consents. The first call returns the planned download, with its URL, size, SHA-256 and destination, for the user to review, and `consent: true` must only be passed after the user accepts it.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_setup_ffmpeg. The tool reports the pinned URL, size, SHA-256, and destination before installation. Missing user consent, unsupported platform, missing license text, download failure, checksum mismatch, and post-install resolution failure are explicit errors.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| component | Optional string, one of ffmpeg, ffprobe, both, default "both" | Which binary to check and, when one is missing, offer to install: ffmpeg, ffprobe or both. Both checks ffmpeg first and then ffprobe. |
| consent | Optional boolean, default false | Pass true only after the user has seen the planned download for every missing component, including its URL, size, SHA-256 and destination, and accepted it. Without it the call writes nothing. |

#### Error conditions

The handler declares these MediaError codes: `CHECKSUM_MISMATCH`, `CONSENT_REQUIRED`, `DOWNLOAD_FAILED`, `INTERNAL`, `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `unsupported-platform` | No pinned build exists for this operating system and architecture. |
| `INTERNAL` | `licence-missing` | The pinned build license text is unavailable. |
| `INTERNAL` | `install-not-resolved` | The installed binary could not be resolved after placement. |
| `DOWNLOAD_FAILED` | `write` | The installed binary could not be read back. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/media/setup-ffmpeg.ts](../../../runtime/src/tools/media/setup-ffmpeg.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/artifact-download.ts](../../../runtime/src/core/artifact-download.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/pinned-builds.ts](../../../runtime/src/core/pinned-builds.ts) | Shared | Shared behavior directly used by this handler. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/setup-ffmpeg.vitest.ts](../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts) | Vitest | Exercises media_setup_ffmpeg behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
