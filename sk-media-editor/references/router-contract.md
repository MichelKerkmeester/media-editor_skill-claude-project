---
title: "Media Editor - Router Contract"
description: "The Smart Router as running Python: plain-word wish patterns, word-boundary signal scoring with negation, one primary mode, the tool group and local fallback each mode binds, the route check and guarded resource loading, expressed as the exact algorithm benchmark/router/route_contract.py is checked against. SKILL.md carries the prose summary this file backs. ON_DEMAND for a reader who needs the precise behavior rather than the rule."
contextType: implementation
importance_tier: normal
trigger_phrases:
  - "router contract"
  - "smart router pseudocode"
  - "exact routing algorithm"
  - "media editor routing code"
  - "route_contract.py"
version: 0.8.0.0
---

# Media Editor - Router Contract

The Smart Router expressed as running Python, one level below the prose routing rules in `SKILL.md` Section 2.

**Loading Condition:** ON-DEMAND
**Purpose:** Provides the exact router algorithm, the plain-word wish patterns, the signal scoring, the tool binding, the route check and resource loading, for a reader who needs the precise behavior rather than the summarized rule
**Scope:** Wish detection, signal scoring with negation, the tool group and local fallback per mode, the route check in its fixed order, the disambiguation checklist and guarded resource loading
**Output Path:** None. This file decides which resources a request loads and which route runs it, and writes no artifact
**Loads With:** nothing. It is read alone, one level below the prose routing rules in `SKILL.md` Section 2, when a request needs the exact algorithm rather than the rule
**Routed By:** nothing automatic. A reader opens it deliberately, and `benchmark/router/differential.py` extracts its Python fence on every gate run to prove `benchmark/router/route_contract.py` never drifts from it
**Hands Off To:** nothing. It is the leaf authority that `SKILL.md` Section 2 summarizes, and the resource map inside it names the reference each mode loads

---

## 1. OVERVIEW

### Purpose

This is the algorithm the routing prose in `SKILL.md` summarizes, and the exact source `benchmark/router/differential.py` executes to prove `benchmark/router/route_contract.py` never drifts from it. The Claude Project kernel ends with the same code minus its comments, under `## 8. ROUTER CODE`.

The router reads the request in plain words, in English or Dutch. A wish said in so many words wins outright. Otherwise the words and file names in the request score their mode and the highest score wins. A request with neither asks one question in plain words instead of guessing.

### Host calls

The code calls four names it does not define, because each one is an action of the host rather than a routing decision:

- `load(path)` reads a resource. In a Claude Project it means consulting the uploaded Knowledge document with the matching name
- `media_cli_available()` is true when `media-editor health` answers in the Bash tool. A Claude Project has no Bash tool, so there it is always false
- `media_tools_connected()` is true when the Media Editor extension's tools are listed and `media_health` answers. The skill never connects them, so there it is always false
- `verify_ffmpeg()` is true when `ffmpeg -version` answers on the path. A Claude Project cannot run it, so there it is always false

Each surface therefore sees one tool route. The skill runs the `media-editor` command, then ffmpeg, then advice. A Project runs the connected extension, then advice.

---

## 2. ROUTER ALGORITHM

### Smart Router Pseudocode

