---
title: "Media Editor: Video editing tools, overlays"
description: "Feature catalog for the video editing tools category of the sk-media-editor skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Video add subtitles"
  - "video add subtitles"
  - "video_add_subtitles"
  - "Video add text overlay"
  - "video add text overlay"
  - "video_add_text_overlay"
  - "Video add image overlay"
  - "video add image overlay"
  - "video_add_image_overlay"
  - "Video add b roll"
  - "video add b roll"
  - "video_add_b_roll"
---

# Media Editor: Video editing tools, overlays

[All features](feature-catalog.md) · [Video add subtitles](#video-add-subtitles) · [Video add text overlay](#video-add-text-overlay) · [Video add image overlay](#video-add-image-overlay) · [Video add b roll](#video-add-b-roll)

---

## Video add subtitles

Use this when you want captions permanently visible in the picture. It burns one SubRip subtitle file into the video with the subtitles filter and the font folder that ships with the server.

### How it works

- It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- It never changes the input.
- The picture is re-encoded, so run time grows with file size.
- That means seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- The call returns when the work ends or when the timeout stops it. Splitting the file is a suggestion for the caller rather than something the server does on its own.
- The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_subtitles.
- The Inputs table below lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the semantic checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| subtitlePath | Required string, at least 1 characters | Absolute path of a .srt subtitle file under an allowed root, burned into the video. The file is not changed. |
| fontStyle | Optional object | Optional styling for the burned-in subtitles. An omitted key keeps the default styling of the subtitles filter. |
| fontStyle.fontName | Optional string, 1 to 64 characters, pattern `^[A-Za-z0-9 -]+$` | Font family to draw with. |
| fontStyle.fontSize | Optional integer, 1 to 1000 | Text height in pixels. |
| fontStyle.fontColor | Optional string, pattern `^#[0-9A-Fa-f]{6}$` | Colour of the text as #RRGGBB. |
| fontStyle.outlineColor | Optional string, pattern `^#[0-9A-Fa-f]{6}$` | Colour of the outline as #RRGGBB. |
| fontStyle.outlineWidth | Optional number, 0 to 100 | Outline thickness in pixels. |
| fontStyle.shadowColor | Optional string, pattern `^#[0-9A-Fa-f]{6}$` | Colour of the shadow as #RRGGBB. |
| fontStyle.shadowOffset | Optional number, 0 to 100 | Shadow distance in pixels. |
| fontStyle.alignment | Optional integer, 1 to 9 | ASS numpad position of the text, where 1 is bottom-left and 7 is top-left. |
| fontStyle.marginV | Optional integer, 0 to 1000 | Vertical margin in pixels. |
| fontStyle.marginL | Optional integer, 0 to 1000 | Left margin in pixels. |
| fontStyle.marginR | Optional integer, 0 to 1000 | Right margin in pixels. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain a video stream.
- The subtitle file must resolve inside an allowed root and be readable as a supported subtitle input.
- The handler declares these MediaError codes: `UNSUPPORTED_FORMAT`.
- Shared path, capability, process and output failures use the codes in the error reference.
- Common output naming and placement limits are defined in the linked shared entries.

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/add-subtitles.ts](../../../runtime/src/tools/video/add-subtitles.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg work in a temp folder and copies the kept file into the destination folder. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Parses the probe output into stream properties and checks that the required streams are present. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/add-subtitles.vitest.ts](../../../runtime/tests/tools/composition/add-subtitles.vitest.ts) | Test | Exercises video_add_subtitles behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video add text overlay

Use this when you want words on the picture of a video during chosen spans. It draws one or more timed text overlays, one drawtext filter per element.

### How it works

