---
title: "Media Editor: IMAGE TOOLS"
description: "Feature catalog for the IMAGE TOOLS category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Image resize"
  - "image resize"
  - "image_resize"
  - "Image convert"
  - "image convert"
  - "image_convert"
  - "Image crop"
  - "image crop"
  - "image_crop"
  - "Image compress"
  - "image compress"
  - "image_compress"
  - "Image rotate"
  - "image rotate"
  - "image_rotate"
  - "Image flip"
  - "image flip"
  - "image_flip"
  - "Image probe"
  - "image probe"
  - "image_probe"
  - "Image batch resize"
  - "image batch resize"
  - "image_batch_resize"
---

# Media Editor: IMAGE TOOLS

## Image resize

**Image resize (image_resize)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Resizes one image to a width, a height, or both. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_resize. The schema permits either dimension to be omitted, but the handler rejects a call with neither width nor height. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| width | Optional integer, 1 to 32768 | Target width in pixels, from 1 to 32768. Optional when height is set. |
| height | Optional integer, 1 to 32768 | Target height in pixels, from 1 to 32768. Optional when width is set. An omitted side keeps the aspect ratio. |
| fit | Optional string, one of cover, contain, fill, inside, outside, default "cover" | How the image fits both sides: cover, contain, fill, inside, or outside. Defaults to cover. |
| withoutEnlargement | Optional boolean, default true | When true, the image is not enlarged past its current size. Defaults to true. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `dimension-required` | Neither resize dimension was supplied. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/resize.ts](../../../runtime/src/tools/image/resize.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/resize.vitest.ts](../../../runtime/tests/tools/image/resize.vitest.ts) | Vitest | Exercises image_resize behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image convert

**Image convert (image_convert)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Converts one image to jpeg, png, webp, or avif. Quality from 1 to 100 is visual quality for jpeg, webp, and avif, and the palette colour target for png. maxBytes caps the file size for jpeg, webp, and avif by lowering quality, never by resizing. It writes one re-encoded file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_convert. The maxBytes option is limited to JPEG, WebP, and AVIF. The handler rejects maxBytes with PNG, and refuses before writing if quality reduction to 1 still cannot meet the byte ceiling. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| format | Required string, one of jpeg, jpg, png, webp, avif | Target format: jpeg, png, webp, or avif. |
| quality | Optional integer, 1 to 100, default 80 | Quality from 1 to 100 on the sharp scale, higher is better. It is visual quality for jpeg, webp, and avif, and the palette colour target for png. Defaults to 80. |
| maxBytes | Optional integer, 1 to 100000000 | Largest allowed file size in bytes, for jpeg, webp and avif only. 100 KB is 100000 bytes. The tool lowers quality from the quality value toward 1 until the file fits, never resizes, and fails without writing when even quality 1 is too large. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `max-bytes-unreachable` | The output still exceeds maxBytes at the minimum quality. |
| `INVALID_INPUT` | `max-bytes-format` | maxBytes was paired with a format the handler does not size-cap. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/convert.ts](../../../runtime/src/tools/image/convert.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/convert.vitest.ts](../../../runtime/tests/tools/image/convert.vitest.ts) | Vitest | Exercises image_convert behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image crop

**Image crop (image_crop)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Crops one rectangular region from an image. The region must fit inside the image. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_crop. The requested rectangle must fit inside the decoded image. A region outside the source bounds is rejected. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| left | Required integer, 0 to 32767 | Distance from the left edge in pixels, from 0 to 32767. |
| top | Required integer, 0 to 32767 | Distance from the top edge in pixels, from 0 to 32767. |
| width | Required integer, 1 to 32768 | Width of the region in pixels, from 1 to 32768. |
| height | Required integer, 1 to 32768 | Height of the region in pixels, from 1 to 32768. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `region-exceeds-image` | The crop region does not fit inside the image. |

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/crop.ts](../../../runtime/src/tools/image/crop.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/crop.vitest.ts](../../../runtime/tests/tools/image/crop.vitest.ts) | Vitest | Exercises image_crop behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image compress

**Image compress (image_compress)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Compresses one jpeg, png, webp, or avif image in its own format. Quality from 1 to 100 is visual quality for jpeg, webp, and avif, and the palette colour target for png. Progressive applies to jpeg only. It writes one re-encoded file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_compress. The handler accepts supported image inputs and preserves their source format. An unsupported image format is refused. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| quality | Optional integer, 1 to 100, default 80 | Quality from 1 to 100 on the sharp scale, higher is better. It is visual quality for jpeg, webp, and avif, and the palette colour target for png. Defaults to 80. |
| progressive | Optional boolean, default true | True or false. A jpeg is written progressively when true. Ignored for png, webp, and avif. Defaults to true. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `UNSUPPORTED_FORMAT`.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/compress.ts](../../../runtime/src/tools/image/compress.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/compress.vitest.ts](../../../runtime/tests/tools/image/compress.vitest.ts) | Vitest | Exercises image_compress behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image rotate

