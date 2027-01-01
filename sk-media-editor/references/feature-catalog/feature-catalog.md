---
title: "Media Editor: Feature Catalog"
description: "Unified current-state inventory of the Media Editor tools, runtime interfaces, package behavior, and quality gates."
last_updated: "2026-10-04"
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Media Editor"
  - "media editing tools"
  - "feature catalog"
---

# Media Editor: Feature Catalog

This document catalogs the Media Editor runtime and the skill and Project behaviors built around it. Each entry summarizes current behavior and links to one feature file with implementation and validation anchors.

## OVERVIEW

Use this catalog as the current inventory for the Media Editor system. It covers the registered media tools, shared runtime behavior, command-line and distribution surfaces, skill and Project routes, and quality checks.

## IMAGE TOOLS

### Image resize

Resizes one image to a width, a height, or both. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_resize. The schema permits either dimension to be omitted, but the handler rejects a call with neither width nor height. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-resize)

### Image convert

Converts one image to jpeg, png, webp, or avif. Quality from 1 to 100 is visual quality for jpeg, webp, and avif, and the palette colour target for png. maxBytes caps the file size for jpeg, webp, and avif by lowering quality, never by resizing. It writes one re-encoded file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_convert. The maxBytes option is limited to JPEG, WebP, and AVIF. The handler rejects maxBytes with PNG, and refuses before writing if quality reduction to 1 still cannot meet the byte ceiling. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-convert)

### Image crop

Crops one rectangular region from an image. The region must fit inside the image. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_crop. The requested rectangle must fit inside the decoded image. A region outside the source bounds is rejected. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-crop)

### Image compress

Compresses one jpeg, png, webp, or avif image in its own format. Quality from 1 to 100 is visual quality for jpeg, webp, and avif, and the palette colour target for png. Progressive applies to jpeg only. It writes one re-encoded file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_compress. The handler accepts supported image inputs and preserves their source format. An unsupported image format is refused. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-compress)

### Image rotate

Rotates one image by an angle in degrees. A turn that is not a multiple of 90 enlarges the canvas and fills the new corners with the background colour. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_rotate. The handler uses the supplied angle and fills expanded corners with the requested background color. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-rotate)

### Image flip

Mirrors one image horizontally, vertically, or both ways. The width and height stay the same. It writes one file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_flip. The direction must match one of the three schema enum values. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-flip)

### Image probe

Reads the format, pixel size, channels, bit depth, colour space, density, alpha and byte size of one image. With preview it also returns a small JPEG of the picture, to name the file by what it shows. It writes no file and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_probe. The probe accepts image files. With preview enabled, it adds a JPEG preview when decoding succeeds and reports preview failure as a warning.

See [features--image-tools.md](features--image-tools.md#image-probe)

### Image batch resize

Resizes one image into each listed size. It writes one file per size, all in one new numbered folder unless subfolder is false, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe image_batch_resize. The schema allows one to twenty entries. The handler rejects repeated output suffixes before writing. Common output naming and placement limits are defined in the linked shared entries.

See [features--image-tools.md](features--image-tools.md#image-batch-resize)

## AUDIO TOOLS

### Audio extract

Extracts the audio track from a video or audio file into a file of its own. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_extract. The input must contain an audio stream. A video input contributes its audio track. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-extract)

### Audio convert

Changes the container of one audio file. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_convert. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-convert)

### Audio convert properties

Changes an audio file's container and can set its bitrate, sample rate, and channel count. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_convert_properties. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-convert-properties)

### Audio set bitrate

Re-encodes one audio file at a target bitrate. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_bitrate. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-set-bitrate)

### Audio set sample rate

Re-encodes one audio file at a target sample rate. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_sample_rate. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-set-sample-rate)

### Audio set channels

Re-encodes one audio file at a target channel count. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe audio_set_channels. The input must contain an audio stream. A video input keeps its audio and drops its picture. Common output naming and placement limits are defined in the linked shared entries.

