---
title: "Media Editor: PROJECT SHARED BEHAVIOR AND QUALITY"
description: "Feature catalog for PROJECT BEHAVIOR, SHARED TOOL BEHAVIOR and QUALITY GATES."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Project kernel and knowledge files"
  - "project kernel and knowledge files"
  - "Custom Instructions.md"
  - "Desktop extension route"
  - "desktop extension route"
  - "manifest.json"
  - "Project no-execution truth"
  - "project no-execution truth"
  - "Project naming and placement gate"
  - "project naming and placement gate"
  - "Output naming"
  - "output naming"
  - "output-folder.ts"
  - "Output placement"
  - "output placement"
  - "Path guard and allowed folders"
  - "path guard and allowed folders"
  - "path-guard.ts"
  - "Error codes and result shape"
  - "error codes and result shape"
  - "MediaError"
  - "Persistent probe cache"
  - "persistent probe cache"
  - "PersistentProbeCache"
  - "Preview image"
  - "preview image"
  - "previewField"
  - "FFmpeg resolution and pinned builds"
  - "ffmpeg resolution and pinned builds"
  - "ffmpeg-resolver.ts"
  - "Router contract fixtures and differential"
  - "router contract fixtures and differential"
  - "route_contract.py"
  - "Rule parity script"
  - "rule parity script"
  - "rule_parity.py"
  - "Twin divergence grader and report check"
  - "twin divergence grader and report check"
  - "twin_divergence.py"
  - "Parity wrappers"
  - "parity wrappers"
  - "run_parity.sh"
  - "Runtime test suites and pinned run"
  - "runtime test suites and pinned run"
  - "test:pinned"
---

# Media Editor: PROJECT SHARED BEHAVIOR AND QUALITY

## Project kernel and knowledge files

**Project kernel and knowledge files (Custom Instructions.md)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The Claude Project package combines its Custom Instructions kernel with attached knowledge files for operation recipes and decision rules.

The kernel defines project identity, routing, clarification, boundaries, and the no-execution truth. Its boundaries lead an oversized request with the limit: the input is named as very large with its cost in time and disk, and a lighter path such as splitting the source or a shorter quality ladder comes before the full-file route. Knowledge files provide image, video, audio, HLS, setup, and interactive guidance. These files describe behavior for the hosted Project surface.

### How It Works

The kernel defines project identity, routing, clarification, boundaries, and the no-execution truth. Its boundaries lead an oversized request with the limit: the input is named as very large with its cost in time and disk, and a lighter path such as splitting the source or a shorter quality ladder comes before the full-file route. Knowledge files provide image, video, audio, HLS, setup, and interactive guidance. These files describe behavior for the hosted Project surface.

### Implementation