- It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- It never changes the input.
- The picture is re-encoded, so run time grows with file size.
- That means seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- The call returns when the work ends or when the timeout stops it. Splitting the file is a suggestion for the caller rather than something the server does on its own.
- The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_text_overlay.
- The Inputs table below lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the semantic checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| textElements | Required array, 1 to 50 entries | Text overlays to draw, one per element. Use 1 to 50 elements. Each one is drawn between its own start and end time. |
| textElements[].text | Required string, 1 to 1000 characters | Text to draw, 1 to 1000 characters. It is drawn exactly as written, so a % is a plain character. |
| textElements[].startTime | Required number or string | When the text starts being drawn, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. |
| textElements[].endTime | Required number or string | When the text stops being drawn, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. It must be greater than startTime. |
| textElements[].position | Optional string, one of top_left, top-left, top_center, top-center, top_right, top-right, center_left, center-left, center, center_right, center-right, bottom_left, bottom-left, bottom_center, bottom-center, bottom_right, bottom-right, default "bottom_center" | Where the text sits on the frame: top_left, top_center, top_right, center_left, center, center_right, bottom_left, bottom_center or bottom_right. Defaults to bottom_center. |
| textElements[].fontSize | Optional integer, 1 to 1000, default 24 | Height of the text in pixels, from 1 to 1000. Defaults to 24. |
| textElements[].fontColor | Optional string, pattern `^#[0-9A-Fa-f]{6}$`, default "#FFFFFF" | Colour of the text as #RRGGBB. Defaults to #FFFFFF. |
| textElements[].box | Optional boolean, default false | When true, a filled box is drawn behind the text. Defaults to false. |
| textElements[].boxColor | Optional string, pattern `^#[0-9A-Fa-f]{6}$`, default "#000000" | Colour of the box as #RRGGBB. Defaults to #000000. |
| textElements[].boxOpacity | Optional number, 0 to 1, default 0.5 | Opacity of the box from 0 to 1, where 0 is invisible and 1 is solid. Defaults to 0.5. |
| textElements[].boxBorderWidth | Optional integer, 0 to 100, default 0 | Space between the text and the box edge in pixels, from 0 to 100. Defaults to 0. |
| textElements[].fontPath | Optional string, at least 1 characters | Absolute path of a font file to draw with, inside an allowed root. Omitted means the font that ships with the server. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The input must contain a video stream.
- End time must follow start time.
- A requested font path must be allowed and the selected font must exist.
- Common output naming and placement limits are defined in the linked shared entries.
- The handler declares these MediaError codes: `INTERNAL`, `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `end-not-after-start` | The overlay end time does not follow its start time. |
| `INTERNAL` | `missing-font` | The source records this handler reason. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/add-text-overlay.ts](../../../runtime/src/tools/video/add-text-overlay.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg work in a temp folder and copies the kept file into the destination folder. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Parses the probe output into stream properties and checks that the required streams are present. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/add-text-overlay.vitest.ts](../../../runtime/tests/tools/composition/add-text-overlay.vitest.ts) | Test | Exercises video_add_text_overlay behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video add image overlay

Use this when you want an image on the picture of a video for part of the playback. It places one scaled image at a chosen position and with an optional opacity.

### How it works

- It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- It never changes the input.
- The picture is re-encoded, so run time grows with file size.
- That means seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- The call returns when the work ends or when the timeout stops it. Splitting the file is a suggestion for the caller rather than something the server does on its own.
- The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_image_overlay.
- The Inputs table below lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the semantic checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| imagePath | Required string, at least 1 characters | Absolute path of the image to place over the video, inside an allowed root. The file is not changed. |
| position | Optional string, one of top_left, top-left, top_center, top-center, top_right, top-right, center_left, center-left, center, center_right, center-right, bottom_left, bottom-left, bottom_center, bottom-center, bottom_right, bottom-right, default "top_right" | Where the image sits on the frame: top_left, top_center, top_right, center_left, center, center_right, bottom_left, bottom_center or bottom_right. Defaults to top_right. |
| opacity | Optional number, 0 to 1 | Opacity of the image from 0 to 1, where 0 is invisible and 1 is solid. Omitted keeps the alpha the image itself carries. |
| startTime | Optional number or string | When the image starts being drawn, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. Omitted starts at the beginning of the video. |
| endTime | Optional number or string | When the image stops being drawn, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. It must be later than startTime. Omitted runs to the end of the video. |
| width | Optional integer, 1 to 32768 | Width of the image in pixels, from 1 to 32768. Omitted means the width follows from height. |
| height | Optional integer, 1 to 32768 | Height of the image in pixels, from 1 to 32768. Omitted means the height follows from width. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The video and overlay image must resolve inside allowed roots.
- End time, when supplied with start time, must be later.
- Common output naming and placement limits are defined in the linked shared entries.
- The handler declares these MediaError codes: `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `end-not-after-start` | The overlay end time does not follow its start time. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/add-image-overlay.ts](../../../runtime/src/tools/video/add-image-overlay.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg work in a temp folder and copies the kept file into the destination folder. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Parses the probe output into stream properties and checks that the required streams are present. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/add-image-overlay.vitest.ts](../../../runtime/tests/tools/composition/add-image-overlay.vitest.ts) | Test | Exercises video_add_image_overlay behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.

---

## Video add b roll

Use this when you want other clips to appear over a main video. It overlays one or more clips as timed overlays, each at its own position and shown length, with optional fades. Every clip starts from its first frame when its window opens.

### How it works