See [features--audio-tools.md](features--audio-tools.md#audio-set-channels)

## VIDEO FORMAT TOOLS

### Video convert

Changes the container of one video. A stream copy is tried first, and both streams are re-encoded only when the new container rejects that copy. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_convert. The input must contain a video stream. Requested container and codec combinations are checked before output. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-convert)

### Video convert properties

Changes a video's container and can set its resolution, codecs, bitrates, frame rate, and audio properties. It writes that file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_convert_properties. The input must contain a video stream. Resolution values accept the forms described by the schema. The handler rejects values outside its supported range. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md#video-convert-properties)

### Video set resolution

Scales one video to a target picture size. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_resolution. The input must contain a video stream. The handler rejects a requested dimension outside the supported range. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-set-resolution)

### Video set codec

Re-encodes the picture of one video as libx264, libx265, or libvpx-vp9. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_codec. The input must contain a video stream. The chosen codec must be supported by the runtime and the installed ffmpeg build. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-set-codec)

### Video set bitrate

Re-encodes the picture of one video at a target bitrate. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_bitrate. The input must contain a video stream. The requested bitrate must be valid and the encoder available. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-set-bitrate)

### Video set frame rate

Re-encodes the picture of one video at a target frame rate. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_frame_rate. The input must contain a video stream. The frame rate is bounded by the schema and capability checks. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-set-frame-rate)

### Video set aspect ratio

