---
title: "Media Editor: Project shared behavior and quality"
description: "Feature catalog for project behavior, shared tool behavior and quality gates."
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

# Media Editor: Project shared behavior and quality

[All features](feature-catalog.md) · [Project kernel and knowledge files](#project-kernel-and-knowledge-files) · [Desktop extension route](#desktop-extension-route) · [Project no-execution truth](#project-no-execution-truth) · [Project naming and placement gate](#project-naming-and-placement-gate) · [Output naming](#output-naming) · [Output placement](#output-placement) · [Path guard and allowed folders](#path-guard-and-allowed-folders) · [Error codes and result shape](#error-codes-and-result-shape) · [Persistent probe cache](#persistent-probe-cache) · [Preview image](#preview-image) · [FFmpeg resolution and pinned builds](#ffmpeg-resolution-and-pinned-builds) · [Router contract fixtures and differential](#router-contract-fixtures-and-differential) · [Rule parity script](#rule-parity-script) · [Twin divergence grader and report check](#twin-divergence-grader-and-report-check) · [Parity wrappers](#parity-wrappers) · [Runtime test suites and pinned run](#runtime-test-suites-and-pinned-run)

---

## Project kernel and knowledge files

The Claude Project package pairs its Custom Instructions kernel with attached knowledge files. Read this entry to know what each part is for.

### How it works

- The kernel defines project identity, routing, clarification, boundaries and the no-execution truth.
- Knowledge files provide operation recipes and decision rules.
- They give image, video, audio, HLS, setup and interactive guidance.
- These files describe behavior for the hosted Project surface.

### Limits

- When a request is oversized, the boundaries lead with the limit: the input is named as very large with its cost in time and disk.
- A lighter path comes before the full-file route, such as splitting the source or a shorter quality ladder.

### Source

| File | Type | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Code | Defines project identity and instruction kernel. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Image Operations.md` | Code | Provides image operation guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Image%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Video And Audio Operations.md` | Code | Provides video and audio guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Video%20And%20Audio%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Reference - HLS Video Conversion.md` | Code | Provides the HLS recipe. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20HLS%20Video%20Conversion.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Media Editor Tools.md` | Code | Describes tools and setup. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Media%20Editor%20Tools.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Setup.md` | Code | Provides setup instructions. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Setup.md) |
| `../../../claude project/knowledge/Media Editor - System - Interactive Intelligence.md` | Code | Provides interactive intake guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20System%20-%20Interactive%20Intelligence.md) |
| `../../../claude project/knowledge/Media Editor - Thinking - MEDIA Framework.md` | Code | Provides the MEDIA optimization framework. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Thinking%20-%20MEDIA%20Framework.md) |
| `../../../claude project/README.md` | Code | Documents the Project package. [Open](../../../claude%20project/README.md) |
| `../../../claude project/kernel-review.json` | Code | Records the kernel review metadata. [Open](../../../claude%20project/kernel-review.json) |

No test.

### Related

- [Desktop extension route](#desktop-extension-route)

---

## Desktop extension route

Claude Desktop reaches the Media Editor MCP server through the extension bundle. Read this entry to know how the Project gets its tools and folders.

### How it works

- The extension manifest starts the Node MCP server, declares its tools and asks for allowed directories.
- Claude Desktop supplies its configured allowed and output directories through the bundle.
- With the extension connected, the Project routes work through those tools.
- The tools take absolute paths and cannot list a folder, so the Project builds each input path from the allowed folders `media_health` reports and the file name the user gave.
- When a request names no file, the Project asks for its name instead of guessing one.

### Limits

- The Project hand-off still depends on host availability.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/manifest.json](../../../runtime/manifest.json) | Config | Declares the MCP server entry and extension settings. |
| [../../../runtime/src/index.ts](../../../runtime/src/index.ts) | Code | Starts the stdio MCP server. |
| [../../../runtime/src/server/create-server.ts](../../../runtime/src/server/create-server.ts) | Code | Creates the server and registers tools. |
| [../../INSTALL-GUIDE.md](../../../INSTALL-GUIDE.md) | Document | Documents the Desktop extension installation route. |
| `../../../claude project/Custom Instructions.md` | Code | Defines the tool check and how the Project builds input paths. [Open](../../../claude%20project/Custom%20Instructions.md) |
| [../manual-testing-playbook/project-route-order/connected-tools-in-desktop.md](../../manual-testing-playbook/project-route-order/connected-tools-in-desktop.md) | Playbook | Checks connected tools in Claude Desktop. |
| [../../../runtime/tests/server/stdio.vitest.ts](../../../runtime/tests/server/stdio.vitest.ts) | Test | Checks server protocol behavior. |

### Related

- [Project kernel and knowledge files](#project-kernel-and-knowledge-files)
- [Project no-execution truth](#project-no-execution-truth)

---

## Project no-execution truth

Without connected Media Editor tools the Project cannot edit or save a file itself. Read this entry to know what it answers instead.

### How it works

- The Project can provide a local command, a destination and verification steps.
- It gives an exact command and check and does not claim to edit or save a file.
- If connected tools are present, the route may call those tools and report their returned paths.
- In Repair Mode without the tools, the Project answers at once with the `ffprobe` diagnosis, the remux repair command under a proposed readable name, a re-encode fallback and the delivery fields.
- A question about the symptom follows the commands and never replaces them.
- The first command reply of a conversation offers once, on the line before the attestation, to walk the user through installing the Media Editor extension.
- A reply that notices a mistake in a command it already gave repeats the whole corrected command, never a prose patch.

### Limits

- The hosted Project alone does not execute local files.

### Source

| File | Type | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Code | Defines the execution truth and command hand-off. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Media Editor Tools.md` | Code | Describes tool availability and setup. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Media%20Editor%20Tools.md) |
| `../../../claude project/knowledge/Media Editor - Reference - Setup.md` | Code | Explains setup guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Reference%20-%20Setup.md) |
| [../manual-testing-playbook/project-no-execution-truth/cannot-execute-files.md](../../manual-testing-playbook/project-no-execution-truth/cannot-execute-files.md) | Playbook | Checks that the Project does not claim a local file write. |
| [../manual-testing-playbook/project-route-order/setup-offer-without-tools.md](../../manual-testing-playbook/project-route-order/setup-offer-without-tools.md) | Playbook | Checks the setup offer without tools. |
| [../manual-testing-playbook/project-repair-mode/repair-guidance.md](../../manual-testing-playbook/project-repair-mode/repair-guidance.md) | Playbook | Checks advisory repair guidance. |