**Image rotate (image_rotate)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Rotates one image by an angle in degrees. A turn that is not a multiple of 90 enlarges the canvas and fills the new corners with the background colour. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_rotate. The handler uses the supplied angle and fills expanded corners with the requested background color. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| angle | Required number, -360 to 360 | Rotation in degrees, from -360 to 360, positive clockwise. Any angle is accepted, not only quarter turns. |
| background | Optional string, pattern `^#[0-9a-fA-F]{6}$`, default "#000000" | Corner fill as #RRGGBB when the angle is not a multiple of 90. Defaults to #000000. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/rotate.ts](../../../runtime/src/tools/image/rotate.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/rotate.vitest.ts](../../../runtime/tests/tools/image/rotate.vitest.ts) | Vitest | Exercises image_rotate behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image flip

**Image flip (image_flip)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Mirrors one image horizontally, vertically, or both ways. The width and height stay the same. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_flip. The direction must match one of the three schema enum values. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| direction | Required string, one of horizontal, vertical, both | Which way to mirror the image: horizontal, vertical, or both. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/flip.ts](../../../runtime/src/tools/image/flip.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/flip.vitest.ts](../../../runtime/tests/tools/image/flip.vitest.ts) | Vitest | Exercises image_flip behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image probe

**Image probe (image_probe)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Reads the format, pixel size, channels, bit depth, colour space, density, alpha and byte size of one image. With preview it also returns a small JPEG of the picture, to name the file by what it shows. It writes no file and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_probe. The probe accepts image files. With preview enabled, it adds a JPEG preview when decoding succeeds and reports preview failure as a warning.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| preview | Optional boolean | true also returns a small JPEG of the content, at most 512 pixels on the longest side, so the picture can be seen before naming the file. A video gives one frame. Audio has no picture. Defaults to false. |

#### Error conditions

The handler does not declare an operation-specific MediaError code.

Operation-specific refusal conditions are summarized in the overview above. Shared path, capability, process, and output failures use the codes in the error reference.

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/probe.ts](../../../runtime/src/tools/image/probe.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/tools/media/preview.ts](../../../runtime/src/tools/media/preview.ts) | Shared | Shared behavior directly used by this handler. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/probe.vitest.ts](../../../runtime/tests/tools/image/probe.vitest.ts) | Vitest | Exercises image_probe behavior through the test suite. |
| [runtime/tests/tools/media/preview.vitest.ts](../../../runtime/tests/tools/media/preview.vitest.ts) | Vitest | Exercises image_probe behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

## Image batch resize

**Image batch resize (image_batch_resize)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Resizes one image into each listed size. It writes one file per size, all in one new numbered folder unless subfolder is false, or in the existing folder named by targetFolder, and never changes the input.

The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_batch_resize. The schema allows one to twenty entries. The handler rejects repeated output suffixes before writing. Common output naming and placement limits are defined in the linked shared entries.

### How It Works

The schema table lists the required and optional inputs, their limits, defaults, and accepted values. The handler applies any semantic checks noted above before processing. Shared path, placement, result, capability, and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming), and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

#### Inputs

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| sizes | Required array, 1 to 20 entries | One to 20 sizes. Each entry writes one file. |
| sizes[].width | Required integer, 1 to 32768 | Target width in pixels, from 1 to 32768. |
| sizes[].height | Optional integer, 1 to 32768 | Target height in pixels, from 1 to 32768. Optional. An omitted side keeps the aspect ratio. |
| sizes[].suffix | Required string, 1 to 16 characters, pattern `^[a-z0-9]([a-z0-9_-]{0,14}[a-z0-9])?$` | File-name token of 1 to 16 characters. Lowercase letters, digits, hyphens, and underscores, starting and ending with a letter or digit. |
| format | Optional string, one of jpeg, jpg, png, webp, avif | Output format: jpeg, png, webp, or avif. Optional. When omitted, the input format is kept. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

#### Error conditions

The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `duplicate-suffix` | Two batch entries use the same suffix. |

### Implementation

| File | Layer | Role |
|---|---|---|
| [src/tools/image/batch-resize.ts](../../../runtime/src/tools/image/batch-resize.ts) | Handler | Registers the tool schema and executes its operation. |
| [src/tools/image/sharp-output.ts](../../../runtime/src/tools/image/sharp-output.ts) | Shared | Shared processing behavior used by this tool family. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds the structured result and reads back written outputs. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [runtime/tests/tools/image/batch-resize.vitest.ts](../../../runtime/tests/tools/image/batch-resize.vitest.ts) | Vitest | Exercises image_batch_resize behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
