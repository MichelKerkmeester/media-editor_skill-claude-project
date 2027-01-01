---
title: "Media Editor: AUDIO TOOLS"
description: "Feature catalog for the AUDIO TOOLS category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Audio extract"
  - "audio extract"
  - "audio_extract"
  - "Audio convert"
  - "audio convert"
  - "audio_convert"
  - "Audio convert properties"
  - "audio convert properties"
  - "audio_convert_properties"
  - "Audio set bitrate"
  - "audio set bitrate"
  - "audio_set_bitrate"
  - "Audio set sample rate"
  - "audio set sample rate"
  - "audio_set_sample_rate"
  - "Audio set channels"
  - "audio set channels"
  - "audio_set_channels"
---

# Media Editor: AUDIO TOOLS

## Audio extract

**Audio extract (audio_extract)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Extracts the audio track from a video or audio file into a file of its own. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_extract. The input must contain an audio stream. A video input contributes its audio track. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioCodec | Optional string, one of libmp3lame, aac, libvorbis, flac, pcm_s16le, mp3, wav, default "libmp3lame" | Audio encoder. libmp3lame writes an .mp3 file, aac writes an .m4a file, libvorbis writes an .ogg file, flac writes a .flac file, and pcm_s16le writes a .wav file. Defaults to libmp3lame. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/extract.ts](../../../runtime/src/tools/audio/extract.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/extract.vitest.ts](../../../runtime/tests/tools/audio/extract.vitest.ts) | Vitest | Exercises audio_extract behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Audio convert

**Audio convert (audio_convert)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Changes the container of one audio file. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_convert. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of mp3, wav, m4a, flac, ogg, aac | Audio container. mp3, wav, m4a, flac, or ogg. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/convert.ts](../../../runtime/src/tools/audio/convert.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/convert.vitest.ts](../../../runtime/tests/tools/audio/convert.vitest.ts) | Vitest | Exercises audio_convert behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Audio convert properties

**Audio convert properties (audio_convert_properties)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Changes an audio file's container and can set its bitrate, sample rate, and channel count. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_convert_properties. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of mp3, wav, m4a, flac, ogg, aac | Audio container. mp3, wav, m4a, flac, or ogg. |
| audioBitrate | Optional string, pattern `^\d+(?:\.\d+)?[kM]$` | Bitrate from 1k to 100M, for example 192k. A lossless container (wav, flac) ignores it. |
| sampleRate | Optional integer, 8000 to 384000 | Sample rate in hertz, from 8000 to 384000. |
| channels | Optional integer, 1 to 8 | Channel count from 1 to 8. 1 is mono and 2 is stereo. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/convert-properties.ts](../../../runtime/src/tools/audio/convert-properties.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/convert-properties.vitest.ts](../../../runtime/tests/tools/audio/convert-properties.vitest.ts) | Vitest | Exercises audio_convert_properties behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Audio set bitrate

**Audio set bitrate (audio_set_bitrate)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes one audio file at a target bitrate. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_bitrate. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioBitrate | Required string, pattern `^\d+(?:\.\d+)?[kM]$` | Target bitrate from 1k to 100M. k is 1000 bit/s and M is 1000000 bit/s. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/set-bitrate.ts](../../../runtime/src/tools/audio/set-bitrate.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/set-bitrate.vitest.ts](../../../runtime/tests/tools/audio/set-bitrate.vitest.ts) | Vitest | Exercises audio_set_bitrate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Audio set sample rate

**Audio set sample rate (audio_set_sample_rate)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes one audio file at a target sample rate. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_sample_rate. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| sampleRate | Required integer, 8000 to 384000 | Target sample rate in hertz, from 8000 to 384000. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/set-sample-rate.ts](../../../runtime/src/tools/audio/set-sample-rate.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/set-sample-rate.vitest.ts](../../../runtime/tests/tools/audio/set-sample-rate.vitest.ts) | Vitest | Exercises audio_set_sample_rate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Audio set channels

**Audio set channels (audio_set_channels)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Re-encodes one audio file at a target channel count. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_channels. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| channels | Required integer, 1 to 8 | Target channel count from 1 to 8. 1 is mono and 2 is stereo. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/audio/set-channels.ts](../../../runtime/src/tools/audio/set-channels.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/audio/set-channels.vitest.ts](../../../runtime/tests/tools/audio/set-channels.vitest.ts) | Vitest | Exercises audio_set_channels behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