```python
import re
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent
RESOURCE_BASES = (SKILL_ROOT / "references", SKILL_ROOT / "assets")

# Old shortcuts typed out of habit lose their meaning here. The two patterns
# below only rewrite the text, they never select a mode.
_DOLLAR_WORD_RE = re.compile(r"\$([A-Za-z]{2,})")
_DOLLAR_LETTER_RE = re.compile(r"\$[A-Za-z](?![A-Za-z])")

# A wish said in so many words wins outright. Each pattern is a verb phrase
# that commands the ability, matched on word boundaries with its common
# inflections and Dutch forms. The earliest match in the text wins and table
# order breaks a tie, the way the first of two spoken wishes wins. A pattern
# never fires on a word that only describes the subject, because each one
# asks for the verb plus its object rather than a bare noun. The result
# decides: a gif, frame, thumbnail or screenshot out of a video is an image
# wish, with or without an article. "fix" commands a repair only without a
# property after it: fixing the colors or the volume is an edit of the
# file's own type, so the lookahead skips those matches.
EXPLICIT_WISHES = {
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
# is named. Patterns carry their own word boundaries and common inflections,
# so `photo` never matches inside `photography` and `mov` never matches
# inside `move`. File extensions are the strongest signal a user gives, so
# they score like a format word. Generic words such as "file", "media",
# "make" and "convert" carry no entry here and can never outvote a specific
# wish. Repair words score on problem statements and bare condition words,
# never on a directive, because the wish patterns above own those. The short
# forms people type count as their medium: vid, pic, img.
MODE_SIGNALS = {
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

# A signal word preceded by one of these within three words does not count,
# so "no audio please", "this is not a quick one" and "geen haast" switch
# nothing on. The negator counts only inside its own clause: a comma, full
# stop, semicolon, colon or line break ends it, so "no problem, repair this
# file" is a repair and "no rush" negates nothing that follows.
NEGATORS = (
    "not", "no", "never", "without", "don't", "dont", "doesn't", "didn't",
    "can't", "cannot", "niet", "geen", "zonder",
)
NEGATION_WINDOW = 3
_WORD_EDGE = ".,!?;:'\"()[]{}"

RESOURCE_MAP = {
    "IMAGE": ["references/image-operations.md"],
    "VIDEO": ["references/video-and-audio-operations.md"],
    "AUDIO": ["references/video-and-audio-operations.md"],
    "HLS": ["assets/hls-video-conversion.md"],
    "REPAIR": ["references/interactive-intelligence.md"],
    "INTERACTIVE": ["references/interactive-intelligence.md"],
}

# The tool group each mode calls when the Media Editor tools are available, and
# the local tool it falls back to when they are not. Audio also reaches
# media_remove_silence, which sits outside the audio_* names. Interactive binds
# neither until its one question names the media type.
TOOL_MAP = {
    "IMAGE": "image_*",
    "VIDEO": "video_*",
    "AUDIO": "audio_*",
    "HLS": "video_hls_ladder",
    "REPAIR": "media_probe then media_repair",
    "INTERACTIVE": "auto",
}
FALLBACK_MAP = {
    "IMAGE": "ffmpeg",
    "VIDEO": "ffmpeg",
    "AUDIO": "ffmpeg",
    "HLS": "ffmpeg",
    "REPAIR": "ffprobe then ffmpeg",
    "INTERACTIVE": None,
}

ALWAYS = ["references/media-framework.md"]

# The one question an unmatched request gets offers the abilities in plain
# words and never asks the user to pick a mode by name or to type a command.
UNKNOWN_FALLBACK_CHECKLIST = [
    "Ask what the user wants done with the file in plain words, offering choices such as make it smaller, cut the start, extract the sound, make it streamable or fix it",
    "Confirm the file location, format and approximate size",
    "Confirm the processing goal and use case",
    "Ask one comprehensive question, then wait",
]

def _guard_in_skill(relative_path: str) -> str:
    # .absolute() (not .resolve()) keeps a linked leaf lexical, so a link that
    # sits inside SKILL_ROOT is judged by where it sits, not where it points.
    resolved = (SKILL_ROOT / relative_path).absolute()
    resolved.relative_to(SKILL_ROOT.absolute())
    if resolved.suffix.lower() != ".md":
        raise ValueError(f"Only markdown resources are routable: {relative_path}")
    return resolved.relative_to(SKILL_ROOT.absolute()).as_posix()

def discover_markdown_resources() -> set:
    docs = []
    for base in RESOURCE_BASES:
        if base.exists():
            docs.extend(path for path in base.rglob("*.md") if path.is_file())
    return {doc.relative_to(SKILL_ROOT).as_posix() for doc in docs}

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
    # Only the match's own clause counts: a comma, full stop, semicolon,
    # colon or line break ends the negator's reach, so "no problem, repair
    # this file" is a repair. The words before the match are stripped of
    # surrounding punctuation so "no," still counts as the negator "no". An
    # apostrophe inside a word is kept, so "don't" still reads as itself.
    clause = re.split(r"[,.;:!?\n]", text[:start])[-1]
    before = [word.strip(_WORD_EDGE) for word in clause.split()]
    return any(word in NEGATORS for word in before[-NEGATION_WINDOW:])

def _inside(spans, start: int) -> bool:
    # Whether a match starts inside one of the suppressed spans.
    return any(s <= start < e for s, e in spans)

def match_explicit_wish(text: str):
    # Every pattern is tried at every position and a negated match is skipped,
    # so "don't repair this file" commands nothing. A match inside a take-away
    # span is skipped too, so "remove the audio from this video" commands no
    # audio wish and the file decides. The earliest match wins and table order
    # breaks a tie, the way the first of two spoken wishes wins.
    taken = [(m.start(), m.end()) for m in TAKE_AWAY_RE.finditer(text)]
    best = None
    for mode, patterns in EXPLICIT_WISHES.items():
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                if _negated(text, match.start()) or _inside(taken, match.start()):
                    continue
                if best is None or match.start() < best[0]:
                    best = (match.start(), mode)
    return best[1] if best else None

def score_modes(text: str) -> dict:
    # Word boundaries only, never substrings. A pattern scores once when any of
    # its matches is neither negated nor inside a suppressed span, so a
    # repeated word cannot stack its weight.
    spans = [(m.start(), m.end()) for m in TAKE_AWAY_RE.finditer(text)]
    spans += [(m.start(), m.end()) for m in RELATION_RE.finditer(text)]
    scores = {mode: 0.0 for mode in MODE_SIGNALS}
    for mode, signals in MODE_SIGNALS.items():
        for pattern, weight in signals:
            if any(not _negated(text, m.start()) and not _inside(spans, m.start())
                   for m in re.finditer(pattern, text)):
                scores[mode] += weight
    return scores

def detect_intent(text: str):
    # A directive wish said in so many words wins outright. Otherwise the
    # highest word-boundary score wins with table order breaking a tie. A
    # request with neither asks one question in plain words instead of
    # guessing. Two wishes that pull against each other never produce a
    # question about modes: the earliest wish or the highest score takes the
    # normal default and the reply names it.
    normalized = normalize_text(text or "").lower()
    wish = match_explicit_wish(normalized)
    if wish:
        return wish, "explicit"
    scores = score_modes(normalized)
    best = max(scores, key=scores.get)
    if scores[best] > 0:
        return best, "semantic"
    return "INTERACTIVE", "fallback"

def choose_route() -> str:
    # The first available route wins. The cli route runs the mode's tool group
    # through the media-editor command, the tools route runs it through the
    # connected extension, the ffmpeg route runs its fallback, and advice runs
    # nothing and says so, so a missing tool never turns into a claimed result.
    if media_cli_available():  # `media-editor health` answers
        return "cli"
    if media_tools_connected():  # media_health is listed and answers
        return "tools"
    if verify_ffmpeg():  # `ffmpeg -version` answers
        return "ffmpeg"
    return "advice"

def route_media_editor_resources(user_request: str) -> dict:
    inventory = discover_markdown_resources()
    loaded = []
    seen = set()

    def load_if_available(relative_path: str):
        guarded = _guard_in_skill(relative_path)
        if guarded in inventory and guarded not in seen:
            load(guarded)
            loaded.append(guarded)
            seen.add(guarded)

    for reference in ALWAYS:
        load_if_available(reference)

    intent, source = detect_intent(user_request)
    for reference in RESOURCE_MAP[intent]:
        load_if_available(reference)

    result = {"intent": intent, "route": choose_route(), "tool": TOOL_MAP[intent],
              "fallback": FALLBACK_MAP[intent], "source": source,
              "needs_disambiguation": intent == "INTERACTIVE", "resources": loaded}
    if result["needs_disambiguation"]:
        result["disambiguation_checklist"] = UNKNOWN_FALLBACK_CHECKLIST
    return result
```
