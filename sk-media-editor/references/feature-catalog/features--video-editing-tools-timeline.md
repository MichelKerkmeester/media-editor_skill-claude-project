---
title: "Media Editor: VIDEO EDITING TOOLS"
description: "Feature catalog for the VIDEO EDITING TOOLS category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Video trim"
  - "video trim"
  - "video_trim"
  - "Video concat"
  - "video concat"
  - "video_concat"
  - "Video set speed"
  - "video set speed"
  - "video_set_speed"
  - "Video add fade"
  - "video add fade"
  - "video_add_fade"
  - "Video hls ladder"
  - "video hls ladder"
  - "video_hls_ladder"
---

# Media Editor: VIDEO EDITING TOOLS

## Video trim

**Video trim (video_trim)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Cuts one video to the span between two times. A stream copy is tried first, and the video is re-encoded only when that copy cannot be stored. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_trim. The input must contain a video stream. The end time must be later than the start time. Times beyond the media duration are clamped to the end of the file. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| startTime | Required number or string | When the cut starts, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. An end past the end of the file means the end of the file. |
| endTime | Required number or string | When the cut ends, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. An end past the end of the file means the end of the file. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `end-not-after-start` | The end time does not follow the start time. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/trim.ts](../../../runtime/src/tools/video/trim.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/trim.vitest.ts](../../../runtime/tests/tools/video/trim.vitest.ts) | Vitest | Exercises video_trim behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video concat

**Video concat (video_concat)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Joins two or more videos into one file, in the order they are given. Without a transition every clip is normalized to the size and frame rate of the first clip and the clips are joined end to end. With a transition exactly two clips are blended into one another. It writes one MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with the total file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_concat. The input list has two to fifty paths. A transition requires exactly two clips and a duration. A duration without a transition is rejected, and the transition must be shorter than the first clip. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPaths | Required array, 2 to 50 entries | Absolute paths of the videos to join, in order, inside allowed roots. Use 2 to 50 paths. The files are not changed. |
| transition | Optional string, one of dissolve, fade, fadeblack, fadewhite, fadegrays, distance, wipeleft, wiperight, wipeup, wipedown, slideleft, slideright, slideup, slidedown, smoothleft, smoothright, smoothup, smoothdown, circlecrop, rectcrop, circleopen, circleclose, vertopen, vertclose, horzopen, horzclose, diagtl, diagtr, diagbl, diagbr, hlslice, hrslice, vuslice, vdslice, pixelize, radial, hblur | Name of a blend to run between exactly two clips, such as dissolve, fade or wipeleft. Omitted means the clips are joined end to end. |
| transitionDuration | Optional number, greater than 0 | Seconds the blend lasts. Use a value greater than 0 and shorter than the first clip. Set it only together with transition. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INTERNAL`, `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `transition-required` | A transition duration was supplied without a transition. |
| `INVALID_INPUT` | `duration-required` | A transition was supplied without a duration. |
| `INVALID_INPUT` | `transition-needs-two` | A transition was supplied for a clip count other than two. |
| `INVALID_INPUT` | `duration-too-long` | The transition is at least as long as the first clip. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/concat.ts](../../../runtime/src/tools/video/concat.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/composition/concat.vitest.ts](../../../runtime/tests/tools/composition/concat.vitest.ts) | Vitest | Exercises video_concat behavior through the test suite. |
| [runtime/tests/tools/composition/concat-xfade.vitest.ts](../../../runtime/tests/tools/composition/concat-xfade.vitest.ts) | Vitest | Exercises video_concat behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set speed

**Video set speed (video_set_speed)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Changes how fast a video plays, speeding the picture up or slowing it down while the audio tempo follows the same factor. It writes the result as an MP4 file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_speed. The input must contain a video stream. The speed factor is greater than zero and no more than 100. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| speedFactor | Required number, maximum 100, greater than 0 | Playback speed multiplier. 2 doubles the speed and 0.5 halves it. Use a value greater than 0 and at most 100. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-speed.ts](../../../runtime/src/tools/video/set-speed.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-speed.vitest.ts](../../../runtime/tests/tools/video/set-speed.vitest.ts) | Vitest | Exercises video_set_speed behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video add fade

**Video add fade (video_add_fade)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Adds one fade from black at the start or one fade to black at the end of a video. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_fade. The input must contain a video stream. The fade duration must be positive and no longer than the video. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fadeType | Required string, one of fade_in, fade_out, crossfade_from_black, crossfade_to_black | Which end fades: fade_in brings the picture up from black at the start and fade_out takes it down to black at the end. |
| duration | Required number, greater than 0 | Length of the fade in seconds. Use a value greater than 0 and no longer than the video itself. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`, `UNSUPPORTED_FORMAT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `longer-than-video` | The fade duration exceeds the video duration. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/add-fade.ts](../../../runtime/src/tools/video/add-fade.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/composition/add-fade.vitest.ts](../../../runtime/tests/tools/composition/add-fade.vitest.ts) | Vitest | Exercises video_add_fade behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video hls ladder

**Video hls ladder (video_hls_ladder)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Encodes one video into an HLS ladder for streaming: one master playlist, one playlist per selected rung (1080p, 720p, 480p, 360p) and H.264 segments beside every playlist, all inside one new numbered folder. A rung taller than the source is left out and named in the result. It never changes the input and drops the audio track. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_hls_ladder. Rungs must not repeat. Rungs taller than the source are dropped, and the call fails if no requested rung fits. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| rungs | Optional array, 1 to 4 entries, default ["1080p", "720p", "480p", "360p"] | Quality rungs to build: 1 to 4 entries from 1080p, 720p, 480p and 360p with no repeats. Defaults to all four. The ladder always writes them from 1080p down to 360p, and dropping a rung is the file-size knob. A rung taller than the source is left out. |
| crf | Optional integer, 0 to 51, default 23 | H.264 quality on the CRF scale of 0 to 51, where lower is better quality and larger files. 23 is the recommended value, 18 is visually lossless and 28 is medium. |
| segmentDuration | Optional integer, 2 to 10, default 2 | Target seconds per segment, from 2 to 10. 2 is recommended, 4 is acceptable and 6 to 10 is not. The GOP follows this value. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`, `PROCESS_FAILED`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `duplicate-rung` | The same HLS rung was requested more than once. |
| `INVALID_INPUT` | `larger-than-source` | No requested HLS rung fits the source dimensions. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/hls-ladder.ts](../../../runtime/src/tools/video/hls-ladder.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/hls-folders.ts](../../../runtime/src/core/hls-folders.ts) | Shared | Shared behavior directly used by this handler. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared behavior directly used by this handler. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/media/hls-ladder.vitest.ts](../../../runtime/tests/tools/media/hls-ladder.vitest.ts) | Vitest | Exercises video_hls_ladder behavior through the test suite. |
| [runtime/tests/tools/media/hls-rungs.vitest.ts](../../../runtime/tests/tools/media/hls-rungs.vitest.ts) | Vitest | Exercises video_hls_ladder behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
