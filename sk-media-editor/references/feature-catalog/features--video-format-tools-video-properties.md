---
title: "Media Editor: VIDEO FORMAT TOOLS"
description: "Feature catalog for the VIDEO FORMAT TOOLS category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Video convert"
  - "video convert"
  - "video_convert"
  - "Video set resolution"
  - "video set resolution"
  - "video_set_resolution"
  - "Video set codec"
  - "video set codec"
  - "video_set_codec"
  - "Video set bitrate"
  - "video set bitrate"
  - "video_set_bitrate"
  - "Video set frame rate"
  - "video set frame rate"
  - "video_set_frame_rate"
  - "Video set aspect ratio"
  - "video set aspect ratio"
  - "video_set_aspect_ratio"
---

# Media Editor: VIDEO FORMAT TOOLS

## Video convert

**Video convert (video_convert)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Changes the container of one video. A stream copy is tried first, and both streams are re-encoded only when the new container rejects that copy. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_convert. The input must contain a video stream. Requested container and codec combinations are checked before output. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of mp4, mov, mkv, webm, avi | Video container. mp4, mov, mkv, webm, or avi. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/convert.ts](../../../runtime/src/tools/video/convert.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/convert.vitest.ts](../../../runtime/tests/tools/video/convert.vitest.ts) | Vitest | Exercises video_convert behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set resolution

**Video set resolution (video_set_resolution)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Scales one video to a target picture size. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_resolution. The input must contain a video stream. The handler rejects a requested dimension outside the supported range. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| resolution | Required string | Picture size in pixels. A width and height such as 160x120, or a height such as 120. Each side is from 1 to 32768. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `out-of-range` | A parsed media value is outside its supported range. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-resolution.ts](../../../runtime/src/tools/video/set-resolution.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-resolution.vitest.ts](../../../runtime/tests/tools/video/set-resolution.vitest.ts) | Vitest | Exercises video_set_resolution behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set codec

**Video set codec (video_set_codec)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes the picture of one video as libx264, libx265, or libvpx-vp9. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_codec. The input must contain a video stream. The chosen codec must be supported by the runtime and the installed ffmpeg build. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| codec | Required string, one of libx264, libx265, libvpx-vp9, vp9 | Video encoder. libx264, libx265, or libvpx-vp9. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-codec.ts](../../../runtime/src/tools/video/set-codec.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-codec.vitest.ts](../../../runtime/tests/tools/video/set-codec.vitest.ts) | Vitest | Exercises video_set_codec behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set bitrate

**Video set bitrate (video_set_bitrate)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes the picture of one video at a target bitrate. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_bitrate. The input must contain a video stream. The requested bitrate must be valid and the encoder available. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| videoBitrate | Required string, pattern `^\d+(?:\.\d+)?[kM]$` | Video bitrate from 1k to 100M, for example 2M. k is 1000 bit/s and M is 1000000 bit/s. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-bitrate.ts](../../../runtime/src/tools/video/set-bitrate.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-bitrate.vitest.ts](../../../runtime/tests/tools/video/set-bitrate.vitest.ts) | Vitest | Exercises video_set_bitrate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set frame rate

**Video set frame rate (video_set_frame_rate)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes the picture of one video at a target frame rate. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_frame_rate. The input must contain a video stream. The frame rate is bounded by the schema and capability checks. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| frameRate | Required number, maximum 240, greater than 0 | Frame rate in frames per second, greater than 0 and at most 240. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-frame-rate.ts](../../../runtime/src/tools/video/set-frame-rate.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-frame-rate.vitest.ts](../../../runtime/tests/tools/video/set-frame-rate.vitest.ts) | Vitest | Exercises video_set_frame_rate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Video set aspect ratio

**Video set aspect ratio (video_set_aspect_ratio)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Fits one video to a target aspect ratio by padding it or by cropping it. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_aspect_ratio. The input must contain a video stream. The ratio must parse as a valid width-to-height pair, and the selected crop or pad mode must be supported. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| aspectRatio | Required string | Target aspect ratio written as width:height, each side from 1 to 999, for example 16:9. |
| resizeMode | Optional string, one of pad, crop, default "pad" | How the picture meets the ratio. pad adds a border and crop cuts the overflow. Defaults to pad. |
| paddingColor | Optional string, pattern `^#[0-9a-fA-F]{6}$`, default "#000000" | Border colour as #RRGGBB when pad is used. Defaults to #000000. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`, `UNSUPPORTED_FORMAT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `aspect-ratio` | The requested aspect ratio is invalid. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/video/set-aspect-ratio.ts](../../../runtime/src/tools/video/set-aspect-ratio.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/video/set-aspect-ratio.vitest.ts](../../../runtime/tests/tools/video/set-aspect-ratio.vitest.ts) | Vitest | Exercises video_set_aspect_ratio behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