- It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder.
- It never changes an input.
- The picture is re-encoded, so run time grows with file size.
- That means seconds under 100 MB, up to a few minutes from 100 MB to 1 GB and minutes to tens of minutes above 1 GB.
- The call returns when the work ends or when the timeout stops it.
- The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_b_roll.
- The Inputs table below lists the required and optional inputs, their limits, defaults and accepted values. The handler applies the semantic checks in Limits before processing.
- Shared path, placement, result, capability and process behavior is documented in the [error reference](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape), [output naming](features--project-shared-behavior-and-quality.md#output-naming) and [output placement](features--project-shared-behavior-and-quality.md#output-placement).

| Input | Schema limit | Role |
|---|---|---|
| inputPath | Required string, at least 1 characters | Absolute media path inside an allowed root. |
| clips | Required array, 0 to 50 entries | Clips to overlay, one entry each. Use 1 to 50 entries. Every clip is shown from its own insertAt for its own length, in insertAt order. |
| clips[].clipPath | Required string, at least 1 characters | Absolute path of the clip to overlay, inside an allowed root. The file is not changed. |
| clips[].insertAt | Required number or string | When the clip starts being shown, in seconds. Accepts a number of seconds, a plain numeric string, HH:MM:SS, HH:MM:SS.mmm, or MM:SS. It must be less than the main video's duration. |
| clips[].duration | Optional number, greater than 0 | Seconds of the clip to show. Defaults to the clip's own duration. Use a value greater than 0. |
| clips[].position | Optional string, one of top_left, top-left, top_center, top-center, top_right, top-right, center_left, center-left, center, center_right, center-right, bottom_left, bottom-left, bottom_center, bottom-center, bottom_right, bottom-right, fullscreen, default "fullscreen" | Where the clip sits on the frame: top_left, top_center, top_right, center_left, center, center_right, bottom_left, bottom_center, bottom_right or fullscreen. Defaults to fullscreen. |
| clips[].scale | Optional number, 0.01 to 10 | Size factor of the clip's own size for the grid positions, from 0.01 to 10. Defaults to 0.5. A fullscreen clip always fills the frame, so scale cannot be set there. |
| clips[].fadeIn | Optional boolean, default false | When true, the clip fades in from black as its window opens. Defaults to false. |
| clips[].fadeOut | Optional boolean, default false | When true, the clip fades out to black before its window ends. Defaults to false. |
| clips[].fadeDuration | Optional number, greater than 0, default 0.5 | Seconds each fade lasts. Use a value greater than 0. Defaults to 0.5. |
| outputName | Required string, 1 to 64 characters, pattern `^[^/\\]+$` | Output description. Required for writing tools. 1 to 64 characters, with no slash or backslash. |
| fileName | Optional string, 1 to 64 characters, pattern `^[^/\\]+$` | Optional readable file name. 1 to 64 characters, with no slash or backslash. |
| subfolder | Optional boolean | Optional placement flag. true creates a numbered folder. false uses the export root. |
| targetFolder | Optional string, 1 to 80 characters | Optional existing numbered folder. 1 to 80 characters. Cannot pair with subfolder false. |

### Limits

- The schema permits up to fifty clips, but the handler rejects an empty list.
- Each insert point must precede the main video's end.
- Each clip must have usable duration.
- Fullscreen clips cannot specify scale.
- Common output naming and placement limits are defined in the linked shared entries.
- The handler declares these MediaError codes: `INTERNAL`, `INVALID_INPUT`.

| Code | Reason | Condition |
|---|---|---|
| `INVALID_INPUT` | `empty` | No b-roll clips were supplied. |
| `INVALID_INPUT` | `scale-with-fullscreen` | A fullscreen b-roll clip also supplied a scale. |
| `INVALID_INPUT` | `past-end` | A b-roll clip starts at or after the main video ends. |
| `INVALID_INPUT` | `duration-unavailable` | A b-roll clip has no usable duration. |

### Source

| File | Type | Role |
|---|---|---|
| [src/tools/video/add-b-roll.ts](../../../runtime/src/tools/video/add-b-roll.ts) | Code | Registers the tool schema and executes its operation. |
| [src/tools/video/copy-then-encode.ts](../../../runtime/src/tools/video/copy-then-encode.ts) | Code | Runs the ffmpeg work in a temp folder and copies the kept file into the destination folder. |
| [src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Parses the probe output into stream properties and checks that the required streams are present. |
| [src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines shared output naming and placement inputs where used. |
| [src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates or validates the destination and writes without replacement. |
| [src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds the structured result and reads back written outputs. |
| [runtime/tests/tools/composition/add-b-roll.vitest.ts](../../../runtime/tests/tools/composition/add-b-roll.vitest.ts) | Test | Exercises video_add_b_roll behavior through the test suite. |

### Related

- [Output naming](features--project-shared-behavior-and-quality.md#output-naming) - Shared name limits and fallback behavior.
- [Output placement](features--project-shared-behavior-and-quality.md#output-placement) - Shared destination and collision behavior.
