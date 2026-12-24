# Route Contract (executable)

Deterministic characterization of how the Barter Media Editor routes a
request to a mode, binds a tool group and a local fallback, and decides
whether to ask one comprehensive question, so routing behavior is testable
without invoking a model. The router itself lives in
`sk-media-editor/references/router-contract.md`, and the Claude Project
kernel ends with the same code minus its comments under `## 8. ROUTER CODE`.
claude.ai still interprets prose stochastically, so live adherence testing
remains mandatory.

## Files

- `route_contract.py`: the deterministic oracle (plain-word wish patterns,
  word-boundary signal scoring, one primary mode, tool binding, disambiguation,
  resources, schema).
- `fixtures.json`: the expected route objects (test oracle).
- `differential.py`: executes the contract's pseudocode in each host state and
  holds it, the oracle and the kernel's copy equal.
- `run_fixtures.sh`: gate runner. It runs both checks and exits 0 only when both
  pass, 2 when an input is missing.

## Run

```bash
bash run_fixtures.sh
# or each check directly:
python3 route_contract.py fixtures.json
python3 differential.py
# or inspect a single request:
python3 route_contract.py "extract the audio from this video file"
```

## Route object

Every request resolves to one stable object:

```json
{
  "mode": "AUDIO",
  "tool": "audio_*",
  "fallback": "ffmpeg",
  "source": "explicit",
  "needs_disambiguation": false,
  "resources": [
    "references/media-framework.md",
    "references/video-and-audio-operations.md"
  ]
}
```

The schema rejects unknown or duplicate fields and any tool or fallback
outside the fixed vocabulary, so the manifest cannot drift silently from the
contract.

## Decision rules (durable rationale)

- **Stated wishes**: a wish said in so many words selects a mode outright, in
  English or Dutch. "extract the sound", "cut the first 10 seconds", "make it
  streamable", "repair this file" and "help me choose" each bind their mode
  before any scoring runs.
- **One primary mode, a stated wish wins**: a stated wish beats every other
  signal, so "extract the audio from this video file" binds AUDIO, not VIDEO.
  With two wishes the earliest one in the text wins. Without a wish, the
  highest word-boundary signal score wins. Table order breaks a tie, and no
  second mode loads a second resource pack. File names are the strongest
  signal a user gives.
- **Word-boundary signals**: `photo` matches "compress this photo" but never
  "photography". A medium noun weighs 4, `hls` weighs 5, a format or file
  extension weighs 3, an operation word weighs 2 and a problem phrase such as
  "won't play" weighs 5. A negated word switches nothing on. The negator
  counts only inside its own clause.
- **Disambiguation gate**: a request with no wish and no signal routes to
  INTERACTIVE with `needs_disambiguation=true`, so the router asks one
  comprehensive question in plain words instead of inventing the media type.
- **Tool binding**: `tool` is the Media Editor tool group the mode calls
  when the tools are available: `image_*`, `video_*`, `audio_*`,
  `video_hls_ladder`, `media_probe then media_repair`, and `auto` for
  Interactive. `fallback` is the local tool when they are not: `ffmpeg`,
  `ffprobe then ffmpeg` for Repair, none for Interactive. Which route is
  live is a runtime concern this oracle does not simulate.
- **Runtime discovery + guarded loading**: every routing call resolves
  resource names against the live `references/*.md` and `assets/*.md`
  inventory (discover, existence-check, dedupe). A renamed or deleted
  reference degrades to a smaller resource set instead of a dead path or
  crash, which is why the fixtures pin every resource path: a stale name
  fails here and nowhere else.

## Differential gate

`differential.py` runs four guards:

- **Copy parity**: the kernel's `## 8. ROUTER CODE` block equals the
  contract block with its comments removed, line for line and as a syntax
  tree. `SKILL.md` carries no python fence, and no Router Contract Knowledge
  document exists.
- **Table parity**: the wish patterns, the signal weights in table order, the
  negators, resource lanes, tool groups, fallbacks, the habit-normalization
  patterns and the checklist match the oracle.
- **Behavior parity**: every fixture input is routed through the pseudocode
  and the oracle in six host states. The pseudocode decides the live route
  from `media_cli_available()`, `media_tools_connected()` and
  `verify_ffmpeg()`, so the gate binds all three per state and checks that
  the route is `cli`, `tools`, `ffmpeg` or `advice` as the state requires
  while the routing decision stays the same. `load` is stubbed because it
  decides nothing.
- **Coverage**: the fixtures exercise every wish pattern, every mode by
  explicit wish and by plain-word scoring and the fallback.

The matrix is the fixture inputs times the six host states. A pass prints
`PASSED N/N differential checks`.
