---
title: "Media Editor: Audio tools"
description: "Feature catalog for the audio tools category of the sk-media-editor skill."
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

# Media Editor: Audio tools

[All features](feature-catalog.md) · [Audio extract](#audio-extract) · [Audio convert](#audio-convert) · [Audio convert properties](#audio-convert-properties) · [Audio set bitrate](#audio-set-bitrate) · [Audio set sample rate](#audio-set-sample-rate) · [Audio set channels](#audio-set-channels)

---

## Audio extract

Use this when you want the sound of a video or audio file in a file of its own. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_extract.
- A video input contributes its audio track.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioCodec | Optional string, one of libmp3lame, aac, libvorbis, flac, pcm_s16le, mp3, wav, default "libmp3lame" | Audio encoder. libmp3lame writes an .mp3 file, aac writes an .m4a file, libvorbis writes an .ogg file, flac writes a .flac file, and pcm_s16le writes a .wav file. Defaults to libmp3lame. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/extract.ts](../../../runtime/src/tools/audio/extract.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/extract.vitest.ts](../../../runtime/tests/tools/audio/extract.vitest.ts) | Test | Exercises audio_extract behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Audio convert

Use this when you want one audio file in a different container. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_convert.
- A video input keeps its audio and drops its picture.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of mp3, wav, m4a, flac, ogg, aac | Audio container. mp3, wav, m4a, flac, or ogg. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/convert.ts](../../../runtime/src/tools/audio/convert.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/convert.vitest.ts](../../../runtime/tests/tools/audio/convert.vitest.ts) | Test | Exercises audio_convert behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Audio convert properties

Use this to change the container of one audio file. It can also set the bitrate, sample rate or channel count. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_convert_properties.
- A video input keeps its audio and drops its picture.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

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

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/convert-properties.ts](../../../runtime/src/tools/audio/convert-properties.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/convert-properties.vitest.ts](../../../runtime/tests/tools/audio/convert-properties.vitest.ts) | Test | Exercises audio_convert_properties behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Audio set bitrate

Use this when you want one audio file re-encoded at a target bitrate. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_set_bitrate.
- A video input keeps its audio and drops its picture.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| audioBitrate | Required string, pattern `^\d+(?:\.\d+)?[kM]$` | Target bitrate from 1k to 100M. k is 1000 bit/s and M is 1000000 bit/s. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/set-bitrate.ts](../../../runtime/src/tools/audio/set-bitrate.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/set-bitrate.vitest.ts](../../../runtime/tests/tools/audio/set-bitrate.vitest.ts) | Test | Exercises audio_set_bitrate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Audio set sample rate

Use this when you want one audio file re-encoded at a target sample rate. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_set_sample_rate.
- A video input keeps its audio and drops its picture.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| sampleRate | Required integer, 8000 to 384000 | Target sample rate in hertz, from 8000 to 384000. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/set-sample-rate.ts](../../../runtime/src/tools/audio/set-sample-rate.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/set-sample-rate.vitest.ts](../../../runtime/tests/tools/audio/set-sample-rate.vitest.ts) | Test | Exercises audio_set_sample_rate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Audio set channels

Use this when you want one audio file re-encoded at a target channel count. The input file stays unchanged.

### How it works

- It writes the result in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- The handler is registered in the runtime tool registry.
- Its published schema is available through media-editor describe audio_set_channels.
- A video input keeps its audio and drops its picture.
- The handler applies the checks listed under Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

The inputs table lists the required and optional inputs, their limits, defaults and accepted values.

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| channels | Required integer, 1 to 8 | Target channel count from 1 to 8. 1 is mono and 2 is stereo. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain an audio stream.
- The handler does not declare an operation-specific MediaError code.
- Shared path, capability, process and output failures use the codes in the error reference.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/audio/set-channels.ts](../../../runtime/src/tools/audio/set-channels.ts) | Code | Registers the tool schema and executes its operation. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Shared processing behavior used by this tool family. |
| [src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/audio/set-channels.vitest.ts](../../../runtime/tests/tools/audio/set-channels.vitest.ts) | Test | Exercises audio_set_channels behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