Fits one video to a target aspect ratio by padding it or by cropping it. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_aspect_ratio. The input must contain a video stream. The ratio must parse as a valid width-to-height pair, and the selected crop or pad mode must be supported. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-video-properties.md](features--video-format-tools-video-properties.md#video-set-aspect-ratio)

### Video set audio codec

Re-encodes the audio track of one video as aac, libmp3lame, or libopus, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_audio_codec. The input must contain both a video stream and an audio stream. The requested audio encoder must be available. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md#video-set-audio-codec)

### Video set audio bitrate

Re-encodes the audio track of one video at a target bitrate, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_audio_bitrate. The input must contain video and audio streams. The requested audio bitrate is checked before encoding. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md#video-set-audio-bitrate)

### Video set audio sample rate

Re-encodes the audio track of one video at a target sample rate in hertz, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_audio_sample_rate. The input must contain video and audio streams. The requested sample rate is checked before encoding. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md#video-set-audio-sample-rate)

### Video set audio channels

Re-encodes the audio track of one video at a target channel count, copying the picture when it can. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_audio_channels. The input must contain video and audio streams. The requested channel count is checked before encoding. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-format-tools-audio-properties.md](features--video-format-tools-audio-properties.md#video-set-audio-channels)

## VIDEO EDITING TOOLS

### Video trim

Cuts one video to the span between two times. A stream copy is tried first, and the video is re-encoded only when that copy cannot be stored. It writes the file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_trim. The input must contain a video stream. The end time must be later than the start time. Times beyond the media duration are clamped to the end of the file. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md#video-trim)

### Video concat

Joins two or more videos into one file, in the order they are given. Without a transition every clip is normalized to the size and frame rate of the first clip and the clips are joined end to end. With a transition exactly two clips are blended into one another. It writes one MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with the total file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_concat. The input list has two to fifty paths. A transition requires exactly two clips and a duration. A duration without a transition is rejected, and the transition must be shorter than the first clip. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md#video-concat)

### Video set speed

Changes how fast a video plays, speeding the picture up or slowing it down while the audio tempo follows the same factor. It writes the result as an MP4 file in the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_set_speed. The input must contain a video stream. The speed factor is greater than zero and no more than 100. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md#video-set-speed)

### Video add subtitles

Burns one SubRip subtitle file into one video, using the subtitles filter and the font folder that ships with the server. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB. The call returns when the work ends or when the timeout stops it, and splitting the file is a suggestion for the caller rather than something the server does on its own.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_subtitles. The input must contain a video stream. The subtitle file must resolve inside an allowed root and be readable as a supported subtitle input. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-overlays.md](features--video-editing-tools-overlays.md#video-add-subtitles)

### Video add text overlay

Draws one or more timed text overlays over a video, one drawtext filter per element. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB. The call returns when the work ends or when the timeout stops it, and splitting the file is a suggestion for the caller rather than something the server does on its own.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_text_overlay. The input must contain a video stream. End time must follow start time. A requested font path must be allowed, and the selected font must exist. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-overlays.md](features--video-editing-tools-overlays.md#video-add-text-overlay)

### Video add image overlay

Places one scaled image over a video for a time span, at a chosen position and with an optional opacity. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB. The call returns when the work ends or when the timeout stops it, and splitting the file is a suggestion for the caller rather than something the server does on its own.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_image_overlay. The video and overlay image must resolve inside allowed roots. End time, when supplied with start time, must be later. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-overlays.md](features--video-editing-tools-overlays.md#video-add-image-overlay)

### Video add b roll

Overlays one or more clips onto a main video as timed overlays, each at its own position and shown length, with optional fades. Every clip starts from its first frame when its window opens. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes an input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB. The call returns when the work ends or when the timeout stops it.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_b_roll. The schema permits up to fifty clips, but the handler rejects an empty list. Each insert point must precede the main video's end, each clip must have usable duration, and fullscreen clips cannot specify scale. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-overlays.md](features--video-editing-tools-overlays.md#video-add-b-roll)

### Video add fade

Adds one fade from black at the start or one fade to black at the end of a video. It writes one new MP4 file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. The picture is re-encoded, so run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_add_fade. The input must contain a video stream. The fade duration must be positive and no longer than the video. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md#video-add-fade)

### Video hls ladder

Encodes one video into an HLS ladder for streaming: one master playlist, one playlist per selected rung (1080p, 720p, 480p, 360p) and H.264 segments beside every playlist, all inside one new numbered folder. A rung taller than the source is left out and named in the result. It never changes the input and drops the audio track. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe video_hls_ladder. Rungs must not repeat. Rungs taller than the source are dropped, and the call fails if no requested rung fits. Common output naming and placement limits are defined in the linked shared entries.

See [features--video-editing-tools-timeline.md](features--video-editing-tools-timeline.md#video-hls-ladder)

## MEDIA UTILITY TOOLS

### Media health

Reports the server version, where ffmpeg and ffprobe were found, which encoders and filters they offer, the image engine versions, and the folders and limits in effect. It runs without reading any media file. It reports local paths.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_health. The call succeeds as a report when binaries are missing. Missing ffmpeg or ffprobe is reported in the returned fields. Its `nextStep` field names `media_setup_ffmpeg` when a binary is missing and is null otherwise, so the command line and MCP clients read the same next step.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-health)

### Media probe

Reads container and stream metadata from one image, audio or video file with ffprobe: format name, duration, size and bit rate, plus the codec, pixel size, frame rate, sample rate and channel layout of every stream. With preview it also returns one small JPEG frame, to name the file by what it shows. It writes nothing, creates no output folder, and never changes the input.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_probe. The input must be readable by ffprobe. Preview failure is a warning and does not discard metadata.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-probe)

### Media rename

Gives one image, video or audio file inside the export folder a readable name. A generic name such as "CleanShot 2026-10-03 at 16.46.54-converted.webp" becomes "team-offsite-hero.webp" for the name "team offsite hero". The name is slugged to lowercase words joined by hyphens, the file keeps its extension and its folder, and an existing file is never overwritten. Files outside the export folder are refused.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_rename. The source must be a supported image, video, audio, playlist, or segment inside the export root. The destination keeps the extension, and an existing file is refused rather than overwritten.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-rename)

### Media repair

Diagnoses a damaged or partly readable video or audio file with ffprobe, then rewrites it with a matching ffmpeg pass: remux copies the streams into a fresh container, which repairs a missing or broken index or timestamp table. Reencode rebuilds the streams as H.264 and AAC (AAC alone for audio), which repairs damaged or cut-short streams. It writes one new file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_repair. The diagnosis must find at least one audio or video stream. Strategy selects remux, reencode, or an automatic copy followed by decode check and a reencode fallback. Common output naming and placement limits are defined in the linked shared entries.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-repair)

### Media remove silence