### Related

- [Desktop extension route](#desktop-extension-route)
- [Project naming and placement gate](#project-naming-and-placement-gate)

---

## Project naming and placement gate

Before a connected Project tool writes, the Project asks one question about names and destination. Read this entry to know what that question decides.

### How it works

- The Project presents names and destination before the first write.
- The question confirms readable names and one output location for the requested files.
- For a multi-call batch, it reuses the returned numbered target folder so the outputs stay together.
- A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point.
- When the request does not yet say what the media shows, the question proposes a working name from the stated purpose and the answer refines it.
- When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### Source

| File | Type | Role |
|---|---|---|
| `../../../claude project/Custom Instructions.md` | Code | Defines the naming and placement gate. [Open](../../../claude%20project/Custom%20Instructions.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Image Operations.md` | Code | Documents image output guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Image%20Operations.md) |
| `../../../claude project/knowledge/Media Editor - Integrations - Video And Audio Operations.md` | Code | Documents video and audio output guidance. [Open](../../../claude%20project/knowledge/Media%20Editor%20-%20Integrations%20-%20Video%20And%20Audio%20Operations.md) |
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Implements the tool destination behavior. |
| [../manual-testing-playbook/project-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/project-export-delivery/batch-naming-gate.md) | Playbook | Checks the name and destination question in Claude Desktop. |

### Related

- [Project no-execution truth](#project-no-execution-truth)

---

## Output naming

Read this entry to predict the name of a file a writing tool produces.

### How it works

- Media Editor derives stable output names from the input and operation or from a readable name supplied by the caller.
- `outputName` names numbered folders.
- `fileName` names a result file.
- The shared writer slugifies names, preserves the output extension and avoids overwriting an existing result.

### Limits

- `fileName` is limited to one path segment.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Builds output slugs, readable file names, operation suffixes, and exclusive writes. |
| [../../../runtime/src/server/field-schemas.ts](../../../runtime/src/server/field-schemas.ts) | Code | Defines outputName and fileName schema limits. |
| [../../../runtime/tests/core/output-folder.vitest.ts](../../../runtime/tests/core/output-folder.vitest.ts) | Test | Covers slug rules, readable file names, UTF-8 byte limits, and non-overwriting writes. |
| [../../../runtime/tests/tools/image/output-name.vitest.ts](../../../runtime/tests/tools/image/output-name.vitest.ts) | Test | Checks output names across writing image tools. |
| [../../../runtime/tests/tools/media/placement.vitest.ts](../../../runtime/tests/tools/media/placement.vitest.ts) | Test | Covers registered tools and output naming fields. |

### Related

- [Output placement](#output-placement)

---

## Output placement

Read this entry to know where a writing tool puts its result files.

### How it works

- Writing tools place one result in the export root.
- They can group multi-file results in numbered folders.
- A call can force a new numbered folder with `subfolder`.
- Later calls can target an existing numbered folder through `targetFolder`.

### Limits

- The target must be a direct child of the export root and must already exist.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Allocates numbered folders, validates target folders, and picks collision-free file names. |
| [../../../runtime/src/server/dispatch.ts](../../../runtime/src/server/dispatch.ts) | Code | Adds shared placement fields to applicable tool schemas. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Code | Connects tool handlers to output allocation and read-back. |
| [../../../runtime/tests/tools/media/placement.vitest.ts](../../../runtime/tests/tools/media/placement.vitest.ts) | Test | Covers root placement, numbered folders, targetFolder reuse, conflicts, and containment. |
| [../../../runtime/tests/core/output-folder.vitest.ts](../../../runtime/tests/core/output-folder.vitest.ts) | Test | Covers folder allocation and target-folder validation. |

### Related

- [Output naming](#output-naming)
- [Path guard and allowed folders](#path-guard-and-allowed-folders)

---

## Path guard and allowed folders

Read this entry to know which input files a tool accepts.

### How it works

- Media Editor resolves input files only inside configured allowed roots.
- It checks paths again before a process uses them.
- The path guard resolves roots and candidates.
- It rejects paths outside configured roots.
- It detects changed inputs before processing.

### Limits

- Input paths must be absolute and identify readable regular files.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/path-guard.ts](../../../runtime/src/core/path-guard.ts) | Code | Resolves allowed inputs and verifies them before processing. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Code | Provides guarded input resolution to handlers. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Code | Loads allowed folders and runtime settings. |
| [../../../runtime/tests/core/path-guard.vitest.ts](../../../runtime/tests/core/path-guard.vitest.ts) | Test | Covers roots, path forms, symlinks, changed inputs, and output-on-input refusals. |
| [../../../runtime/tests/server/tool-context.vitest.ts](../../../runtime/tests/server/tool-context.vitest.ts) | Test | Checks guarded context behavior and warnings. |
| [../manual-testing-playbook/skill-tool-verification/error-code-handoff.md](../../manual-testing-playbook/skill-tool-verification/error-code-handoff.md) | Playbook | Covers a PATH_NOT_ALLOWED refusal. |

### Related

- [Output placement](#output-placement)
- [Error codes and result shape](#error-codes-and-result-shape)

---

## Error codes and result shape

Read this entry to read a tool result or a tool failure.

### How it works

- Successful calls return a common structured result with tool-specific fields.
- Successful results include tool, outputs, warnings and `elapsedMs`.
- Each output entry reports its path, byte size, media type and available read-back fields.
- Tool failures use a fixed error-code set.
- Failures carry a code, message and details object.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/errors.ts](../../../runtime/src/core/errors.ts) | Code | Defines MediaError and the error-code set. |
| [../../../runtime/src/core/result.ts](../../../runtime/src/core/result.ts) | Code | Builds successful and failed MCP results and output entries. |
| [../../../runtime/src/server/dispatch.ts](../../../runtime/src/server/dispatch.ts) | Code | Converts handler results and thrown errors into the tool response. |
| [../../../runtime/tests/core/errors.vitest.ts](../../../runtime/tests/core/errors.vitest.ts) | Test | Covers error conversion and code preservation. |
| [../../../runtime/tests/core/result.vitest.ts](../../../runtime/tests/core/result.vitest.ts) | Test | Covers success, error, and read-back result shapes. |
| [../../../runtime/tests/server/registry.vitest.ts](../../../runtime/tests/server/registry.vitest.ts) | Test | Checks handler failures at the registry boundary. |

### Related

- [Path guard and allowed folders](#path-guard-and-allowed-folders)
- [Persistent probe cache](#persistent-probe-cache)

---

## Persistent probe cache

**Persistent probe cache (PersistentProbeCache)**

Read this entry to know when a probe result is reused.

### How it works

- Probe results are cached under the configured data folder.
- They are reused only when the binary identity still matches.
- The cache stores entries in `probes.json` and writes updates atomically.
- Its identity includes the resolved probe binary path, binary version and the binary file's size and modification time.
- Concurrent requests for the same probe share in-flight work.

### Limits

- Media probes of input files are not cached.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/probe-cache.ts](../../../runtime/src/core/probe-cache.ts) | Code | Implements persistent cache identity, storage, and in-flight sharing. |
| [../../../runtime/src/core/media-properties.ts](../../../runtime/src/core/media-properties.ts) | Code | Uses probe cache for media property reads. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Code | Owns the cache instance for tool calls. |
| [../../../runtime/tests/core/probe-cache.vitest.ts](../../../runtime/tests/core/probe-cache.vitest.ts) | Test | Covers cache keys, invalidation, persistence, and shared in-flight reads. |
| [../../../runtime/tests/core/media-properties.vitest.ts](../../../runtime/tests/core/media-properties.vitest.ts) | Test | Covers media probing through the cache. |

### Related

- [Error codes and result shape](#error-codes-and-result-shape)
- [Preview image](#preview-image)

---

## Preview image

**Preview image (previewField)**

Read this entry to know what a probe preview shows.

### How it works

- Probe tools can return a small JPEG preview for image and video input.
- Image previews are scaled inside a 512-pixel longest edge.
- Video previews extract one frame at one quarter of the reported duration, then apply the same image scaling.

### Limits

- Audio has no picture.
- A failed optional preview becomes a warning.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/tools/media/preview.ts](../../../runtime/src/tools/media/preview.ts) | Code | Defines preview input, image conversion, video frame extraction, and result attachment. |
| [../../../runtime/src/tools/image/probe.ts](../../../runtime/src/tools/image/probe.ts) | Code | Adds an optional preview to image_probe. |
| [../../../runtime/src/tools/media/probe.ts](../../../runtime/src/tools/media/probe.ts) | Code | Adds an optional preview to media_probe. |
| [../../../runtime/tests/tools/media/preview.vitest.ts](../../../runtime/tests/tools/media/preview.vitest.ts) | Test | Covers image and video preview output, plus audio warning behavior. |
| [../../../runtime/tests/tools/image/probe.vitest.ts](../../../runtime/tests/tools/image/probe.vitest.ts) | Test | Covers image metadata probing. |

### Related

- [Persistent probe cache](#persistent-probe-cache)
- [FFmpeg resolution and pinned builds](#ffmpeg-resolution-and-pinned-builds)

---

## FFmpeg resolution and pinned builds

Read this entry to know how Media Editor finds ffmpeg and ffprobe.

### How it works

- Media Editor locates ffmpeg and ffprobe through configured, bundled, installed and system candidates, with pinned build metadata for supported platforms.
- The resolver verifies candidates before accepting them and caches successful resolutions.
- The pinned-build table defines platform keys, artifact URLs, archive formats, digests, versions and executable names.

### Limits

- The setup tool installs only after consent.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/core/ffmpeg-resolver.ts](../../../runtime/src/core/ffmpeg-resolver.ts) | Code | Resolves and validates ffmpeg and ffprobe binaries. |
| [../../../runtime/src/core/pinned-builds.ts](../../../runtime/src/core/pinned-builds.ts) | Code | Defines platform-specific pinned artifacts and expected digests. |
| [../../../runtime/src/core/artifact-download.ts](../../../runtime/src/core/artifact-download.ts) | Code | Downloads and verifies pinned artifacts. |
| [../../../runtime/src/tools/media/setup-ffmpeg.ts](../../../runtime/src/tools/media/setup-ffmpeg.ts) | Code | Offers and installs missing pinned binaries after consent. |
| [../../../runtime/tests/core/ffmpeg-resolver.vitest.ts](../../../runtime/tests/core/ffmpeg-resolver.vitest.ts) | Test | Covers binary lookup order, rejection, and cached resolution. |
| [../../../runtime/tests/core/pinned-builds.vitest.ts](../../../runtime/tests/core/pinned-builds.vitest.ts) | Test | Checks supported platforms and pinned artifact metadata. |
| [../../../runtime/tests/core/artifact-download.vitest.ts](../../../runtime/tests/core/artifact-download.vitest.ts) | Test | Checks archive digest validation and cleanup. |
| [../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts](../../../runtime/tests/tools/media/setup-ffmpeg.vitest.ts) | Test | Covers consent and installation using test doubles. |

### Related

- [Preview image](#preview-image)

---

## Router contract fixtures and differential

Read this entry to know how plain requests are checked against the routing contract.

### How it works

- The router benchmark checks how plain requests route against fixtures.
- It compares the contract with the current skill router.
- The fixture runner executes the routing cases.
- The differential script reports mismatches between contract outcomes and router behavior.
- Manual scenarios also exercise first-command precedence and selected aliases.

### Source

| File | Type | Role |
|---|---|---|
| [../../benchmark/router/README.md](../../../benchmark/router/README.md) | Document | Documents the router benchmark. |
| [../../../benchmark/router/route_contract.py](../../../benchmark/router/route_contract.py) | Code | Implements expected route outcomes. |
| [../../../benchmark/router/differential.py](../../../benchmark/router/differential.py) | Code | Compares route behavior. |
| [../../../benchmark/router/fixtures.json](../../../benchmark/router/fixtures.json) | Fixture | Stores route cases. |
| [../../../benchmark/router/run_fixtures.sh](../../../benchmark/router/run_fixtures.sh) | Benchmark | Runs the fixture checks. |
| [../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md](../../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md) | Playbook | Exercises explicit command precedence. |
| [../manual-testing-playbook/skill-request-routing/video-request-routing.md](../../manual-testing-playbook/skill-request-routing/video-request-routing.md) | Playbook | Exercises a route alias. |

### Related

- [Rule parity script](#rule-parity-script)

---

## Rule parity script

Read this entry to know how skill rules are compared with the Claude Project package.

### How it works

- The rule parity script compares selected skill rules with their Claude Project counterparts and reports parity findings.
- The script reads a declared set of source and Project text.
- It normalizes the selected rules and checks the parity contract.
- The parity benchmark wrappers call shared validators in the Claude Project Sync Loop.

### Source

| File | Type | Role |
|---|---|---|
| [../../benchmark/gates/README.md](../../../benchmark/gates/README.md) | Document | Describes rule parity checks. |
| [../../../benchmark/gates/rule_parity.py](../../../benchmark/gates/rule_parity.py) | Code | Compares the declared rule pairs. |
| [../../benchmark/parity/README.md](../../../benchmark/parity/README.md) | Document | Documents per-system parity wrappers. |
| [../../../runtime/tests/packaging/notices.vitest.ts](../../../runtime/tests/packaging/notices.vitest.ts) | Test | Checks packaging notices, not rule content parity. |
| [../../../benchmark/gates/rule_parity.py](../../../benchmark/gates/rule_parity.py) | Benchmark | Runs the selected rule comparison. |

### Related

- [Router contract fixtures and differential](#router-contract-fixtures-and-differential)
- [Twin divergence grader and report check](#twin-divergence-grader-and-report-check)

---

## Twin divergence grader and report check

Read this entry to know how twin scenario outcomes are graded and how a report is checked.

### How it works

- The grader compares skill and Project scenario outcomes for declared twin pairs.
- It checks the report for reply lint findings.
- The twin grader reads scenario results and identifies agreement or divergence for paired cases.
- `check_report.sh` runs the reply lint and twin comparison against a report directory.

### Limits

- Findings remain report results and do not edit the source package.

### Source

| File | Type | Role |
|---|---|---|
| [../../benchmark/grader/README.md](../../../benchmark/grader/README.md) | Document | Documents the graders. |
| [../../../benchmark/grader/twin_divergence.py](../../../benchmark/grader/twin_divergence.py) | Code | Compares declared scenario twins. |
| [../../../benchmark/grader/check_report.sh](../../../benchmark/grader/check_report.sh) | Code | Runs report checks. |
| [../../benchmark/reports/2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md](../../../benchmark/reports/2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md) | Playbook | Records one completed manual playbook benchmark and check output. |

### Related

- [Rule parity script](#rule-parity-script)
- [Parity wrappers](#parity-wrappers)

---

## Parity wrappers

Read this entry to know what the parity wrapper commands run.

### How it works

- The parity directory exposes Media Editor wrapper commands for shared parity, query, residency and receipt checks.
- Each wrapper changes to the parity directory and invokes the corresponding shared script with the Media Editor system identifier.
- The wrappers declare exit behavior in their headers.

### Source

| File | Type | Role |
|---|---|---|
| [../../benchmark/parity/README.md](../../../benchmark/parity/README.md) | Document | Describes available wrappers and shared ownership. |
| [../../../benchmark/parity/run_parity.sh](../../../benchmark/parity/run_parity.sh) | Code | Runs the shared parity validator. |
| [../../../benchmark/parity/run_query.sh](../../../benchmark/parity/run_query.sh) | Code | Runs shared query checks. |
| [../../../benchmark/parity/run_receipt_write.sh](../../../benchmark/parity/run_receipt_write.sh) | Code | Writes a shared upload receipt. |
| [../../../benchmark/parity/run_receipts.sh](../../../benchmark/parity/run_receipts.sh) | Code | Validates shared receipt records. |
| [../../../benchmark/parity/run_residency.sh](../../../benchmark/parity/run_residency.sh) | Code | Runs the shared residency check. |
| [../../../benchmark/parity/run_parity.sh](../../../benchmark/parity/run_parity.sh) | Benchmark | Validates parity behavior. |
| [../../../benchmark/parity/run_residency.sh](../../../benchmark/parity/run_residency.sh) | Benchmark | Validates residency behavior. |

No test.

### Related

- [Twin divergence grader and report check](#twin-divergence-grader-and-report-check)
- [Runtime test suites and pinned run](#runtime-test-suites-and-pinned-run)

---

## Runtime test suites and pinned run

Read this entry to know what the runtime test suites cover and how the pinned run works.

**Example:** `npm run test:pinned`

### How it works

- The Vitest suites cover runtime modules, server dispatch, every tool family, CLI behavior and package builds.
- A separate runner covers pinned ffmpeg binaries.
- The tool suites use generated media and a local in-memory MCP client.
- `test:pinned` places verified platform binaries and runs Vitest with the pinned directory.
- Package scripts also cover bundle and plugin contents.

### Source

| File | Type | Role |
|---|---|---|
| [../../runtime/tests/README.md](../../../runtime/tests/README.md) | Document | Documents suite layout and test commands. |
| [../../runtime/tests/tools/README.md](../../../runtime/tests/tools/README.md) | Document | Maps tool suite groups. |
| [../../../runtime/scripts/test-pinned.ts](../../../runtime/scripts/test-pinned.ts) | Code | Places pinned binaries and runs Vitest. |
| [../../../runtime/package.json](../../../runtime/package.json) | Config | Declares test and test:pinned commands. |
| [../../runtime/tests/core/README.md](../../../runtime/tests/core/README.md) | Document | Maps shared module tests. |
| [../../runtime/tests/server/README.md](../../../runtime/tests/server/README.md) | Document | Maps server tests. |
| [../../runtime/tests/cli/README.md](../../../runtime/tests/cli/README.md) | Document | Maps command-line tests. |
| [../../runtime/tests/packaging/README.md](../../../runtime/tests/packaging/README.md) | Document | Maps packaging tests. |
| [../../runtime/tests/tools/image/README.md](../../../runtime/tests/tools/image/README.md) | Document | Maps image tests. |
| [../../runtime/tests/tools/audio/README.md](../../../runtime/tests/tools/audio/README.md) | Document | Maps audio tests. |
| [../../runtime/tests/tools/video/README.md](../../../runtime/tests/tools/video/README.md) | Document | Maps video tests. |
| [../../runtime/tests/tools/composition/README.md](../../../runtime/tests/tools/composition/README.md) | Document | Maps composition tests. |
| [../../runtime/tests/tools/media/README.md](../../../runtime/tests/tools/media/README.md) | Document | Maps media tests. |
| [../../runtime/tests/fixtures/README.md](../../../runtime/tests/fixtures/README.md) | Document | Documents fixture clips. |
| [../../runtime/tests/helpers/README.md](../../../runtime/tests/helpers/README.md) | Document | Documents test helpers. |

No test.

### Related

- [Parity wrappers](#parity-wrappers)
