---
title: "Media Editor: Video format tools, audio properties"
description: "Feature catalog for the video format tools category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Video convert properties"
  - "video convert properties"
  - "video_convert_properties"
  - "Video set audio codec"
  - "video set audio codec"
  - "video_set_audio_codec"
  - "Video set audio bitrate"
  - "video set audio bitrate"
  - "video_set_audio_bitrate"
  - "Video set audio sample rate"
  - "video set audio sample rate"
  - "video_set_audio_sample_rate"
  - "Video set audio channels"
  - "video set audio channels"
  - "video_set_audio_channels"
---

# Media Editor: Video format tools, audio properties

[All features](feature-catalog.md) · [Video convert properties](#video-convert-properties) · [Video set audio codec](#video-set-audio-codec) · [Video set audio bitrate](#video-set-audio-bitrate) · [Video set audio sample rate](#video-set-audio-sample-rate) · [Video set audio channels](#video-set-audio-channels)

---

## Video convert properties

Use this to change a video's container. It can also set its resolution, codecs, bitrates, frame rate and audio properties. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder. It never changes the input.

**Example:** `media-editor describe video_convert_properties` prints the published schema.

### How it works

- The handler is registered in the runtime tool registry.
- The table below lists the required and optional inputs, their limits, defaults and accepted values.
- Resolution values accept the forms described by the schema.
- The handler applies the checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).
- Common output naming and placement limits are defined in the linked shared entries.

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of mp4, mov, mkv, webm, avi | Video container. mp4, mov, mkv, webm, or avi. |
| resolution | Optional string | Picture size in pixels. A width and height such as 160x100, or a height such as 120, each side from 1 to 32768. preserve keeps the original size. |
| codec | Optional string, one of libx264, libx265, libvpx-vp9, vp9 | Video encoder. libx264, libx265, or libvpx-vp9. When omitted, the container's default encoder is used. |
| videoBitrate | Optional string, pattern `^\d+(?:\.\d+)?[kM]$` | Video bitrate from 1k to 100M, for example 1M. k is 1000 bit/s and M is 1000000 bit/s. |
| frameRate | Optional number, maximum 240, greater than 0 | Frame rate in frames per second, greater than 0 and at most 240. |
| audioCodec | Optional string, one of aac, libmp3lame, libopus | Audio encoder. aac, libmp3lame, or libopus. When omitted, the container's default encoder is used. |
| audioBitrate | Optional string, pattern `^\d+(?:\.\d+)?[kM]$` | Audio bitrate from 1k to 100M, for example 128k. k is 1000 bit/s and M is 1000000 bit/s. |
| sampleRate | Optional integer, 8000 to 384000 | Sample rate in hertz, from 8000 to 384000. |
| channels | Optional integer, 1 to 8 | Channel count from 1 to 8. 1 is mono and 2 is stereo. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain a video stream.
- The handler rejects values outside its supported range.
- The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `out-of-range` | A parsed media value is outside its supported range. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/convert-properties.ts](../../../runtime/src/tools/video/convert-properties.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/convert-properties.vitest.ts](../../../runtime/tests/tools/video/convert-properties.vitest.ts) | Test | Exercises video_convert_properties behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video set audio codec

Use this to re-encode the audio track of one video as aac, libmp3lame or libopus, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder. It never changes the input.

**Example:** `media-editor describe video_set_audio_codec` prints the published schema.

### How it works

- The handler is registered in the runtime tool registry.
- The table below lists the required and optional inputs, their limits, defaults and accepted values.
- The handler applies the operation-specific refusal conditions in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).
- Common output naming and placement limits are defined in the linked shared entries.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioCodec | Required string, one of aac, libmp3lame, libopus, mp3 | Audio encoder. aac, libmp3lame, or libopus. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain both a video stream and an audio stream.
- The requested audio encoder must be available.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/set-audio-codec.ts](../../../runtime/src/tools/video/set-audio-codec.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/set-audio-codec.vitest.ts](../../../runtime/tests/tools/video/set-audio-codec.vitest.ts) | Test | Exercises video_set_audio_codec behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video set audio bitrate

Use this to re-encode the audio track of one video at a target bitrate, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder. It never changes the input.

**Example:** `media-editor describe video_set_audio_bitrate` prints the published schema.

### How it works

- The handler is registered in the runtime tool registry.
- The table below lists the required and optional inputs, their limits, defaults and accepted values.
- The handler applies the operation-specific refusal conditions in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).
- Common output naming and placement limits are defined in the linked shared entries.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioBitrate | Required string, pattern `^\d+(?:\.\d+)?[kM]$` | Audio bitrate from 1k to 100M, for example 128k or 192k. k is 1000 bit/s and M is 1000000 bit/s. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain video and audio streams.
- The requested audio bitrate is checked before encoding.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/set-audio-bitrate.ts](../../../runtime/src/tools/video/set-audio-bitrate.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/set-audio-bitrate.vitest.ts](../../../runtime/tests/tools/video/set-audio-bitrate.vitest.ts) | Test | Exercises video_set_audio_bitrate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video set audio sample rate

Use this to re-encode the audio track of one video at a target sample rate in hertz, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder. It never changes the input.

**Example:** `media-editor describe video_set_audio_sample_rate` prints the published schema.

### How it works

- The handler is registered in the runtime tool registry.
- The table below lists the required and optional inputs, their limits, defaults and accepted values.
- The handler applies the operation-specific refusal conditions in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).
- Common output naming and placement limits are defined in the linked shared entries.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| sampleRate | Required integer, 8000 to 384000 | Target sample rate in hertz, from 8000 to 384000, for example 44100 or 48000. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain video and audio streams.
- The requested sample rate is checked before encoding.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/set-audio-sample-rate.ts](../../../runtime/src/tools/video/set-audio-sample-rate.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/set-audio-sample-rate.vitest.ts](../../../runtime/tests/tools/video/set-audio-sample-rate.vitest.ts) | Test | Exercises video_set_audio_sample_rate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video set audio channels

Use this to re-encode the audio track of one video at a target channel count, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder. It never changes the input.

**Example:** `media-editor describe video_set_audio_channels` prints the published schema.

### How it works

- The handler is registered in the runtime tool registry.
- The table below lists the required and optional inputs, their limits, defaults and accepted values.
- The handler applies the operation-specific refusal conditions in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).
- Common output naming and placement limits are defined in the linked shared entries.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| channels | Required integer, 1 to 8 | Target channel count from 1 to 8. 1 is mono and 2 is stereo. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain video and audio streams.
- The requested channel count is checked before encoding.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/set-audio-channels.ts](../../../runtime/src/tools/video/set-audio-channels.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/video/set-audio-channels.vitest.ts](../../../runtime/tests/tools/video/set-audio-channels.vitest.ts) | Test | Exercises video_set_audio_channels behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
