---
title: "Media Editor: COMMAND LINE DISTRIBUTION AND SKILL"
description: "Feature catalog for COMMAND LINE, DISTRIBUTION and SKILL BEHAVIOR."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Media editor command"
  - "media editor command"
  - "media-editor"
  - "Argument input"
  - "argument input"
  - "--args"
  - "Runtime options"
  - "runtime options"
  - "--allowed-dir"
  - "Stdout contract exit codes and signal cleanup"
  - "stdout contract exit codes and signal cleanup"
  - "MCP server entry"
  - "media-editor-mcp"
  - "Claude Desktop extension bundle"
  - "claude desktop extension bundle"
  - "manifest.json"
  - "Claude Code plugin"
  - "claude code plugin"
  - "Bundle and plugin build scripts"
  - "bundle and plugin build scripts"
  - "build-bundle.ts"
  - "Skill route order"
  - "skill route order"
  - "sk-media-editor"
  - "Tool check behavior"
  - "tool check behavior"
  - "Skill naming and placement gate"
  - "skill naming and placement gate"
  - "Plain-language routing"
  - "plain-language routing"
  - "router-contract.md"
  - "Skill export delivery"
  - "skill export delivery"
---

# Media Editor: COMMAND LINE DISTRIBUTION AND SKILL

## Media editor command