Finds silent stretches in an audio or video file and keeps the loud parts, so the result plays back to back. A file with no audio stream is refused. It writes one new file into the export root, in a new numbered folder when subfolder is true, or in the existing folder named by targetFolder, and never changes the input. Run time grows with file size: seconds under 100 MB, up to a few minutes from 100 MB to 1 GB, and minutes to tens of minutes above 1 GB.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_remove_silence. The input must contain an audio stream and a readable duration. If every stretch is silent at the selected threshold, the call is rejected. Common output naming and placement limits are defined in the linked shared entries.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-remove-silence)

### Media setup ffmpeg

Finds ffmpeg and ffprobe, and downloads a pinned build of either one that is missing after the user consents. The first call returns the planned download, with its URL, size, SHA-256 and destination, for the user to review, and `consent: true` must only be passed after the user accepts it.
The handler is registered in the runtime tool registry. Its published schema is available through media-editor describe media_setup_ffmpeg. The tool reports the pinned URL, size, SHA-256, and destination before installation. Missing user consent, unsupported platform, missing license text, download failure, checksum mismatch, and post-install resolution failure are explicit errors.

See [features--media-utility-tools.md](features--media-utility-tools.md#media-setup-ffmpeg)

## SHARED TOOL BEHAVIOR

### Output naming

Media Editor derives stable output names from the input and operation or from a readable name supplied by the caller.
outputName names numbered folders. fileName names a result file and is limited to one path segment. The shared writer slugifies names, preserves the output extension, and avoids overwriting an existing result.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#output-naming)

### Output placement

Writing tools place one result in the export root and can group multi-file results in numbered folders.
A call can force a new numbered folder with subfolder. Later calls can target an existing numbered folder through targetFolder. The target must be a direct child of the export root and must already exist.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#output-placement)

### Path guard and allowed folders

Media Editor resolves input files only inside configured allowed roots and checks paths again before a process uses them.
Input paths must be absolute and identify readable regular files. The path guard resolves roots and candidates, rejects paths outside configured roots, and detects changed inputs before processing.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#path-guard-and-allowed-folders)

### Error codes and result shape

Tool failures use a fixed error-code set, while successful calls return a common structured result with tool-specific fields.
Successful results include tool, outputs, warnings, and elapsedMs. Each output entry reports its path, byte size, media type, and available read-back fields. Failures carry a code, message, and details object.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#error-codes-and-result-shape)

### Persistent probe cache

Probe results are cached under the configured data folder and reused only when the binary identity still matches.
The cache stores entries in probes.json and writes updates atomically. Its identity includes the resolved probe binary path, binary version, and the binary file's size and modification time. Media probes of input files are not cached. Concurrent requests for the same probe share in-flight work.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#persistent-probe-cache)

### Preview image

Probe tools can return a small JPEG preview for image and video input.
Image previews are scaled inside a 512-pixel longest edge. Video previews extract one frame at one quarter of the reported duration, then apply the same image scaling. Audio has no picture. A failed optional preview becomes a warning.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#preview-image)

### FFmpeg resolution and pinned builds

Media Editor locates ffmpeg and ffprobe through configured, bundled, installed, and system candidates, with pinned build metadata for supported platforms.
The resolver verifies candidates before accepting them and caches successful resolutions. The pinned-build table defines platform keys, artifact URLs, archive formats, digests, versions, and executable names. The setup tool installs only after consent.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#ffmpeg-resolution-and-pinned-builds)

## COMMAND LINE

### Media editor command

The media-editor command exposes tool discovery, schema inspection, health reporting, and one-tool execution.
list returns the registered tool names and descriptions. describe prints one tool schema. health reports the runtime environment. A tool-name subcommand runs that handler as a single call.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#media-editor-command)

### Argument input

A media-editor tool call reads its JSON arguments from exactly one of --args, --args-file, or standard input.
--args parses inline JSON. --args-file reads JSON from the named file. With neither option, a piped standard input supplies the argument object. On an interactive terminal the call starts from an empty object. Conflicting argument sources are rejected as usage errors.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#argument-input)

### Runtime options

The command accepts folder, timeout, and data-directory options for one CLI process.
--allowed-dir can be repeated to add readable roots. --output-dir chooses the export destination. --data-dir chooses persistent data storage. --timeout sets the per-run limit. Command options override matching environment settings. With no flag and no matching environment value, the allowed root is the project folder and the output folder is `<project folder>/media files/export`. The project folder is the working folder, or the folder that holds `media files` when the command starts inside one.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#runtime-options)

### Stdout contract exit codes and signal cleanup

The CLI writes one JSON result to stdout, sends logs to stderr, and returns distinct process exit codes for success, tool error, usage error, startup error, and signals.
Success exits with 0. A tool error exits with 1. Usage and argument errors exit with 2. Startup errors exit with 3. SIGINT and SIGTERM return 130 and 143 after active child processes and temporary outputs are cleaned up.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#stdout-contract-exit-codes-and-signal-cleanup)

## DISTRIBUTION

### MCP server entry

The MCP server starts on stdio and registers the runtime tool roster with the server SDK.
The server creates tool context and exposes registered tools through the MCP protocol. The Desktop extension manifest starts dist/index.js. The Claude Code plugin uses the separate CLI entry and does not register an MCP server.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#mcp-server-entry)

### Claude Desktop extension bundle

The Desktop extension manifest packages the MCP server, declares its tools, and exposes allowed-directory and output-directory settings.
The bundle includes the compiled server, production dependencies, assets, notices, and the matching pinned ffmpeg and ffprobe build. The build process validates the manifest, packs the extension, re-reads the artifact, and checks its contents.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#claude-desktop-extension-bundle)

### Claude Code plugin

The Claude Code plugin ships the Media Editor skill and bin shims that invoke the media-editor CLI.
The POSIX and Windows shims run node against server/dist/cli.js. The plugin manifest contains no MCP server registration. The plugin build rejects an MCP registration and checks the copied skill and staged server.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#claude-code-plugin)

### Bundle and plugin build scripts

Build scripts compile the runtime, create per-platform Desktop extension bundles, fill the Claude Code plugin, and run tests on pinned binaries.
npm run bundle accepts one platform target or all supported targets. npm run plugin fills the plugin from a built bundle. npm run test:pinned places the machine's pinned binaries and runs Vitest with the pinned binary directory configured.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#bundle-and-plugin-build-scripts)

## SKILL BEHAVIOR

### Skill route order

The skill tries the media-editor command first, uses hand-written ffmpeg guidance when the command is unavailable, and falls back to advice when neither route can execute.
The skill checks command availability before processing. When the CLI is unavailable, it checks for local ffmpeg and ffprobe. Unsupported or unavailable execution becomes exact command guidance or a setup offer, without a claimed file write.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#skill-route-order)

### Tool check behavior

The skill verifies the available Media Editor command or local ffmpeg capabilities before it reports a processing result.
The command route uses media-editor health and tool descriptions. The local route checks ffmpeg and the encoders or filters needed by the selected operation. To look at a file before naming it, the local route renders one small preview into the system temp folder, never under `media files/`. It writes with `-n`, never `-y`, runs trial encodes for a size target in the temp folder and writes the confirmed name once, so no export is replaced. A missing binary or capability is reported before processing. When `media-editor health` sets `nextStep` to `media_setup_ffmpeg`, the skill runs that tool without consent in the same turn and puts the download plan in its one question.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#tool-check-behavior)

### Skill naming and placement gate

Before the first write, the skill asks one question that proposes readable names and one destination for the requested outputs.
The gate confirms the output name or names and whether files go in the export root or one numbered folder. For a multi-call batch, the skill carries the first returned targetFolder into later tool calls. Every other clarification joins the same question. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#skill-naming-and-placement-gate)

### Plain-language routing

The skill reads the request in plain words, in English or Dutch. A stated wish wins over topic words and file names. With two wishes, the first one in the text wins.
Every wish leads to image, audio, video, streaming, repair or one plain question. The route contract publishes fixtures and a differential script that checks the skill router against the contract.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#plain-language-routing)

### Skill export delivery

After a skill operation writes a result, the skill reports the path and reads back the file when the route supports it.
The response distinguishes a successful file write from advice or a refusal. The operation result supplies the output path and any returned media details. A project run without execution tools cannot claim the same delivery.

See [features--command-line-distribution-and-skill.md](features--command-line-distribution-and-skill.md#skill-export-delivery)

## PROJECT BEHAVIOR

### Project kernel and knowledge files

The Claude Project package combines its Custom Instructions kernel with attached knowledge files for operation recipes and decision rules.
The kernel defines project identity, routing, clarification, boundaries, and the no-execution truth. Its boundaries lead an oversized request with the limit: the input is named as very large with its cost in time and disk, and a lighter path such as splitting the source or a shorter quality ladder comes before the full-file route. Knowledge files provide image, video, audio, HLS, setup, and interactive guidance. These files describe behavior for the hosted Project surface.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#project-kernel-and-knowledge-files)

### Desktop extension route

Claude Desktop connects to the Media Editor MCP server through the extension bundle and supplies its configured allowed and output directories.
The extension manifest starts the Node MCP server, declares its tools, and asks for allowed directories. With the extension connected, the Project routes work through those tools. The Project hand-off still depends on host availability. The tools take absolute paths and cannot list a folder, so the Project builds each input path from the allowed folders `media_health` reports and the file name the user gave. When a request names no file, the Project asks for its name instead of guessing one.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#desktop-extension-route)

### Project no-execution truth

Without connected Media Editor tools, the Project gives an exact command and check and does not claim to edit or save a file.
The Project can provide a local command, destination, and verification steps. If connected tools are present, the route may call those tools and report their returned paths. The hosted Project alone does not execute local files. In Repair Mode without the tools, the Project answers at once with the `ffprobe` diagnosis, the remux repair command under a proposed readable name, a re-encode fallback and the delivery fields. A question about the symptom follows the commands and never replaces them. The first command reply of a conversation also offers once, on the line before the attestation, to walk the user through installing the Media Editor extension. A reply that notices a mistake in a command it already gave repeats the whole corrected command, never a prose patch.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#project-no-execution-truth)

### Project naming and placement gate

Before a connected Project tool writes, it asks one question that confirms readable names and one output location for the requested files.
The Project presents names and destination before the first write. For a multi-call batch, it reuses the returned numbered target folder so the outputs stay together. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#project-naming-and-placement-gate)

## QUALITY GATES

### Router contract fixtures and differential

The router benchmark checks how plain requests route against fixtures and compares the contract with the current skill router.
The fixture runner executes the routing cases. The differential script reports mismatches between contract outcomes and router behavior. Manual scenarios also exercise first-command precedence and selected aliases.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#router-contract-fixtures-and-differential)

### Rule parity script

The rule parity script compares selected skill rules with their Claude Project counterparts and reports parity findings.
The script reads a declared set of source and Project text, normalizes the selected rules, and checks the parity contract. The parity benchmark wrappers call shared validators in the Claude Project Sync Loop.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#rule-parity-script)

### Twin divergence grader and report check

The grader compares skill and Project scenario outcomes for declared twin pairs and checks the report for reply lint findings.
The twin grader reads scenario results and identifies agreement or divergence for paired cases. check_report.sh runs the reply lint and twin comparison against a report directory. Findings remain report results and do not edit the source package.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#twin-divergence-grader-and-report-check)

### Parity wrappers

The parity directory exposes Media Editor wrapper commands for shared parity, query, residency, and receipt checks.
Each wrapper changes to the parity directory and invokes the corresponding shared script with the Media Editor system identifier. The wrappers declare exit behavior in their headers.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#parity-wrappers)

### Runtime test suites and pinned run

The Vitest suites cover runtime modules, server dispatch, every tool family, CLI behavior, and package builds, with a separate runner for pinned ffmpeg binaries.
The tool suites use generated media and a local in-memory MCP client. test:pinned places verified platform binaries and runs Vitest with the pinned directory. Package scripts also cover bundle and plugin contents.

See [features--project-shared-behavior-and-quality.md](features--project-shared-behavior-and-quality.md#runtime-test-suites-and-pinned-run)
