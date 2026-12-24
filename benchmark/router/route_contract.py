#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: ROUTE CONTRACT
# ───────────────────────────────────────────────────────────────

"""Deterministic route contract for the Barter Media Editor.

Characterizes a request into one stable route object so mode routing,
tool binding and disambiguation behavior are testable without invoking a
model. This is the executable oracle the skill and project kernels are
written against; it is not a claim about what claude.ai executes
internally.

The contract fixes the observed failure classes of plain-language
routing. Substring matching (a format word like `mov` matched inside
`move` or `photo` inside `photography`) must never select a mode. A word
about the subject is not a wish about the way of working, so repair words
fire on problem statements and directive phrases rather than on any
adjective in front of a noun. A negated word switches nothing on, so
"no audio please" and "niet kapot" route on what remains, and the
negator counts only inside its own clause. A word inside a phrase that
takes it away from the file or moves it onto another file scores nothing,
so the file that receives the edit decides. A generic word
such as "file" or "convert" carries no weight and never outvotes a
specific wish in the same sentence. Every match sits on a word boundary
and carries its common inflections and Dutch forms. A request that
plainly commands an ability in so many words wins outright. Otherwise the
highest word-boundary score wins. A request with neither asks one
question in plain words instead of guessing. Every decision here is
deterministic and fixture-checkable.

Python 3.9 compatible.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# ───────────────────────────────────────────────────────────────
# 1. ROUTING TABLES (PLAIN WORDS ONLY, WORD-BOUNDARY MATCHES)
# ───────────────────────────────────────────────────────────────

# Old shortcuts typed out of habit lose their meaning here. The two
# patterns below only rewrite the text, they never select a mode.
_DOLLAR_WORD_RE = re.compile(r"\$([A-Za-z]{2,})")
_DOLLAR_LETTER_RE = re.compile(r"\$[A-Za-z](?![A-Za-z])")

# Directive wishes said in so many words. Each pattern is a verb phrase
# that commands the ability, matched on word boundaries with its common
# inflections and Dutch forms. The earliest match in the text wins and
# table order breaks a tie, the way the first of two spoken wishes wins.
# A pattern never fires on a word that only describes the subject, because
# each one asks for the verb plus its object rather than a bare noun.
# The result decides: a gif, frame, thumbnail or screenshot out of a video
# is an image wish, with or without an article. "fix" commands a repair
# only without a property after it: fixing the colors or the volume is an
# edit of the file's own type, so the lookahead skips those matches.
EXPLICIT_WISHES: Dict[str, List[str]] = {
    "IMAGE": [
        r"\b(a|one|this|the) still (from|of|out of)\b",
        r"\b(make|maak|create|export|grab|extract|take|haal|krijg)\b[^.,;:]{0,40}?\b(gif|frames?|still|thumbnails?|screenshots?|beeld)\b",
        r"\b(gif|frames?|still|thumbnails?|screenshots?|beeld) (from|of|out of|van|uit)\b",
    ],
    "VIDEO": [
        r"\b((cut|trim) (the )?first|knip (de |het )?eerste)\b",
    ],
    "AUDIO": [
        r"\b(extract|strip|rip|get|separate|haal) (the|het|de) (sound|soundtrack|audio|track|music|geluid|muziek)\b",
        r"\b(the|het|de) (sound|soundtrack|audio|track|music|geluid|muziek) (out of|from|uit|van)\b",
        r"\bto (mp3|wav|m4a|aac|flac|ogg)\b",
    ],
    "HLS": [
        r"\bstreamable\b",
        r"\b(make|maak)(\s+\w+){1,3}\s+stream(able|ing|en)?\b",
        r"\b(geschikt|klaar) (om|voor)( te)? stream(en|ing)?\b",
        r"\bstream (this|the|my|deze|dit|het) (video|clip|mp4|mov|mkv|webm|avi)\b",
    ],
    "REPAIR": [
        r"\b(repair|repareer|herstel|fix) (the|this|my|these|our|it|een|de|het|dit|mijn|dat|deze)\b(?![^.,;:]{0,30}?\b(colou?rs?|brightness|contrast|crops?|volume|saturation|sharpness|exposure|levels?|kleur(en)?|helderheid)\b)",
    ],
    "INTERACTIVE": [
        r"\bhelp me (choose|pick|decide|figure out|kiezen)\b",
        r"\bnot sure (what|which|how)\b",
        r"\b(don't|dont|do not) know (what|which|how)\b",
        r"\bik weet niet\b",
    ],
}

# Words and phrases that score a mode without commanding it. A medium noun
# scores 4 and the unambiguous three-letter mode name "hls" scores 5, a
# format, file extension or topic word scores 3, an operation word scores 2
# and a symptom phrase scores 5, above a medium noun so a problem statement
# about a named file is a repair. Patterns that share a weight are merged
# into one alternation. Table order breaks a tie. Operation words sit below
# file names on purpose: "rotate" works on an image and on a video, so the
# file decides when both are present and the operation decides when no file
# is named. Patterns carry their own word boundaries and common
# inflections, so `photo` never matches inside `photography` and `mov`
# never matches inside `move`. File extensions are the strongest signal a
# user gives, so they score like a format word. Generic words such as
# "file", "media", "make" and "convert" carry no entry here and can never
# outvote a specific wish. Repair words score on problem statements and bare
# condition words, never on a directive, because the wish patterns above own
# those. The short forms people type count as their medium: vid, pic, img.
MODE_SIGNALS: Dict[str, List[Tuple[str, float]]] = {
    "IMAGE": [
        (r"\b(images?|pics?|imgs?)\b", 4),
        (r"\b(photos?|pictures?|foto'?s?|afbeeldingen?|png|jpe?g|webp|gif|heic|avif|svg|pdf)\b", 3),
        (r"\b(resiz(e[sd]?|ing)|crop(s|ped|ping)?|rotat(e[sd]?|ing)|flip(s|ped|ping)?)\b", 2),
    ],
    "VIDEO": [
        (r"\b(video'?s?|vids?)\b", 4),
        (r"\b(clips?|movies?|footage|mp4|mov|webm|mkv|avi)\b", 3),
        (r"\b(trim(s|med|ming)?|transcod(e[sd]?|ing)|concatenat(e[sd]?|ing)|overlay(s|ing)?|subtitles?|knip)\b", 2),
    ],
    "AUDIO": [
        (r"\b(audio|sound)\b", 4),
        (r"\b(tracks?|soundtracks?|music|geluid|muziek|mp3|wav|m4a|aac|flac|ogg|silence)\b", 3),
        (r"\b(extract(s|ed|ing)?|normaliz(e[sd]?|ing|ation))\b", 2),
    ],
    "HLS": [
        (r"\bhls\b", 5),
        (r"\b(stream(s|ing|able)?|adaptive|m3u8|ladder)\b", 3),
    ],
    "REPAIR": [
        (r"\b(is|are|was|were|zijn|sounds?|klinkt|klinken|lijkt|lijken) (broken|corrupted|kapot|damaged|beschadigd)\b", 5),
        (r"\b((won't|wont|doesn't|does not|will not|no longer)( \w+){0,3} (play|plays|open|opens|load|work|works)|stops? (playing|working))\b", 5),
        (r"\b(stutters?|stuttering|freezes?|freezing|laggy|lags?|lagging|hapert|haperen|stottert|stotteren)\b", 5),
        (r"\b(werkt niet|doet het niet|opent niet|stopt er mee|stopt ermee)\b", 5),
        (r"\b(werkt|werken|gaat|gaan|wil|willen|kan|kunnen|speelt|speel|doet|doen)\b[^.,;:]{0,15}?\bniet\b[^.,;:]{0,15}?\b(af|open|mee|ermee|werken|openen|afspelen|lukken)\b", 5),
        (r"\b(repair|repareer|corrupted)\b", 4),
        (r"\b(broken|damaged|kapot)\b", 3),
    ],
    "INTERACTIVE": [],
}

# Words inside a phrase that takes them away from the file, or moves them
# onto another file, are not the result. "Remove the sound from this video"
# edits the video, and "put this png on the mp4" edits the mp4: the file
# that receives the edit decides, and getting the sound OUT stays an audio
# wish. A take-away span ends at the word taken away and suppresses wishes
# and signals inside it; a relation span ends at the relation word and
# suppresses signals only, so a stated wish like "to mp3" still fires. The
# relation phrase needs a media word on both sides, so "a video on bikes"
# and "the soundtrack to a new folder" keep their own meaning.
_MEDIA_WORD = (r"images?|pics?|imgs?|photos?|pictures?|foto'?s?|afbeeldingen?|png|jpe?g|webp|gif|svg|pdf"
               r"|video'?s?|vids?|clips?|mp4|mov|webm|mkv|avi|audio|sound|music|geluid|muziek|mp3|wav|logo")
TAKE_AWAY_RE = re.compile(
    r"\b(?:remove[sd]?|removing|mute[sd]?|muting|delete[sd]?|deleting|verwijder\w*|demp\w*|take away)\b"
    r"[^.,;:]{0,40}?\b(?:sound|soundtrack|audio|track|music|geluid|muziek|silence)\b")
RELATION_RE = re.compile(
    r"\b(?:" + _MEDIA_WORD + r")\b[^.,;:]{0,25}?\b(?:on|onto|into|op|aan)\b"
    r"(?=[^.,;:]{0,25}?\b(?:" + _MEDIA_WORD + r")\b)")

# A signal word preceded by one of these within three words does not
# count, so "no audio please", "this is not a quick one" and "geen haast"
# switch nothing on. The negator counts only inside its own clause: a
# comma, full stop, semicolon, colon or line break ends it, so "no
# problem, repair this file" is a repair and "no rush" negates nothing
# that follows.
NEGATORS: Tuple[str, ...] = (
    "not", "no", "never", "without", "don't", "dont", "doesn't", "didn't",
    "can't", "cannot", "niet", "geen", "zonder",
)
NEGATION_WINDOW = 3
_WORD_EDGE = ".,!?;:'\"()[]{}"

# Tool binding per mode. The tool is the Media Editor tool group the mode calls
# when the tools are connected, and the fallback is the local tool it runs when
# they are not. Interactive binds neither until its one question names the
# media type. Which route is live (the command line, connected tools, local
# ffmpeg or advice) is a runtime concern and is intentionally not simulated
# here. This contract fixes only the routing decision.
TOOL_MAP: Dict[str, str] = {
    "IMAGE": "image_*",
    "VIDEO": "video_*",
    "AUDIO": "audio_*",
    "HLS": "video_hls_ladder",
    "REPAIR": "media_probe then media_repair",
    "INTERACTIVE": "auto",
}
FALLBACK_MAP: Dict[str, Optional[str]] = {
    "IMAGE": "ffmpeg",
    "VIDEO": "ffmpeg",
    "AUDIO": "ffmpeg",
    "HLS": "ffmpeg",
    "REPAIR": "ffprobe then ffmpeg",
    "INTERACTIVE": None,
}

# ───────────────────────────────────────────────────────────────
# 2. ROUTE OBJECT SCHEMA (FIXED FIELD SET; UNKNOWN OR DUPLICATE FIELDS REJECT)
# ───────────────────────────────────────────────────────────────

ROUTE_FIELDS = [
    "mode", "tool", "fallback", "source", "needs_disambiguation", "resources",
]

MODE_VALUES = ["IMAGE", "VIDEO", "AUDIO", "HLS", "REPAIR", "INTERACTIVE"]
TOOL_VALUES = ["image_*", "video_*", "audio_*", "video_hls_ladder",
               "media_probe then media_repair", "auto"]
FALLBACK_VALUES = [None, "ffmpeg", "ffprobe then ffmpeg"]
# "explicit" means the user plainly commanded the ability in words,
# "semantic" means the mode was scored from plain-word signals and
# "fallback" means nothing was found and one question follows.
SOURCE_VALUES = ["explicit", "semantic", "fallback"]

# ───────────────────────────────────────────────────────────────
# 3. RUNTIME DISCOVERY AND GUARDED LOADING (RESILIENT ROUTER MECHANICS)
# ───────────────────────────────────────────────────────────────

# Resource names below are resolved against the actual skill inventory at every
# call, so a renamed or deleted reference degrades to a smaller resource set
# instead of a dead path or a crash. This mirrors the canonical smart-router
# resilience pattern: discover, guard, dedupe, fall back.
SKILL_ROOT = Path(__file__).resolve().parent.parent.parent / "sk-media-editor"
RESOURCE_BASES = ("references", "assets")

ALWAYS = ["references/media-framework.md"]
RESOURCE_MAP: Dict[str, List[str]] = {
    "IMAGE": ["references/image-operations.md"],
    "VIDEO": ["references/video-and-audio-operations.md"],
    "AUDIO": ["references/video-and-audio-operations.md"],
    "HLS": ["assets/hls-video-conversion.md"],
    "REPAIR": ["references/interactive-intelligence.md"],
    "INTERACTIVE": ["references/interactive-intelligence.md"],
}

# One comprehensive intake question governs every ambiguous turn: the router
# asks once then waits and never invents the media type. The question offers
# the abilities in plain words and never asks the user to pick a mode by name
# or to type a command.
DISAMBIGUATION_CHECKLIST = [
    "Ask what the user wants done with the file in plain words, offering choices such as make it smaller, cut the start, extract the sound, make it streamable or fix it",
    "Confirm the file location, format and approximate size",
    "Confirm the processing goal and use case",
    "Ask one comprehensive question, then wait",
]


def discover_resource_inventory() -> set:
    """Return routable markdown paths under references/ and assets/.

    Returns package-relative posix paths (for example
    ``references/media-framework.md``) so the maps above resolve directly.
    A missing base contributes nothing instead of raising.
    """
    inventory = set()
    for base_name in RESOURCE_BASES:
        base = SKILL_ROOT / base_name
        if not base.exists():
            continue
        for path in base.rglob("*.md"):
            if path.is_file():
                inventory.add(path.relative_to(SKILL_ROOT).as_posix())
    return inventory


def guard_resources(names: List[str], inventory: set) -> List[str]:
    """Keep only resources that exist in the current inventory, dedupe, keep order."""
    seen = set()
    kept = []
    for name in names:
        if name in inventory and name not in seen:
            seen.add(name)
            kept.append(name)
    return kept


# ───────────────────────────────────────────────────────────────
# 4. NORMALIZATION + DETECTION
# ───────────────────────────────────────────────────────────────

def normalize_text(text: str) -> str:
    # An old shortcut typed out of habit loses its $: $quick reads as the plain
    # word quick, a one-letter $q disappears and an amount like $49 stays. A
    # curly apostrophe reads as a straight one, so "won’t" matches "won't"
    # and "don’t" negates like "don't", before any matching and any
    # negation check.
    text = text.replace("’", "'")
    text = _DOLLAR_WORD_RE.sub(r"\1", text)
    return _DOLLAR_LETTER_RE.sub("", text)


def _negated(text: str, start: int) -> bool:
    """Whether a negator sits within the window of words before a match.

    Only the match's own clause counts: a comma, full stop, semicolon,
    colon or line break ends the negator's reach, so "no problem, repair
    this file" is a repair. The words before the match are stripped of
    surrounding punctuation so "no," still counts as the negator "no". An
    apostrophe inside a word is kept, so "don't" still reads as itself.
    """
    clause = re.split(r"[,.;:!?\n]", text[:start])[-1]
    before = [word.strip(_WORD_EDGE) for word in clause.split()]
    return any(word in NEGATORS for word in before[-NEGATION_WINDOW:])


def _inside(spans: List[Tuple[int, int]], start: int) -> bool:
    """Whether a match starts inside one of the suppressed spans."""
    return any(s <= start < e for s, e in spans)


def match_explicit_wish(text: str) -> Optional[str]:
    """Return the mode of the earliest directive wish in the text, if any.

    Every pattern is tried at every position and a negated match is skipped,
    so "don't repair this file" commands nothing. A match inside a take-away
    span is skipped too, so "remove the audio from this video" commands no
    audio wish and the file decides. The earliest match wins and table order
    breaks a tie, the way the first of two spoken wishes wins.
    """
    taken = [(m.start(), m.end()) for m in TAKE_AWAY_RE.finditer(text)]
    best: Optional[Tuple[int, str]] = None
    for mode, patterns in EXPLICIT_WISHES.items():
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                if _negated(text, match.start()) or _inside(taken, match.start()):
                    continue
                if best is None or match.start() < best[0]:
                    best = (match.start(), mode)
    return best[1] if best else None


def score_modes(text: str) -> Dict[str, float]:
    """Word-boundary signal scores per mode. Never substring, never negated."""
    spans = [(m.start(), m.end()) for m in TAKE_AWAY_RE.finditer(text)]
    spans += [(m.start(), m.end()) for m in RELATION_RE.finditer(text)]
    scores: Dict[str, float] = {mode: 0.0 for mode in MODE_SIGNALS}
    for mode, signals in MODE_SIGNALS.items():
        for pattern, weight in signals:
            # A pattern scores once when any of its matches is neither
            # negated nor inside a suppressed span, so a repeated word
            # cannot stack its weight.
            if any(not _negated(text, m.start()) and not _inside(spans, m.start())
                   for m in re.finditer(pattern, text)):
                scores[mode] += weight
    return scores


def detect_mode(text: str) -> Tuple[str, str]:
    """Resolve one primary mode and how it was found.

    A directive wish said in so many words wins outright. Otherwise the
    highest word-boundary score wins with table order breaking a tie. A
    request with neither falls back to INTERACTIVE so the router asks one
    question in plain words instead of guessing. Two wishes that pull
    against each other never produce a question about modes: the earliest
    wish or the highest score takes the normal default.
    """
    normalized = normalize_text(text or "").lower()
    wish = match_explicit_wish(normalized)
    if wish:
        return wish, "explicit"
    scores = score_modes(normalized)
    best = max(scores, key=lambda mode: scores[mode])
    if scores[best] > 0:
        return best, "semantic"
    return "INTERACTIVE", "fallback"


def resources_for(mode: str) -> List[str]:
    """Return the resource list for a mode, guarded against the live inventory."""
    inventory = discover_resource_inventory()
    return guard_resources(list(ALWAYS) + RESOURCE_MAP.get(mode, []), inventory)


# ───────────────────────────────────────────────────────────────
# 5. ROUTE RESOLUTION + SCHEMA VALIDATION
# ───────────────────────────────────────────────────────────────

def route_request(text: str) -> Dict[str, Any]:
    """Return the route object for a request text."""
    mode, source = detect_mode(text)
    return {
        "mode": mode,
        "tool": TOOL_MAP[mode],
        "fallback": FALLBACK_MAP[mode],
        "source": source,
        "needs_disambiguation": mode == "INTERACTIVE",
        "resources": resources_for(mode),
    }


def validate_route_object(obj: Dict[str, Any]) -> List[str]:
    """Reject unknown or duplicate fields and invalid enum values.

    Returns a list of violations (empty when the object is schema-valid).
    """
    errors: List[str] = []
    if not isinstance(obj, dict):
        return ["route object is not a dict"]
    if list(obj.keys()) != ROUTE_FIELDS:
        missing = [f for f in ROUTE_FIELDS if f not in obj]
        extra = [k for k in obj if k not in ROUTE_FIELDS]
        if missing:
            errors.append(f"missing fields: {missing}")
        if extra:
            errors.append(f"unknown fields: {extra}")
    if obj.get("mode") not in MODE_VALUES:
        errors.append(f"bad mode: {obj.get('mode')}")
    if obj.get("tool") not in TOOL_VALUES:
        errors.append(f"bad tool: {obj.get('tool')}")
    if obj.get("source") not in SOURCE_VALUES:
        errors.append(f"bad source: {obj.get('source')}")
    if obj.get("fallback") not in FALLBACK_VALUES:
        errors.append(f"bad fallback: {obj.get('fallback')}")
    if not isinstance(obj.get("needs_disambiguation"), bool):
        errors.append("needs_disambiguation must be a bool")
    if not isinstance(obj.get("resources"), list):
        errors.append("resources must be a list")
    return errors


# ───────────────────────────────────────────────────────────────
# 6. FIXTURE RUNNER
# ───────────────────────────────────────────────────────────────

def load_fixtures(path: str) -> List[Dict[str, Any]]:
    """Return the fixture list read from a JSON manifest."""
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _check_duplicate_json_keys(path: str) -> List[str]:
    """Reject duplicate keys inside any single JSON object in the fixture file.

    json.load silently keeps the last duplicate, which would let a typo'd
    override pass; scan per object so the manifest cannot drift silently.
    """
    def _pairs(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        """Build one JSON object from its key-value pairs, refusing a repeated key."""
        seen = {}
        for k, v in pairs:
            if k in seen:
                raise ValueError(f"duplicate key {k!r} in object")
            seen[k] = v
        return seen

    errors = []
    with open(path, "r", encoding="utf-8") as fh:
        raw = fh.read()
    try:
        json.loads(raw, object_pairs_hook=_pairs)
    except ValueError as exc:
        errors.append(str(exc))
    return errors


def run_fixtures(fixtures: List[Dict[str, Any]], source_path: Optional[str] = None) -> Tuple[int, List[str]]:
    """Run every fixture and return the failure count and one line per failure.

    Args:
        fixtures: Each fixture's input text and its expected route fields.
        source_path: Fixture manifest path, scanned for duplicate keys when given.
    """
    failures: List[str] = []
    if source_path:
        failures.extend(_check_duplicate_json_keys(source_path))
    for idx, fx in enumerate(fixtures, start=1):
        inp = fx["input"]
        expect = fx["expect"]
        unknown = [k for k in expect if k not in ROUTE_FIELDS]
        if unknown:
            failures.append(f"fixture {idx} unknown expect fields: {unknown}")
        actual = route_request(inp)
        schema_errors = validate_route_object(actual)
        if schema_errors:
            failures.append(f"fixture {idx} schema: {schema_errors}")
            continue
        for field in ROUTE_FIELDS:
            if field not in expect:
                continue
            if actual.get(field) != expect[field]:
                failures.append(
                    f"fixture {idx} field {field}: expected {expect[field]!r}, got {actual.get(field)!r}"
                )
    return len(failures), failures

# ───────────────────────────────────────────────────────────────
# 7. ENTRY POINT
# ───────────────────────────────────────────────────────────────


def main(argv: List[str]) -> int:
    """Inspect one request, self-check, or run a fixtures file and return the exit status."""
    if len(argv) != 2:
        print("usage: route_contract.py <request-or-fixtures.json | --self-check>")
        return 2
    arg = argv[1]
    if arg == "--self-check":
        sample = route_request("optimize this file")
        errs = validate_route_object(sample)
        print(json.dumps(sample, indent=2, ensure_ascii=False))
        return 0 if not errs else 1
    # A path to a fixtures file runs the gate; anything else is a single request
    # to inspect. Branch on the filesystem so a request string never falls into
    # the fixture loader (open() would raise instead of routing).
    if not Path(arg).is_file():
        obj = route_request(arg)
        errs = validate_route_object(obj)
        print(json.dumps(obj, indent=2, ensure_ascii=False))
        if errs:
            print("SCHEMA ERRORS:", errs, file=sys.stderr)
            return 1
        return 0
    try:
        fixtures = load_fixtures(arg)
    except json.JSONDecodeError as exc:
        print(f"invalid fixtures JSON: {exc}", file=sys.stderr)
        return 2
    count, failures = run_fixtures(fixtures, arg)
    if failures:
        print(f"FAILED {count}/{len(fixtures)}")
        for f in failures:
            print(" -", f)
        return 1
    print(f"PASSED {len(fixtures)}/{len(fixtures)} fixtures")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