**Media editor command (media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The media-editor command exposes tool discovery, schema inspection, health reporting, and one-tool execution.

list returns the registered tool names and descriptions. describe prints one tool schema. health reports the runtime environment. A tool-name subcommand runs that handler as a single call.

### How It Works

list returns the registered tool names and descriptions. describe prints one tool schema. health reports the runtime environment. A tool-name subcommand runs that handler as a single call.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Script | Parses subcommands and dispatches list, describe, health, and named tool calls. |
| [../../../runtime/src/server/all-tools.ts](../../../runtime/src/server/all-tools.ts) | Shared | Defines the runtime tool roster. |
| [../../../runtime/package.json](../../../runtime/package.json) | Script | Maps the media-editor binary to dist/cli.js. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Vitest | Covers command dispatch and tool lookup. |
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Vitest | Covers spawned CLI calls and process output. |
| [../../runtime/tests/README.md](../../../runtime/tests/README.md) | Reference | Documents CLI test commands and suite scope. |

### Related

- [Argument input](#argument-input) - Neighboring command line entry.

## Argument input

**Argument input (--args)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

A media-editor tool call reads its JSON arguments from exactly one of --args, --args-file, or standard input.

--args parses inline JSON. --args-file reads JSON from the named file. With neither option, a piped standard input supplies the argument object. On an interactive terminal the call starts from an empty object. Conflicting argument sources are rejected as usage errors.

### How It Works

--args parses inline JSON. --args-file reads JSON from the named file. With neither option, a piped standard input supplies the argument object. On an interactive terminal the call starts from an empty object. Conflicting argument sources are rejected as usage errors.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Script | Parses the three argument sources and validates their exclusivity. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Shared | Parses command-line configuration values. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Vitest | Covers argument parsing and JSON input paths. |
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Vitest | Covers invalid and valid CLI dispatch input. |

### Related

- [Media editor command](#media-editor-command) - Neighboring command line entry.
- [Runtime options](#runtime-options) - Neighboring command line entry.

## Runtime options

**Runtime options (--allowed-dir)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The command accepts folder, timeout, and data-directory options for one CLI process.

--allowed-dir can be repeated to add readable roots. --output-dir chooses the export destination. --data-dir chooses persistent data storage. --timeout sets the per-run limit. Command options override matching environment settings. With no flag and no matching environment value, the allowed root is the project folder and the output folder is `<project folder>/media files/export`. The project folder is the working folder, or the folder that holds `media files` when the command starts inside one.

### How It Works

--allowed-dir can be repeated to add readable roots. --output-dir chooses the export destination. --data-dir chooses persistent data storage. --timeout sets the per-run limit. Command options override matching environment settings. With no flag and no matching environment value, the allowed root is the project folder and the output folder is `<project folder>/media files/export`. The project folder is the working folder, or the folder that holds `media files` when the command starts inside one.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Script | Reads CLI flags and passes the runtime configuration. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Shared | Defines defaults, environment precedence, validation, and warnings. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Shared | Applies the loaded timeout and directories to tool calls. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/core/config.vitest.ts](../../../runtime/tests/core/config.vitest.ts) | Vitest | Covers options, environment values, defaults, and warnings. |
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Vitest | Covers configured CLI dispatch. |
| [../../../runtime/tests/server/tool-context.vitest.ts](../../../runtime/tests/server/tool-context.vitest.ts) | Vitest | Checks runtime settings in tool context. |

### Related

- [Argument input](#argument-input) - Neighboring command line entry.
- [Stdout contract exit codes and signal cleanup](#stdout-contract-exit-codes-and-signal-cleanup) - Neighboring command line entry.

## Stdout contract exit codes and signal cleanup

**Stdout contract exit codes and signal cleanup (media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The CLI writes one JSON result to stdout, sends logs to stderr, and returns distinct process exit codes for success, tool error, usage error, startup error, and signals.

Success exits with 0. A tool error exits with 1. Usage and argument errors exit with 2. Startup errors exit with 3. SIGINT and SIGTERM return 130 and 143 after active child processes and temporary outputs are cleaned up.

### How It Works

Success exits with 0. A tool error exits with 1. Usage and argument errors exit with 2. Startup errors exit with 3. SIGINT and SIGTERM return 130 and 143 after active child processes and temporary outputs are cleaned up.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Script | Formats the JSON output and maps dispatch outcomes to process exit codes. |
| [../../../runtime/src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Shared | Tracks child processes and performs signal cleanup. |
| [../../../runtime/src/core/errors.ts](../../../runtime/src/core/errors.ts) | Shared | Defines structured failure codes. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Vitest | Checks stdout JSON and process exit behavior. |
| [../../../runtime/tests/cli/in-flight-outputs.vitest.ts](../../../runtime/tests/cli/in-flight-outputs.vitest.ts) | Vitest | Checks cleanup for interrupted output work. |
| [../../../runtime/tests/core/process-runner.vitest.ts](../../../runtime/tests/core/process-runner.vitest.ts) | Vitest | Covers process limits, stderr, timeouts, and cleanup. |

### Related

- [Runtime options](#runtime-options) - Neighboring command line entry.

## MCP server entry

**MCP server entry (media-editor-mcp)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The MCP server starts on stdio and registers the runtime tool roster with the server SDK.

The server creates tool context and exposes registered tools through the MCP protocol. The Desktop extension manifest starts dist/index.js. The Claude Code plugin uses the separate CLI entry and does not register an MCP server.

### How It Works

The server creates tool context and exposes registered tools through the MCP protocol. The Desktop extension manifest starts dist/index.js. The Claude Code plugin uses the separate CLI entry and does not register an MCP server.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/src/index.ts](../../../runtime/src/index.ts) | Handler | Starts the stdio server entry. |
| [../../../runtime/src/server/create-server.ts](../../../runtime/src/server/create-server.ts) | Shared | Creates the MCP server and registers tools. |
| [../../../runtime/src/server/all-tools.ts](../../../runtime/src/server/all-tools.ts) | Shared | Collects the registered tool definitions. |
| [../../../runtime/package.json](../../../runtime/package.json) | Script | Declares the media-editor-mcp entry point. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/server/stdio.vitest.ts](../../../runtime/tests/server/stdio.vitest.ts) | MCP integration test | Checks tools/list and media_health through the built stdio server. |
| [../../../runtime/tests/server/registry.vitest.ts](../../../runtime/tests/server/registry.vitest.ts) | Vitest | Checks registration, listing, and dispatch errors. |

### Related

- [Claude Desktop extension bundle](#claude-desktop-extension-bundle) - Neighboring distribution entry.

## Claude Desktop extension bundle

**Claude Desktop extension bundle (manifest.json)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The Desktop extension manifest packages the MCP server, declares its tools, and exposes allowed-directory and output-directory settings.

The bundle includes the compiled server, production dependencies, assets, notices, and the matching pinned ffmpeg and ffprobe build. The build process validates the manifest, packs the extension, re-reads the artifact, and checks its contents.

### How It Works

The bundle includes the compiled server, production dependencies, assets, notices, and the matching pinned ffmpeg and ffprobe build. The build process validates the manifest, packs the extension, re-reads the artifact, and checks its contents.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/manifest.json](../../../runtime/manifest.json) | Script | Declares the extension entry, settings, and tool descriptions. |
| [../../../runtime/scripts/build-bundle.ts](../../../runtime/scripts/build-bundle.ts) | Script | Stages, validates, packs, and re-reads a platform bundle. |
| [../../../runtime/scripts/bundle/targets.ts](../../../runtime/scripts/bundle/targets.ts) | Shared | Defines platform bundle names and target manifests. |
| [../../../runtime/scripts/bundle/artifacts.ts](../../../runtime/scripts/bundle/artifacts.ts) | Shared | Fetches, extracts, hashes, and inspects artifacts. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/packaging/manifest.vitest.ts](../../../runtime/tests/packaging/manifest.vitest.ts) | Vitest | Checks extension manifest consistency. |
| [../../../runtime/tests/packaging/bundle-contents.vitest.ts](../../../runtime/tests/packaging/bundle-contents.vitest.ts) | Vitest | Checks packed bundle contents when bundles are present. |
| [../../../runtime/tests/packaging/artifacts.vitest.ts](../../../runtime/tests/packaging/artifacts.vitest.ts) | Vitest | Checks artifact and bundle helper behavior. |

### Related

- [MCP server entry](#mcp-server-entry) - Neighboring distribution entry.
- [Claude Code plugin](#claude-code-plugin) - Neighboring distribution entry.

## Claude Code plugin

**Claude Code plugin (media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The Claude Code plugin ships the Media Editor skill and bin shims that invoke the media-editor CLI.

The POSIX and Windows shims run node against server/dist/cli.js. The plugin manifest contains no MCP server registration. The plugin build rejects an MCP registration and checks the copied skill and staged server.

### How It Works

The POSIX and Windows shims run node against server/dist/cli.js. The plugin manifest contains no MCP server registration. The plugin build rejects an MCP registration and checks the copied skill and staged server.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/claude-plugin/.claude-plugin/plugin.json](../../../runtime/claude-plugin/.claude-plugin/plugin.json) | Script | Declares the plugin metadata without an MCP server field. |
| `runtime/claude-plugin/bin/media-editor` | Script | Starts the CLI from the plugin server folder on POSIX. |
| `runtime/claude-plugin/bin/media-editor.cmd` | Script | Starts the CLI from the plugin server folder on Windows. |
| [../../../runtime/scripts/build-plugin.ts](../../../runtime/scripts/build-plugin.ts) | Script | Unpacks a Desktop bundle, copies the skill, and writes shims. |
| [../../runtime/claude-plugin/README.md](../../../runtime/claude-plugin/README.md) | Reference | Documents plugin routes, requirements, and boundaries. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/packaging/build-plugin.vitest.ts](../../../runtime/tests/packaging/build-plugin.vitest.ts) | Vitest | Covers plugin filling and its registration boundary. |
| [../../../runtime/tests/packaging/targets.vitest.ts](../../../runtime/tests/packaging/targets.vitest.ts) | Vitest | Checks platform bundle targets. |

### Related

- [Claude Desktop extension bundle](#claude-desktop-extension-bundle) - Neighboring distribution entry.
- [Bundle and plugin build scripts](#bundle-and-plugin-build-scripts) - Neighboring distribution entry.

## Bundle and plugin build scripts

**Bundle and plugin build scripts (build-bundle.ts)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Build scripts compile the runtime, create per-platform Desktop extension bundles, fill the Claude Code plugin, and run tests on pinned binaries.

npm run bundle accepts one platform target or all supported targets. npm run plugin fills the plugin from a built bundle. npm run test:pinned places the machine's pinned binaries and runs Vitest with the pinned binary directory configured.

### How It Works

npm run bundle accepts one platform target or all supported targets. npm run plugin fills the plugin from a built bundle. npm run test:pinned places the machine's pinned binaries and runs Vitest with the pinned binary directory configured.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../runtime/package.json](../../../runtime/package.json) | Script | Defines build, bundle, plugin, and test:pinned commands. |
| [../../../runtime/scripts/build-bundle.ts](../../../runtime/scripts/build-bundle.ts) | Script | Builds Desktop extension bundles. |
| [../../../runtime/scripts/build-plugin.ts](../../../runtime/scripts/build-plugin.ts) | Script | Fills the Claude Code plugin. |
| [../../../runtime/scripts/test-pinned.ts](../../../runtime/scripts/test-pinned.ts) | Script | Runs the suite with verified pinned binaries. |
| [../../../runtime/scripts/package-root.ts](../../../runtime/scripts/package-root.ts) | Shared | Requires scripts to run from the package root. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../runtime/tests/packaging/build-plugin.vitest.ts](../../../runtime/tests/packaging/build-plugin.vitest.ts) | Vitest | Covers plugin build behavior. |
| [../../../runtime/tests/packaging/test-pinned.vitest.ts](../../../runtime/tests/packaging/test-pinned.vitest.ts) | Vitest | Covers the pinned test runner. |
| [../../runtime/scripts/README.md](../../../runtime/scripts/README.md) | Reference | Documents packaging and pinned test commands. |

### Related

- [Claude Code plugin](#claude-code-plugin) - Neighboring distribution entry.

## Skill route order

**Skill route order (sk-media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The skill tries the media-editor command first, uses hand-written ffmpeg guidance when the command is unavailable, and falls back to advice when neither route can execute.

The skill checks command availability before processing. When the CLI is unavailable, it checks for local ffmpeg and ffprobe. Unsupported or unavailable execution becomes exact command guidance or a setup offer, without a claimed file write.

### How It Works

The skill checks command availability before processing. When the CLI is unavailable, it checks for local ffmpeg and ffprobe. Unsupported or unavailable execution becomes exact command guidance or a setup offer, without a claimed file write.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Shared | Defines the route order and execution boundaries. |
| [cli.md](../cli.md) | Reference | Documents command-first use and allowed CLI route. |
| [tools.md](../tools.md) | Reference | Documents tool checks and capability fallbacks. |
| [router-contract.md](../router-contract.md) | Reference | Defines mode routing and aliases. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/skill-route-order/command-first.md](../../manual-testing-playbook/skill-route-order/command-first.md) | Manual playbook | Checks the CLI route. |
| [../manual-testing-playbook/skill-route-order/fallback-to-local-ffmpeg.md](../../manual-testing-playbook/skill-route-order/fallback-to-local-ffmpeg.md) | Manual playbook | Checks the local ffmpeg fallback. |
| [../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md](../../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md) | Manual playbook | Checks advice when execution tools are absent. |

### Related

- [Tool check behavior](#tool-check-behavior) - Neighboring skill behavior entry.

## Tool check behavior

**Tool check behavior (sk-media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The skill verifies the available Media Editor command or local ffmpeg capabilities before it reports a processing result.

The command route uses media-editor health and tool descriptions. The local route checks ffmpeg and the encoders or filters needed by the selected operation. To look at a file before naming it, the local route renders one small preview into the system temp folder, never under `media files/`. It writes with `-n`, never `-y`, runs trial encodes for a size target in the temp folder and writes the confirmed name once, so no export is replaced. A missing binary or capability is reported before processing. When `media-editor health` sets `nextStep` to `media_setup_ffmpeg`, the skill runs that tool without consent in the same turn and puts the download plan in its one question.

### How It Works

The command route uses media-editor health and tool descriptions. The local route checks ffmpeg and the encoders or filters needed by the selected operation. To look at a file before naming it, the local route renders one small preview into the system temp folder, never under `media files/`. It writes with `-n`, never `-y`, runs trial encodes for a size target in the temp folder and writes the confirmed name once, so no export is replaced. A missing binary or capability is reported before processing. When `media-editor health` sets `nextStep` to `media_setup_ffmpeg`, the skill runs that tool without consent in the same turn and puts the download plan in its one question.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Shared | Requires the tool check before a write. |
| [tools.md](../tools.md) | Reference | Defines command health, binary, encoder, and filter checks. |
| [cli.md](../cli.md) | Reference | Defines CLI health and schema inspection. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md](../../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md) | Manual playbook | Checks missing-tool advice. |
| [../manual-testing-playbook/skill-tool-verification/consent-before-ffmpeg-download.md](../../manual-testing-playbook/skill-tool-verification/consent-before-ffmpeg-download.md) | Manual playbook | Checks setup consent before install. |
| [../manual-testing-playbook/skill-tool-verification/error-code-handoff.md](../../manual-testing-playbook/skill-tool-verification/error-code-handoff.md) | Manual playbook | Checks a path error hand-off. |

### Related

- [Skill route order](#skill-route-order) - Neighboring skill behavior entry.
- [Skill naming and placement gate](#skill-naming-and-placement-gate) - Neighboring skill behavior entry.

## Skill naming and placement gate

**Skill naming and placement gate (sk-media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

Before the first write, the skill asks one question that proposes readable names and one destination for the requested outputs.

The gate confirms the output name or names and whether files go in the export root or one numbered folder. For a multi-call batch, the skill carries the first returned targetFolder into later tool calls. Every other clarification joins the same question. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### How It Works

The gate confirms the output name or names and whether files go in the export root or one numbered folder. For a multi-call batch, the skill carries the first returned targetFolder into later tool calls. Every other clarification joins the same question. A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point. When the request does not yet say what the media shows, the question proposes a working name from the stated purpose, and the answer refines it. When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Shared | Defines the pre-write naming and placement gate. |
| [cli.md](../cli.md) | Reference | Documents fileName, subfolder, and targetFolder arguments. |
| [tools.md](../tools.md) | Reference | Documents output naming and placement fields. |
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Shared | Implements shared readable names and destinations. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/skill-ambiguity-intake/one-comprehensive-question.md](../../manual-testing-playbook/skill-ambiguity-intake/one-comprehensive-question.md) | Manual playbook | Checks one comprehensive intake question. |
| [../manual-testing-playbook/skill-export-delivery/readable-name-proposal.md](../../manual-testing-playbook/skill-export-delivery/readable-name-proposal.md) | Manual playbook | Checks a readable name proposal. |
| [../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md) | Manual playbook | Checks one question and one destination for a batch. |

### Related

- [Tool check behavior](#tool-check-behavior) - Neighboring skill behavior entry.
- [Plain-language routing](#plain-language-routing) - Neighboring skill behavior entry.

## Plain-language routing

**Plain-language routing (router-contract.md)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

The skill reads the request in plain words, in English or Dutch. A stated wish wins over topic words and file names. With two wishes, the first one in the text wins.

Every wish leads to image, audio, video, streaming, repair or one plain question. The route contract publishes fixtures and a differential script that checks the skill router against the contract.

### How It Works

Every wish leads to image, audio, video, streaming, repair or one plain question. The route contract publishes fixtures and a differential script that checks the skill router against the contract.

### Implementation

| File | Layer | Role |
|---|---|---|
| [router-contract.md](../router-contract.md) | Reference | Defines the wishes, the signal words and their order. |
| [../SKILL.md](../../SKILL.md) | Shared | Loads the routing contract. |
| [../../../benchmark/router/route_contract.py](../../../benchmark/router/route_contract.py) | Script | Implements the routing contract oracle. |
| [../../../benchmark/router/differential.py](../../../benchmark/router/differential.py) | Script | Compares the router behavior against fixtures. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../benchmark/router/fixtures.json](../../../benchmark/router/fixtures.json) | Fixture | Contains plain requests with their routes. |
| [../../../benchmark/router/run_fixtures.sh](../../../benchmark/router/run_fixtures.sh) | Benchmark | Runs the route fixtures. |
| [../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md](../../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md) | Manual playbook | Checks first-command precedence. |
| [../manual-testing-playbook/skill-request-routing/video-request-routing.md](../../manual-testing-playbook/skill-request-routing/video-request-routing.md) | Manual playbook | Checks a video alias. |

### Related

- [Skill naming and placement gate](#skill-naming-and-placement-gate) - Neighboring skill behavior entry.
- [Skill export delivery](#skill-export-delivery) - Neighboring skill behavior entry.

## Skill export delivery

**Skill export delivery (sk-media-editor)**

<!-- sk-doc-template: skill_asset_feature_catalog -->

After a skill operation writes a result, the skill reports the path and reads back the file when the route supports it.

The response distinguishes a successful file write from advice or a refusal. The operation result supplies the output path and any returned media details. A project run without execution tools cannot claim the same delivery.

### How It Works

The response distinguishes a successful file write from advice or a refusal. The operation result supplies the output path and any returned media details. A project run without execution tools cannot claim the same delivery.

### Implementation

| File | Layer | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Shared | Defines export response and read-back expectations. |
| [cli.md](../cli.md) | Reference | Documents the CLI result shape and file output. |
| [tools.md](../tools.md) | Reference | Documents tool output and read-back behavior. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../manual-testing-playbook/skill-export-delivery/export-first-path-response.md](../../manual-testing-playbook/skill-export-delivery/export-first-path-response.md) | Manual playbook | Checks the export path delivery. |
| [../manual-testing-playbook/skill-export-delivery/export-root-no-subfolder.md](../../manual-testing-playbook/skill-export-delivery/export-root-no-subfolder.md) | Manual playbook | Checks export-root placement. |
| [../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md) | Manual playbook | Checks batch placement. |

### Related

- [Plain-language routing](#plain-language-routing) - Neighboring skill behavior entry.
