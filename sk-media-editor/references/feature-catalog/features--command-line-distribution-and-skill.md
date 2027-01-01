---
title: "Media Editor: Command line distribution and skill"
description: "Feature catalog for command line, distribution and skill behavior."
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

# Media Editor: Command line distribution and skill

[All features](feature-catalog.md) · [Media editor command](#media-editor-command) · [Argument input](#argument-input) · [Runtime options](#runtime-options) · [Stdout contract exit codes and signal cleanup](#stdout-contract-exit-codes-and-signal-cleanup) · [MCP server entry](#mcp-server-entry) · [Claude Desktop extension bundle](#claude-desktop-extension-bundle) · [Claude Code plugin](#claude-code-plugin) · [Bundle and plugin build scripts](#bundle-and-plugin-build-scripts) · [Skill route order](#skill-route-order) · [Tool check behavior](#tool-check-behavior) · [Skill naming and placement gate](#skill-naming-and-placement-gate) · [Plain-language routing](#plain-language-routing) · [Skill export delivery](#skill-export-delivery)

---

## Media editor command

Use this command to reach the Media Editor tools from the terminal.

**Example:** `media-editor list`

### How it works

- `list` returns the registered tool names and descriptions.
- `describe` prints one tool schema.
- `health` reports the runtime environment.
- A tool-name subcommand runs that handler as a single call.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Code | Parses subcommands and dispatches list, describe, health, and named tool calls. |
| [../../../runtime/src/server/all-tools.ts](../../../runtime/src/server/all-tools.ts) | Code | Defines the runtime tool roster. |
| [../../../runtime/package.json](../../../runtime/package.json) | Config | Maps the media-editor binary to dist/cli.js. |
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Test | Covers command dispatch and tool lookup. |
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Test | Covers spawned CLI calls and process output. |
| [../../runtime/tests/README.md](../../../runtime/tests/README.md) | Document | Documents CLI test commands and suite scope. |

### Related

- [Argument input](#argument-input)

---

## Argument input

Use this to pass one tool call its JSON arguments. The call reads them from exactly one source.

**Example:** `media-editor image_probe --args '{"inputPath":"/abs/path/shot.png","preview":true}'`

### How it works

- `--args` parses inline JSON.
- `--args-file` reads JSON from the named file.
- With neither option, a piped standard input supplies the argument object.
- On an interactive terminal the call starts from an empty object.

### Limits

- Conflicting argument sources are rejected as usage errors.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Code | Parses the three argument sources and validates their exclusivity. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Code | Parses command-line configuration values. |
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Test | Covers argument parsing and JSON input paths. |
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Test | Covers invalid and valid CLI dispatch input. |

### Related

- [Media editor command](#media-editor-command)
- [Runtime options](#runtime-options)

---

## Runtime options

Use these flags to set the folders and the timeout of one command process.

### How it works

- `--allowed-dir` can be repeated to add readable roots.
- `--output-dir` chooses the export destination.
- `--data-dir` chooses persistent data storage.
- `--timeout` sets the per-run limit.
- Command options override matching environment settings.
- With no flag and no matching environment value, the allowed root is the project folder and the output folder is `<project folder>/media files/export`.
- The project folder is the working folder, or the folder that holds `media files` when the command starts inside one.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Code | Reads CLI flags and passes the runtime configuration. |
| [../../../runtime/src/core/config.ts](../../../runtime/src/core/config.ts) | Code | Defines defaults, environment precedence, validation, and warnings. |
| [../../../runtime/src/server/tool-context.ts](../../../runtime/src/server/tool-context.ts) | Code | Applies the loaded timeout and directories to tool calls. |
| [../../../runtime/tests/core/config.vitest.ts](../../../runtime/tests/core/config.vitest.ts) | Test | Covers options, environment values, defaults, and warnings. |
| [../../../runtime/tests/cli/dispatch.vitest.ts](../../../runtime/tests/cli/dispatch.vitest.ts) | Test | Covers configured CLI dispatch. |
| [../../../runtime/tests/server/tool-context.vitest.ts](../../../runtime/tests/server/tool-context.vitest.ts) | Test | Checks runtime settings in tool context. |

### Related

- [Argument input](#argument-input)
- [Stdout contract exit codes and signal cleanup](#stdout-contract-exit-codes-and-signal-cleanup)

---

## Stdout contract exit codes and signal cleanup

**Stdout contract exit codes and signal cleanup (media-editor)**

Use the exit code to tell how a call ended and read the JSON result from stdout.

### How it works

- The CLI writes one JSON result to stdout, sends logs to stderr and returns a distinct exit code for each outcome.
- Success exits with 0.
- A tool error exits with 1.
- Usage and argument errors exit with 2.
- Startup errors exit with 3.
- SIGINT and SIGTERM return 130 and 143 after active child processes and temporary outputs are cleaned up.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/cli.ts](../../../runtime/src/cli.ts) | Code | Formats the JSON output and maps dispatch outcomes to process exit codes. |
| [../../../runtime/src/core/process-runner.ts](../../../runtime/src/core/process-runner.ts) | Code | Tracks child processes and performs signal cleanup. |
| [../../../runtime/src/core/errors.ts](../../../runtime/src/core/errors.ts) | Code | Defines structured failure codes. |
| [../../../runtime/tests/cli/cli-process.vitest.ts](../../../runtime/tests/cli/cli-process.vitest.ts) | Test | Checks stdout JSON and process exit behavior. |
| [../../../runtime/tests/cli/in-flight-outputs.vitest.ts](../../../runtime/tests/cli/in-flight-outputs.vitest.ts) | Test | Checks cleanup for interrupted output work. |
| [../../../runtime/tests/core/process-runner.vitest.ts](../../../runtime/tests/core/process-runner.vitest.ts) | Test | Covers process limits, stderr, timeouts, and cleanup. |

### Related

- [Runtime options](#runtime-options)

---

## MCP server entry

This entry serves the Media Editor tools to MCP hosts over stdio.

### How it works

- The server starts on stdio and registers the runtime tool roster with the server SDK.
- The server creates tool context and exposes registered tools through the MCP protocol.
- The Desktop extension manifest starts `dist/index.js`.

### Limits

- The Claude Code plugin uses the separate CLI entry and does not register an MCP server.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/src/index.ts](../../../runtime/src/index.ts) | Code | Starts the stdio server entry. |
| [../../../runtime/src/server/create-server.ts](../../../runtime/src/server/create-server.ts) | Code | Creates the MCP server and registers tools. |
| [../../../runtime/src/server/all-tools.ts](../../../runtime/src/server/all-tools.ts) | Code | Collects the registered tool definitions. |
| [../../../runtime/package.json](../../../runtime/package.json) | Config | Declares the media-editor-mcp entry point. |
| [../../../runtime/tests/server/stdio.vitest.ts](../../../runtime/tests/server/stdio.vitest.ts) | Test | Checks tools/list and media_health through the built stdio server. |
| [../../../runtime/tests/server/registry.vitest.ts](../../../runtime/tests/server/registry.vitest.ts) | Test | Checks registration, listing, and dispatch errors. |

### Related

- [Claude Desktop extension bundle](#claude-desktop-extension-bundle)

---

## Claude Desktop extension bundle

This bundle installs the Media Editor MCP server into Claude Desktop.

### How it works

- The manifest packages the MCP server and declares its tools.
- It exposes allowed-directory and output-directory settings.
- The bundle includes the compiled server, production dependencies, assets, notices and the matching pinned ffmpeg and ffprobe build.

The build process runs these steps in order.

1. It validates the manifest.
2. It packs the extension.
3. It re-reads the artifact.
4. It checks its contents.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/manifest.json](../../../runtime/manifest.json) | Config | Declares the extension entry, settings, and tool descriptions. |
| [../../../runtime/scripts/build-bundle.ts](../../../runtime/scripts/build-bundle.ts) | Code | Stages, validates, packs, and re-reads a platform bundle. |
| [../../../runtime/scripts/bundle/targets.ts](../../../runtime/scripts/bundle/targets.ts) | Code | Defines platform bundle names and target manifests. |
| [../../../runtime/scripts/bundle/artifacts.ts](../../../runtime/scripts/bundle/artifacts.ts) | Code | Fetches, extracts, hashes, and inspects artifacts. |
| [../../../runtime/tests/packaging/manifest.vitest.ts](../../../runtime/tests/packaging/manifest.vitest.ts) | Test | Checks extension manifest consistency. |
| [../../../runtime/tests/packaging/bundle-contents.vitest.ts](../../../runtime/tests/packaging/bundle-contents.vitest.ts) | Test | Checks packed bundle contents when bundles are present. |
| [../../../runtime/tests/packaging/artifacts.vitest.ts](../../../runtime/tests/packaging/artifacts.vitest.ts) | Test | Checks artifact and bundle helper behavior. |

### Related

- [MCP server entry](#mcp-server-entry)
- [Claude Code plugin](#claude-code-plugin)

---

## Claude Code plugin

This plugin brings the Media Editor skill into Claude Code through bin shims that call the CLI.

### How it works

- The plugin ships the Media Editor skill and bin shims that invoke the media-editor CLI.
- The POSIX and Windows shims run node against `server/dist/cli.js`.
- The plugin build checks the copied skill and staged server.

### Limits

- The plugin manifest contains no MCP server registration.
- The plugin build rejects an MCP registration.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/claude-plugin/.claude-plugin/plugin.json](../../../runtime/claude-plugin/.claude-plugin/plugin.json) | Config | Declares the plugin metadata without an MCP server field. |
| `runtime/claude-plugin/bin/media-editor` | Code | Starts the CLI from the plugin server folder on POSIX. |
| `runtime/claude-plugin/bin/media-editor.cmd` | Code | Starts the CLI from the plugin server folder on Windows. |
| [../../../runtime/scripts/build-plugin.ts](../../../runtime/scripts/build-plugin.ts) | Code | Unpacks a Desktop bundle, copies the skill, and writes shims. |
| [../../runtime/claude-plugin/README.md](../../../runtime/claude-plugin/README.md) | Document | Documents plugin routes, requirements, and boundaries. |
| [../../../runtime/tests/packaging/build-plugin.vitest.ts](../../../runtime/tests/packaging/build-plugin.vitest.ts) | Test | Covers plugin filling and its registration boundary. |
| [../../../runtime/tests/packaging/targets.vitest.ts](../../../runtime/tests/packaging/targets.vitest.ts) | Test | Checks platform bundle targets. |

### Related

- [Claude Desktop extension bundle](#claude-desktop-extension-bundle)
- [Bundle and plugin build scripts](#bundle-and-plugin-build-scripts)

---

## Bundle and plugin build scripts

These scripts build and test the Media Editor distribution from the runtime package root.

### How it works

- The build scripts compile the runtime.
- `npm run bundle` creates per-platform Desktop extension bundles and accepts one platform target or all supported targets.
- `npm run plugin` fills the Claude Code plugin from a built bundle.
- `npm run test:pinned` places the machine's pinned binaries and runs Vitest with the pinned binary directory configured.

### Source

| File | Type | Role |
|---|---|---|
| [../../../runtime/package.json](../../../runtime/package.json) | Config | Defines build, bundle, plugin, and test:pinned commands. |
| [../../../runtime/scripts/build-bundle.ts](../../../runtime/scripts/build-bundle.ts) | Code | Builds Desktop extension bundles. |
| [../../../runtime/scripts/build-plugin.ts](../../../runtime/scripts/build-plugin.ts) | Code | Fills the Claude Code plugin. |
| [../../../runtime/scripts/test-pinned.ts](../../../runtime/scripts/test-pinned.ts) | Code | Runs the suite with verified pinned binaries. |
| [../../../runtime/scripts/package-root.ts](../../../runtime/scripts/package-root.ts) | Code | Requires scripts to run from the package root. |
| [../../../runtime/tests/packaging/build-plugin.vitest.ts](../../../runtime/tests/packaging/build-plugin.vitest.ts) | Test | Covers plugin build behavior. |
| [../../../runtime/tests/packaging/test-pinned.vitest.ts](../../../runtime/tests/packaging/test-pinned.vitest.ts) | Test | Covers the pinned test runner. |
| [../../runtime/scripts/README.md](../../../runtime/scripts/README.md) | Document | Documents packaging and pinned test commands. |

### Related

- [Claude Code plugin](#claude-code-plugin)

---

## Skill route order

**Skill route order (sk-media-editor)**

This order decides which route the skill takes for an edit.

### How it works

1. The skill checks command availability before processing.
2. It tries the media-editor command first.
3. When the command is unavailable, it checks for local ffmpeg and ffprobe and uses hand-written ffmpeg guidance.
4. Unsupported or unavailable execution becomes exact command guidance or a setup offer, without a claimed file write.

### Source

| File | Type | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Document | Defines the route order and execution boundaries. |
| [cli.md](../cli.md) | Document | Documents command-first use and allowed CLI route. |
| [tools.md](../tools.md) | Document | Documents tool checks and capability fallbacks. |
| [router-contract.md](../router-contract.md) | Document | Defines mode routing and aliases. |
| [../manual-testing-playbook/skill-route-order/command-first.md](../../manual-testing-playbook/skill-route-order/command-first.md) | Playbook | Checks the CLI route. |
| [../manual-testing-playbook/skill-route-order/fallback-to-local-ffmpeg.md](../../manual-testing-playbook/skill-route-order/fallback-to-local-ffmpeg.md) | Playbook | Checks the local ffmpeg fallback. |
| [../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md](../../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md) | Playbook | Checks advice when execution tools are absent. |

### Related

- [Tool check behavior](#tool-check-behavior)

---

## Tool check behavior

**Tool check behavior (sk-media-editor)**

The skill runs this check before it processes anything or reports a result.

**Example:** `media-editor health`

### How it works

- The skill verifies the available Media Editor command or local ffmpeg capabilities before it reports a processing result.
- The command route uses `media-editor health` and tool descriptions.
- The local route checks ffmpeg and the encoders or filters needed by the selected operation.
- To look at a file before naming it, the local route renders one small preview into the system temp folder, never under `media files/`.
- It runs trial encodes for a size target in the temp folder and writes the confirmed name once.
- A missing binary or capability is reported before processing.
- When `media-editor health` sets `nextStep` to `media_setup_ffmpeg`, the skill runs that tool without consent in the same turn and puts the download plan in its one question.

### Limits

- The local route writes with `-n`, never `-y`, so no export is replaced.

### Source

| File | Type | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Document | Requires the tool check before a write. |
| [tools.md](../tools.md) | Document | Defines command health, binary, encoder, and filter checks. |
| [cli.md](../cli.md) | Document | Defines CLI health and schema inspection. |
| [../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md](../../manual-testing-playbook/skill-tool-verification/missing-ffmpeg-refusal.md) | Playbook | Checks missing-tool advice. |
| [../manual-testing-playbook/skill-tool-verification/consent-before-ffmpeg-download.md](../../manual-testing-playbook/skill-tool-verification/consent-before-ffmpeg-download.md) | Playbook | Checks setup consent before install. |
| [../manual-testing-playbook/skill-tool-verification/error-code-handoff.md](../../manual-testing-playbook/skill-tool-verification/error-code-handoff.md) | Playbook | Checks a path error hand-off. |

### Related

- [Skill route order](#skill-route-order)
- [Skill naming and placement gate](#skill-naming-and-placement-gate)

---

## Skill naming and placement gate

**Skill naming and placement gate (sk-media-editor)**

Use this gate to know what the skill asks before it writes a file.

### How it works

- Before the first write, the skill asks one question that proposes readable names and one destination for the requested outputs.
- The gate confirms the output name or names and whether files go in the export root or one numbered folder.
- For a multi-call batch, the skill carries the first returned `targetFolder` into later tool calls.
- Every other clarification joins the same question.
- A reply that confirms the proposal without answering one of its points accepts the recommendation the question stated for that point.
- When the request does not yet say what the media shows, the question proposes a working name from the stated purpose and the answer refines it.

### Limits

- When every output already has a name the user gave and its place is settled, nothing is left to ask, so unstated settings take their smart defaults, named in the reply.

### Source

| File | Type | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Document | Defines the pre-write naming and placement gate. |
| [cli.md](../cli.md) | Document | Documents fileName, subfolder, and targetFolder arguments. |
| [tools.md](../tools.md) | Document | Documents output naming and placement fields. |
| [../../../runtime/src/core/output-folder.ts](../../../runtime/src/core/output-folder.ts) | Code | Implements shared readable names and destinations. |
| [../manual-testing-playbook/skill-ambiguity-intake/one-comprehensive-question.md](../../manual-testing-playbook/skill-ambiguity-intake/one-comprehensive-question.md) | Playbook | Checks one comprehensive intake question. |
| [../manual-testing-playbook/skill-export-delivery/readable-name-proposal.md](../../manual-testing-playbook/skill-export-delivery/readable-name-proposal.md) | Playbook | Checks a readable name proposal. |
| [../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md) | Playbook | Checks one question and one destination for a batch. |

### Related

- [Tool check behavior](#tool-check-behavior)
- [Plain-language routing](#plain-language-routing)

---

## Plain-language routing

The skill reads your request in plain words and sends it to the right operation.

### How it works

- The skill reads the request in plain words, in English or Dutch.
- A stated wish wins over topic words and file names.
- With two wishes, the first one in the text wins.
- Every wish leads to image, audio, video, streaming, repair or one plain question.
- The route contract publishes fixtures and a differential script that checks the skill router against the contract.

### Source

| File | Type | Role |
|---|---|---|
| [router-contract.md](../router-contract.md) | Document | Defines the wishes, the signal words and their order. |
| [../SKILL.md](../../SKILL.md) | Document | Loads the routing contract. |
| [../../../benchmark/router/route_contract.py](../../../benchmark/router/route_contract.py) | Code | Implements the routing contract oracle. |
| [../../../benchmark/router/differential.py](../../../benchmark/router/differential.py) | Code | Compares the router behavior against fixtures. |
| [../../../benchmark/router/fixtures.json](../../../benchmark/router/fixtures.json) | Fixture | Contains plain requests with their routes. |
| [../../../benchmark/router/run_fixtures.sh](../../../benchmark/router/run_fixtures.sh) | Benchmark | Runs the route fixtures. |
| [../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md](../../manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md) | Playbook | Checks first-command precedence. |
| [../manual-testing-playbook/skill-request-routing/video-request-routing.md](../../manual-testing-playbook/skill-request-routing/video-request-routing.md) | Playbook | Checks a video alias. |

### Related

- [Skill naming and placement gate](#skill-naming-and-placement-gate)
- [Skill export delivery](#skill-export-delivery)

---

## Skill export delivery

**Skill export delivery (sk-media-editor)**

After an operation writes a result, the skill reports the saved path first.

### How it works

- After a skill operation writes a result, the skill reports the path and reads back the file when the route supports it.
- The response distinguishes a successful file write from advice or a refusal.
- The operation result supplies the output path and any returned media details.

### Limits

- A project run without execution tools cannot claim the same delivery.

### Source

| File | Type | Role |
|---|---|---|
| [../SKILL.md](../../SKILL.md) | Document | Defines export response and read-back expectations. |
| [cli.md](../cli.md) | Document | Documents the CLI result shape and file output. |
| [tools.md](../tools.md) | Document | Documents tool output and read-back behavior. |
| [../manual-testing-playbook/skill-export-delivery/export-first-path-response.md](../../manual-testing-playbook/skill-export-delivery/export-first-path-response.md) | Playbook | Checks the export path delivery. |
| [../manual-testing-playbook/skill-export-delivery/export-root-no-subfolder.md](../../manual-testing-playbook/skill-export-delivery/export-root-no-subfolder.md) | Playbook | Checks export-root placement. |
| [../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md](../../manual-testing-playbook/skill-export-delivery/batch-naming-gate.md) | Playbook | Checks batch placement. |

### Related

- [Plain-language routing](#plain-language-routing)