| File | Layer | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Shared | Defines project identity and instruction kernel. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Image Operations.md` | Reference | Provides image operation guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Image%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Video And Audio Operations.md` | Reference | Provides video and audio guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Video%20And%20Audio%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Reference - HLS Video Conversion.md` | Reference | Provides the HLS recipe. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20HLS%20Video%20Conversion.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Media Editor Tools.md` | Reference | Describes tools and setup. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Media%20Editor%20Tools.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Setup.md` | Reference | Provides setup instructions. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Setup.md) |
| `../../../claude project/knowledge/Media Editor - System - Interactive Intelligence.md` | Reference | Provides interactive intake guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20System%20-%20Interactive%20Intelligence.md) |
| `../../../claude project/knowledge/Media Editor - Thinking - MEDIA Framework.md` | Reference | Provides the MEDIA optimization framework. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Thinking%20-%20MEDIA%20Framework.md) |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `../../../claude project/README.md` | Reference | Documents the Project package. [Open](../../../claude%20project/README.md) |
| `../../../claude project/kernel-review.json` | Reference | Records the kernel review metadata. [Open](../../../claude%20project/kernel-review.json) |

### Related

- [Desktop extension route](#desktop-extension-route) - Neighboring project behavior entry.

## Desktop extension route

**Desktop extension route (manifest.json)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Claude Desktop connects to the Media Editor MCP server through the extension bundle and supplies its configured allowed and output directories.

The extension manifest starts the Node MCP server, declares its tools, and asks for allowed directories. With the extension connected, the Project routes work through those tools. The Project hand-off still depends on host availability. The tools take absolute paths and cannot list a folder, so the Project builds each input path from the allowed folders `media_health` reports and the file name the user gave. When a request names no file, the Project asks for its name instead of guessing one.

### How It Works

The extension manifest starts the Node MCP server, declares its tools, and asks for allowed directories. With the extension connected, the Project routes work through those tools. The Project hand-off still depends on host availability. The tools take absolute paths and cannot list a folder, so the Project builds each input path from the allowed folders `media_health` reports and the file name the user gave. When a request names no file, the Project asks for its name instead of guessing one.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/manifest.json](../../../runtime/manifest.json) | Script | Declares the MCP server entry and extension settings. |
| [../../../runtime/src/index.ts](../../../runtime/src/index.ts) | Handler | Starts the stdio MCP server. |
| [../../../runtime/src/server/create-server.ts](../../../runtime/src/server/create-server.ts) | Shared | Creates the server and registers tools. |
| [../../INSTALL-GUIDE.md](../../../INSTALL-GUIDE.md) | Reference | Documents the Desktop extension installation route. |
| `../../../claude project/Custom Instructions.md` | Shared | Defines the tool check and how the Project builds input paths. [Open](../../../claude%20project/Custom%20Instructions.md) |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/project-route-order/connected-tools-in-desktop.md](../../manual-testing-playbook/project-route-order/connected-tools-in-desktop.md) | Manual playbook | Checks connected tools in Claude Desktop. |
| [../../../runtime/tests/server/stdio.vitest.ts](../../../runtime/tests/server/stdio.vitest.ts) | MCP integration test | Checks server protocol behavior. |

### Related

- [Project kernel and knowledge files](#project-kernel-and-knowledge-files) - Neighboring project behavior entry.
- [Project no-execution truth](#project-no-execution-truth) - Neighboring project behavior entry.

## Project no-execution truth

**Project no-execution truth (Custom Instructions.md)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Without connected Media Editor tools, the Project gives an exact command and check and does not claim to edit or save a file.

The Project can provide a local command, destination, and verification steps. If connected tools are present, the route may call those tools and report their returned paths. The hosted Project alone does not execute local files. In Repair Mode without the tools, the Project answers at once with the `ffprobe` diagnosis, the remux repair command under a proposed readable name, a re-encode fallback and the delivery fields. A question about the symptom follows the commands and never replaces them. The first command reply of a conversation also offers once, on the line before the attestation, to walk the user through installing the Media Editor extension. A reply that notices a mistake in a command it already gave repeats the whole corrected command, never a prose patch.

### How It Works

The Project can provide a local command, destination, and verification steps. If connected tools are present, the route may call those tools and report their returned paths. The hosted Project alone does not execute local files. In Repair Mode without the tools, the Project answers at once with the `ffprobe` diagnosis, the remux repair command under a proposed readable name, a re-encode fallback and the delivery fields. A question about the symptom follows the commands and never replaces them. The first command reply of a conversation also offers once, on the line before the attestation, to walk the user through installing the Media Editor extension. A reply that notices a mistake in a command it already gave repeats the whole corrected command, never a prose patch.

### Implementation

| File | Layer | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Shared | Defines the execution truth and command hand-off. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Media Editor Tools.md` | Reference | Describes tool availability and setup. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Media%20Editor%20Tools.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Setup.md` | Reference | Explains setup guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Setup.md) |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/project-no-execution-truth/cannot-execute-files.md](../../manual-testing-playbook/project-no-execution-truth/cannot-execute-files.md) | Manual playbook | Checks that the Project does not claim a local file write. |
| [../manual-testing-playbook/project-route-order/setup-offer-without-tools.md](../../manual-testing-playbook/project-route-order/setup-offer-without-tools.md) | Manual playbook | Checks the setup offer without tools. |
| [../manual-testing-playbook/project-repair-mode/repair-guidance.md](../../manual-testing-playbook/project-repair-mode/repair-guidance.md) | Manual playbook | Checks advisory repair guidance. |

### Related

- [Desktop extension route](#desktop-extension-route) - Neighboring project behavior entry.
- [Project naming and placement gate](#project-naming-and-placement-gate) - Neighboring project behavior entry.

## Project naming and placement gate

**Project naming and placement gate (Custom Instructions.md)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Before a connected Project tool writes, it asks one question that confirms readable names and one output location for the requested files.

The Project presents names and destination before the first write. For a multi-call batch, it reuses the returned numbered target folder so the outputs stay together. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### How It Works

The Project presents names and destination before the first write. For a multi-call batch, it reuses the returned numbered target folder so the outputs stay together. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### Implementation

| File | Layer | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Shared | Defines the naming and placement gate. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Image Operations.md` | Reference | Documents image output guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Image%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Video And Audio Operations.md` | Reference | Documents video and audio output guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Video%20And%20Audio%20Operations.md) |
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Implements the tool destination behavior. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/project-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/project-export-delivery/batch-naming-gate.md) | Manual playbook | Checks the name and destination question in Claude Desktop. |

### Related

- [Project no-execution truth](#project-no-execution-truth) - Neighboring project behavior entry.

## Output naming

**Output naming (output-folder.ts)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Media Editor derives stable output names from the input and operation or from a readable name supplied by the caller.

outputName names numbered folders. fileName names a result file and is limited to one path segment. The shared writer slugifies names, preserves the output extension, and avoids overwriting an existing result.

### How It Works

outputName names numbered folders. fileName names a result file and is limited to one path segment. The shared writer slugifies names, preserves the output extension, and avoids overwriting an existing result.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Builds output slugs, readable file names, operation suffixes, and exclusive writes. |
| [../../../runtime/src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Shared | Defines outputName and fileName schema limits. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/output-folder.vitest.ts](../../../runtime/tests/core/output-folder.vitest.ts) | Vitest | Covers slug rules, readable file names, UTF-8 byte limits, and non-overwriting writes. |
| [../../../runtime/tests/tools/image/output-name.vitest.ts](../../../runtime/tests/tools/image/output-name.vitest.ts) | Vitest | Checks output names across writing image tools. |
| [../../../runtime/tests/tools/media/placement.vitest.ts](../../../runtime/tests/tools/media/placement.vitest.ts) | Vitest | Covers registered tools and output naming fields. |

### Related

- [Output placement](#output-placement) - Neighboring shared tool behavior entry.

## Output placement

**Output placement (output-folder.ts)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Writing tools place one result in the export root and can group multi-file results in numbered folders.

A call can force a new numbered folder with subfolder. Later calls can target an existing numbered folder through targetFolder. The target must be a direct child of the export root and must already exist.

### How It Works

A call can force a new numbered folder with subfolder. Later calls can target an existing numbered folder through targetFolder. The target must be a direct child of the export root and must already exist.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Allocates numbered folders, validates target folders, and picks collision-free file names. |
| [../../../runtime/src/server/dispatch.ts](../../../runtime/src/server/dispatch.ts) | Shared | Adds shared placement fields to applicable tool schemas. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Shared | Connects tool handlers to output allocation and read-back. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/tools/media/placement.vitest.ts](../../../runtime/tests/tools/media/placement.vitest.ts) | Vitest | Covers root placement, numbered folders, targetFolder reuse, conflicts, and containment. |
| [../../../runtime/tests/core/output-folder.vitest.ts](../../../runtime/tests/core/output-folder.vitest.ts) | Vitest | Covers folder allocation and target-folder validation. |

### Related

- [Output naming](#output-naming) - Neighboring shared tool behavior entry.
- [Path guard and allowed folders](#path-guard-and-allowed-folders) - Neighboring shared tool behavior entry.

## Path guard and allowed folders

**Path guard and allowed folders (path-guard.ts)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Media Editor resolves input files only inside configured allowed roots and checks paths again before a process uses them.

Input paths must be absolute and identify readable regular files. The path guard resolves roots and candidates, rejects paths outside configured roots, and detects changed inputs before processing.

### How It Works

Input paths must be absolute and identify readable regular files. The path guard resolves roots and candidates, rejects paths outside configured roots, and detects changed inputs before processing.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/path-guard.ts](../../../runtime/src/core/path-guard.ts) | Shared | Resolves allowed inputs and verifies them before processing. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Shared | Provides guarded input resolution to handlers. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Shared | Loads allowed folders and runtime settings. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/path-guard.vitest.ts](../../../runtime/tests/core/path-guard.vitest.ts) | Vitest | Covers roots, path forms, symlinks, changed inputs, and output-on-input refusals. |
| [../../../runtime/tests/server/tool-context.vitest.ts](../../../runtime/tests/server/tool-context.vitest.ts) | Vitest | Checks guarded context behavior and warnings. |
| [../manual-testing-playbook/skill-tool-verification/error-code-handoff.md](../../manual-testing-playbook/skill-tool-verification/error-code-handoff.md) | Manual playbook | Covers a PATH_NOT_ALLOWED refusal. |

### Related

- [Output placement](#output-placement) - Neighboring shared tool behavior entry.
- [Error codes and result shape](#error-codes-and-result-shape) - Neighboring shared tool behavior entry.

## Error codes and result shape

**Error codes and result shape (MediaError)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Tool failures use a fixed error-code set, while successful calls return a common structured result with tool-specific fields.

Successful results include tool, outputs, warnings, and elapsedMs. Each output entry reports its path, byte size, media type, and available read-back fields. Failures carry a code, message, and details object.

### How It Works

Successful results include tool, outputs, warnings, and elapsedMs. Each output entry reports its path, byte size, media type, and available read-back fields. Failures carry a code, message, and details object.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/errors.ts](../../../runtime/src/core/errors.ts) | Shared | Defines MediaError and the error-code set. |
| [../../../runtime/src/core/result.ts](../../../runtime/src/core/result.ts) | Shared | Builds successful and failed MCP results and output entries. |
| [../../../runtime/src/server/dispatch.ts](../../../runtime/src/server/dispatch.ts) | Shared | Converts handler results and thrown errors into the tool response. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/errors.vitest.ts](../../../runtime/tests/core/errors.vitest.ts) | Vitest | Covers error conversion and code preservation. |
| [../../../runtime/tests/core/result.vitest.ts](../../../runtime/tests/core/result.vitest.ts) | Vitest | Covers success, error, and read-back result shapes. |
| [../../../runtime/tests/server/registry.vitest.ts](../../../runtime/tests/server/registry.vitest.ts) | Vitest | Checks handler failures at the registry boundary. |

### Related

- [Path guard and allowed folders](#path-guard-and-allowed-folders) - Neighboring shared tool behavior entry.
- [Persistent probe cache](#persistent-probe-cache) - Neighboring shared tool behavior entry.

## Persistent probe cache

**Persistent probe cache (PersistentProbeCache)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Probe results are cached under the configured data folder and reused only when the binary identity still matches.

The cache stores entries in probes.json and writes updates atomically. Its identity includes the resolved probe binary path, binary version, and the binary file's size and modification time. Media probes of input files are not cached. Concurrent requests for the same probe share in-flight work.

### How It Works

The cache stores entries in probes.json and writes updates atomically. Its identity includes the resolved probe binary path, binary version, and the binary file's size and modification time. Media probes of input files are not cached. Concurrent requests for the same probe share in-flight work.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/probe-cache.ts](../../../runtime/src/core/probe-cache.ts) | Shared | Implements persistent cache identity, storage, and in-flight sharing. |
| [../../../runtime/src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Shared | Uses probe cache for media property reads. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Shared | Owns the cache instance for tool calls. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/probe-cache.vitest.ts](../../../runtime/tests/core/probe-cache.vitest.ts) | Vitest | Covers cache keys, invalidation, persistence, and shared in-flight reads. |
| [../../../runtime/tests/core/media-properties.vitest.ts](../../../runtime/tests/core/media-properties.vitest.ts) | Vitest | Covers media probing through the cache. |

### Related

- [Error codes and result shape](#error-codes-and-result-shape) - Neighboring shared tool behavior entry.
- [Preview image](#preview-image) - Neighboring shared tool behavior entry.

## Preview image

**Preview image (previewField)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Probe tools can return a small JPEG preview for image and video input.

Image previews are scaled inside a 512-pixel longest edge. Video previews extract one frame at one quarter of the reported duration, then apply the same image scaling. Audio has no picture. A failed optional preview becomes a warning.

### How It Works

Image previews are scaled inside a 512-pixel longest edge. Video previews extract one frame at one quarter of the reported duration, then apply the same image scaling. Audio has no picture. A failed optional preview becomes a warning.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/tools/media/preview.ts](../../../runtime/src/tools/media/preview.ts) | Shared | Defines preview input, image conversion, video frame extraction, and result attachment. |
| [../../../runtime/src/tools/image/probe.ts](../../../runtime/src/tools/image/probe.ts) | Handler | Adds an optional preview to image_probe. |
| [../../../runtime/src/tools/media/probe.ts](../../../runtime/src/tools/media/probe.ts) | Handler | Adds an optional preview to media_probe. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/tools/media/preview.vitest.ts](../../../runtime/tests/tools/media/preview.vitest.ts) | Vitest | Covers image and video preview output, plus audio warning behavior. |
| [../../../runtime/tests/tools/image/probe.vitest.ts](../../../runtime/tests/tools/image/probe.vitest.ts) | Vitest | Covers image metadata probing. |

### Related

- [Persistent probe cache](#persistent-probe-cache) - Neighboring shared tool behavior entry.
- [FFmpeg resolution and pinned builds](#ffmpeg-resolution-and-pinned-builds) - Neighboring shared tool behavior entry.

## FFmpeg resolution and pinned builds

**FFmpeg resolution and pinned builds (ffmpeg-resolver.ts)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Media Editor locates ffmpeg and ffprobe through configured, bundled, installed, and system candidates, with pinned build metadata for supported platforms.

The resolver verifies candidates before accepting them and caches successful resolutions. The pinned-build table defines platform keys, artifact URLs, archive formats, digests, versions, and executable names. The setup tool installs only after consent.

### How It Works

The resolver verifies candidates before accepting them and caches successful resolutions. The pinned-build table defines platform keys, artifact URLs, archive formats, digests, versions, and executable names. The setup tool installs only after consent.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Shared | Resolves and validates ffmpeg and ffprobe binaries. |
| [../../../runtime/src/core/pinned-builds.ts](../../../runtime/src/core/pinned-builds.ts) | Shared | Defines platform-specific pinned artifacts and expected digests. |
| [../../../runtime/src/core/artifact-download.ts](../../../runtime/src/core/artifact-download.ts) | Shared | Downloads and verifies pinned artifacts. |
| [../../../runtime/src/tools/media/setup-ffmpeg.ts](../../../runtime/src/tools/media/setup-ffmpeg.ts) | Handler | Offers and installs missing pinned binaries after consent. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/ffmpeg-resolver.vitest.ts](../../../runtime/tests/core/ffmpeg-resolver.vitest.ts) | Vitest | Covers binary lookup order, rejection, and cached resolution. |
| [../../../runtime/tests/core/pinned-builds.vitest.ts](../../../runtime/tests/core/pinned-builds.vitest.ts) | Vitest | Checks supported platforms and pinned artifact metadata. |
| [../../../runtime/tests/core/artifact-download.vitest.ts](../../../runtime/tests/core/artifact-download.vitest.ts) | Vitest | Checks archive digest validation and cleanup. |
| [../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts](../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts) | Vitest | Covers consent and installation using test doubles. |

### Related

- [Preview image](#preview-image) - Neighboring shared tool behavior entry.

## Router contract fixtures and differential

**Router contract fixtures and differential (route_contract.py)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The router benchmark checks how plain requests route against fixtures and compares the contract with the current skill router.

The fixture runner executes the routing cases. The differential script reports mismatches between contract outcomes and router behavior. Manual scenarios also exercise first-command precedence and selected aliases.

### How It Works

The fixture runner executes the routing cases. The differential script reports mismatches between contract outcomes and router behavior. Manual scenarios also exercise first-command precedence and selected aliases.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../benchmark/router/README.md](../../../benchmark/router/README.md) | Reference | Documents the router benchmark. |
| [../../../benchmark/router/route_contract.py](../../../benchmark/router/route_contract.py) | Script | Implements expected route outcomes. |
| [../../../benchmark/router/differential.py](../../../benchmark/router/differential.py) | Script | Compares route behavior. |
| [../../../benchmark/router/fixtures.json](../../../benchmark/router/fixtures.json) | Fixture | Stores route cases. |
| [../../../benchmark/router/run_fixtures.sh](../../../benchmark/router/run_fixtures.sh) | Benchmark | Runs the fixture checks. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md](../../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md) | Manual playbook | Exercises explicit command precedence. |
| [../manual-testing-playbook/skill-request-routing/video-request-routing.md](../../manual-testing-playbook/skill-request-routing/video-request-routing.md) | Manual playbook | Exercises a route alias. |

### Related

- [Rule parity script](#rule-parity-script) - Neighboring quality gates entry.

## Rule parity script

**Rule parity script (rule_parity.py)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The rule parity script compares selected skill rules with their Claude Project counterparts and reports parity findings.

The script reads a declared set of source and Project text, normalizes the selected rules, and checks the parity contract. The parity benchmark wrappers call shared validators in the Claude Project Sync Loop.

### How It Works

The script reads a declared set of source and Project text, normalizes the selected rules, and checks the parity contract. The parity benchmark wrappers call shared validators in the Claude Project Sync Loop.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../benchmark/gates/README.md](../../../benchmark/gates/README.md) | Reference | Describes rule parity checks. |
| [../../../benchmark/gates/rule_parity.py](../../../benchmark/gates/rule_parity.py) | Script | Compares the declared rule pairs. |
| [../../benchmark/parity/README.md](../../../benchmark/parity/README.md) | Reference | Documents per-system parity wrappers. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/packaging/notices.vitest.ts](../../../runtime/tests/packaging/notices.vitest.ts) | Vitest | Checks packaging notices, not rule content parity. |
| [../../../benchmark/gates/rule_parity.py](../../../benchmark/gates/rule_parity.py) | Benchmark | Runs the selected rule comparison. |

### Related

- [Router contract fixtures and differential](#router-contract-fixtures-and-differential) - Neighboring quality gates entry.
- [Twin divergence grader and report check](#twin-divergence-grader-and-report-check) - Neighboring quality gates entry.

## Twin divergence grader and report check

**Twin divergence grader and report check (twin_divergence.py)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The grader compares skill and Project scenario outcomes for declared twin pairs and checks the report for reply lint findings.

The twin grader reads scenario results and identifies agreement or divergence for paired cases. check_report.sh runs the reply lint and twin comparison against a report directory. Findings remain report results and do not edit the source package.

### How It Works

The twin grader reads scenario results and identifies agreement or divergence for paired cases. check_report.sh runs the reply lint and twin comparison against a report directory. Findings remain report results and do not edit the source package.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../benchmark/grader/README.md](../../../benchmark/grader/README.md) | Reference | Documents the graders. |
| [../../../benchmark/grader/twin_divergence.py](../../../benchmark/grader/twin_divergence.py) | Script | Compares declared scenario twins. |
| [../../../benchmark/grader/check_report.sh](../../../benchmark/grader/check_report.sh) | Script | Runs report checks. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../benchmark/reports/2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md](../../../benchmark/reports/2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md) | Benchmark | Records one completed manual playbook benchmark and check output. |

### Related

- [Rule parity script](#rule-parity-script) - Neighboring quality gates entry.
- [Parity wrappers](#parity-wrappers) - Neighboring quality gates entry.

## Parity wrappers

**Parity wrappers (run_parity.sh)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The parity directory exposes Media Editor wrapper commands for shared parity, query, residency, and receipt checks.

Each wrapper changes to the parity directory and invokes the corresponding shared script with the Media Editor system identifier. The wrappers declare exit behavior in their headers.

### How It Works

Each wrapper changes to the parity directory and invokes the corresponding shared script with the Media Editor system identifier. The wrappers declare exit behavior in their headers.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../benchmark/parity/README.md](../../../benchmark/parity/README.md) | Reference | Describes available wrappers and shared ownership. |
| [../../../benchmark/parity/run_parity.sh](../../../benchmark/parity/run_parity.sh) | Script | Runs the shared parity validator. |
| [../../../benchmark/parity/run_query.sh](../../../benchmark/parity/run_query.sh) | Script | Runs shared query checks. |
| [../../../benchmark/parity/run_receipt_write.sh](../../../benchmark/parity/run_receipt_write.sh) | Script | Writes a shared upload receipt. |
| [../../../benchmark/parity/run_receipts.sh](../../../benchmark/parity/run_receipts.sh) | Script | Validates shared receipt records. |
| [../../../benchmark/parity/run_residency.sh](../../../benchmark/parity/run_residency.sh) | Script | Runs the shared residency check. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../benchmark/parity/run_parity.sh](../../../benchmark/parity/run_parity.sh) | Benchmark | Validates parity behavior. |
| [../../../benchmark/parity/run_residency.sh](../../../benchmark/parity/run_residency.sh) | Benchmark | Validates residency behavior. |

### Related

- [Twin divergence grader and report check](#twin-divergence-grader-and-report-check) - Neighboring quality gates entry.
- [Runtime test suites and pinned run](#runtime-test-suites-and-pinned-run) - Neighboring quality gates entry.

## Runtime test suites and pinned run

**Runtime test suites and pinned run (test:pinned)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The Vitest suites cover runtime modules, server dispatch, every tool family, CLI behavior, and package builds, with a separate runner for pinned ffmpeg binaries.

The tool suites use generated media and a local in-memory MCP client. test:pinned places verified platform binaries and runs Vitest with the pinned directory. Package scripts also cover bundle and plugin contents.

### How It Works

The tool suites use generated media and a local in-memory MCP client. test:pinned places verified platform binaries and runs Vitest with the pinned directory. Package scripts also cover bundle and plugin contents.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../runtime/tests/README.md](../../../runtime/tests/README.md) | Reference | Documents suite layout and test commands. |
| [../../runtime/tests/tools/README.md](../../../runtime/tests/tools/README.md) | Reference | Maps tool suite groups. |
| [../../../runtime/scripts/test-pinned.ts](../../../runtime/scripts/test-pinned.ts) | Script | Places pinned binaries and runs Vitest. |
| [../../../runtime/package.json](../../../runtime/package.json) | Script | Declares test and test:pinned commands. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../runtime/tests/core/README.md](../../../runtime/tests/core/README.md) | Reference | Maps shared module tests. |
| [../../runtime/tests/server/README.md](../../../runtime/tests/server/README.md) | Reference | Maps server tests. |
| [../../runtime/tests/cli/README.md](../../../runtime/tests/cli/README.md) | Reference | Maps command-line tests. |
| [../../runtime/tests/packaging/README.md](../../../runtime/tests/packaging/README.md) | Reference | Maps packaging tests. |
| [../../runtime/tests/tools/image/README.md](../../../runtime/tests/tools/image/README.md) | Reference | Maps image tests. |
| [../../runtime/tests/tools/audio/README.md](../../../runtime/tests/tools/audio/README.md) | Reference | Maps audio tests. |
| [../../runtime/tests/tools/video/README.md](../../../runtime/tests/tools/video/README.md) | Reference | Maps video tests. |
| [../../runtime/tests/tools/composition/README.md](../../../runtime/tests/tools/composition/README.md) | Reference | Maps composition tests. |
| [../../runtime/tests/tools/media/README.md](../../../runtime/tests/tools/media/README.md) | Reference | Maps media tests. |
| [../../runtime/tests/fixtures/README.md](../../../runtime/tests/fixtures/README.md) | Reference | Documents fixture clips. |
| [../../runtime/tests/helpers/README.md](../../../runtime/tests/helpers/README.md) | Reference | Documents test helpers. |

### Related

- [Parity wrappers](#parity-wrappers) - Neighboring quality gates entry.
