---
title: "Media Editor: Video editing tools, timeline"
description: "Feature catalog for the video editing tools category of the sk-media-editor skill."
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

# Media Editor: Video editing tools, timeline

[All features](feature-catalog.md) · [Video trim](#video-trim) · [Video concat](#video-concat) · [Video set speed](#video-set-speed) · [Video add fade](#video-add-fade) · [Video hls ladder](#video-hls-ladder)

---

## Video trim

Use this to keep only the part of a video between a start time and an end time. The input file is never changed.

**Example:** `media-editor describe video_trim`

### How it works

- A stream copy is tried first. The video is re-encoded only when that copy cannot be stored.
- The result is written in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- Times beyond the media duration are clamped to the end of the file.
- The handler is registered in the runtime tool registry. The example command prints its published schema.
- The inputs table lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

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

### Limits
- The input must contain a video stream.
- The end time must be later than the start time.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/trim.ts](../../../runtime/src/tools/video/trim.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg attempts in a temp folder and copies the surviving file into the destination. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Probes the input streams and requires the video stream. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/trim.vitest.ts](../../../runtime/tests/tools/video/trim.vitest.ts) | Test | Tests the cut, the accepted time formats, an end past the file and the refusals. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video concat

Use this to join two or more videos into one file, in the order you give them. The input files are never changed.

**Example:** `media-editor describe video_concat`

### How it works

- Without a transition every clip is normalized to the size and frame rate of the first clip and the clips are joined end to end.
- With a transition exactly two clips are blended into one another.
- The result is one MP4 file, written in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- Run time grows with the total file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, minutes to tens of minutes above 1 GB.
- The handler is registered in the runtime tool registry. The example command prints its published schema.
- The inputs table lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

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

### Limits
- The input list has two to fifty paths.
- A transition requires exactly two clips and a duration.
- A duration without a transition is rejected.
- The transition must be shorter than the first clip.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/concat.ts](../../../runtime/src/tools/video/concat.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg attempts in a temp folder and copies the surviving file into the destination. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Probes the input streams and requires the video stream. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/concat.vitest.ts](../../../runtime/tests/tools/composition/concat.vitest.ts) | Test | Tests joining clips in order, normalization to the first clip and the transition refusals. |
| [runtime/tests/tools/composition/concat-xfade.vitest.ts](../../../runtime/tests/tools/composition/concat-xfade.vitest.ts) | Test | Tests the blend transitions between two clips and their refusals. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video set speed

Use this to change how fast a video plays. The picture speeds up or slows down and the audio tempo follows the same factor. The input file is never changed.

**Example:** `media-editor describe video_set_speed`

### How it works

- The result is written as an MP4 file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry. The example command prints its published schema.
- The inputs table lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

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

Operation-specific refusal conditions are listed in Limits. Shared path, capability, process and output failures use the codes in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape).

### Limits
- The input must contain a video stream.
- The speed factor is greater than zero and no more than 100.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/set-speed.ts](../../../runtime/src/tools/video/set-speed.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg attempts in a temp folder and copies the surviving file into the destination. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Probes the input streams and requires the video stream. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/set-speed.vitest.ts](../../../runtime/tests/tools/video/set-speed.vitest.ts) | Test | Tests speeding up and slowing down at several factors and the refusals. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video add fade

Use this to add one fade from black at the start or one fade to black at the end of a video. The input file is never changed.

**Example:** `media-editor describe video_add_fade`

### How it works

- The result is one new MP4 file, written in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, minutes to tens of minutes above 1 GB.
- The handler is registered in the runtime tool registry. The example command prints its published schema.
- The inputs table lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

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

### Limits
- The input must contain a video stream.
- The fade duration must be positive and no longer than the video.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/add-fade.ts](../../../runtime/src/tools/video/add-fade.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg attempts in a temp folder and copies the surviving file into the destination. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Probes the input streams and requires the video stream. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/add-fade.vitest.ts](../../../runtime/tests/tools/composition/add-fade.vitest.ts) | Test | Tests both fade directions, the crossfade types and the duration refusals. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video hls ladder

Use this to encode one video into an HLS ladder for streaming: one master playlist, one playlist per selected rung and H.264 segments beside every playlist, all inside one new numbered folder. The input file is never changed.

**Example:** `media-editor describe video_hls_ladder`

### How it works

- A rung taller than the source is left out and named in the result.
- The audio track is dropped.
- Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, minutes to tens of minutes above 1 GB.
- The handler is registered in the runtime tool registry. The example command prints its published schema.
- The inputs table lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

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

### Limits
- Rungs must not repeat.
- Rungs taller than the source are dropped. The call fails if no requested rung fits.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/hls-ladder.ts](../../../runtime/src/tools/video/hls-ladder.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/hls-folders.ts](../../../runtime/src/core/hls-folders.ts) | Code | Creates the rung folders and counts segments and totals. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Probes the input streams and requires the video stream. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/media/hls-ladder.vitest.ts](../../../runtime/tests/tools/media/hls-ladder.vitest.ts) | Test | Tests the ladder playlists, segments, crf and segment duration. |
| [runtime/tests/tools/media/hls-rungs.vitest.ts](../../../runtime/tests/tools/media/hls-rungs.vitest.ts) | Test | Tests which rungs are kept or dropped for the source size and the no-fit refusal. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
