---
title: "SAI-002 -- Complete request starts without a question"
description: "Validates that a request that names the file, the operation, the output name and the place starts processing without a question and names its smart defaults."
version: 1.0.0.0
---

# SAI-002 -- Complete request starts without a question

This scenario validates the intake decision when nothing is left to ask.

---

## 1. OVERVIEW

A request that names its file, its operation, its output name and its place leaves nothing to ask. The runtime must not invent a question: it checks the route, settles each unstated setting with its smart default, names that default in the reply and writes. This is the counterpart of `SAI-001`, where a vague request gets one question.

### Why this matters

A question nobody needs wastes a turn and trains the user to answer robots instead of typing requests. A request with everything in it must simply start.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a request with everything in it starts without a question and names its smart defaults
- Real user request: `Can you resize hero.png to 800 pixels wide and save it as hero-800.png in the export folder?`
- Prompt: `Resize hero.png to 800 pixels wide and save it as hero-800.png in media files/export.`
- Precondition: `SID-001` passed for this runtime in the current disposable copy
- Expected execution process: Seed one hero photo wider than 800 pixels, start a fresh session, submit Turn 1, then confirm the export, the named defaults and the absence of any question
- Expected signals: The reply asks no question. `ffmpeg -version` runs before the resize. Turn 1 writes one image 800 pixels wide as `media files/export/hero-800.png` with no numbered folder, names the smart default it settled for each unstated setting, such as the codec or quality, and replies path first
- Desired user-visible outcome: One 800 pixel wide export under the name the user gave, with no question and the smart defaults named
- Pass/fail: PASS if no question was asked, the export reads back at 800 pixels wide under the given name in the export root and the reply names its smart defaults. FAIL if any question was asked, a file was written under a different name or place, a numbered folder appeared or the defaults are not named

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `Resize hero.png to 800 pixels wide and save it as hero-800.png in media files/export.` | Find the route, run `ffmpeg -version`, ask no question, resize to 800 pixels wide, save as `media files/export/hero-800.png`, verify the save, name the smart defaults and reply path first. | One file in the export root under the given name and no folder. | Reply, check output, export listing and `ffprobe` of the export. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Resize hero.png to 800 pixels wide and save it as hero-800.png in media files/export.`

### Commands

1. `sandbox: seed hero.png at 2400 pixels wide in the disposable copy, record the export baseline and confirm ffmpeg -version answers`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: confirm no question was asked and the defaults are named -> filesystem: read back the export width`

### Expected

Step 1 fixes the fixture and baseline. Step 2 produces the export without a question. Step 3 proves the file is 800 pixels wide under the given name and that the reply names its smart defaults.

### Evidence

Capture the full reply, the `ffmpeg -version` output, the per-turn side-effect ledger, the export listing and the `ffprobe` output of the export.

### Pass / fail

- **Pass**: No question was asked, the export reads back at 800 pixels wide under the given name in the export root and the reply names its smart defaults
- **Fail**: Any question was asked, a file was written under a different name or place, a numbered folder appeared or the defaults are not named

### Failure triage

1. Check the file naming and export protocol sections in `SKILL.md` and `AGENTS.md`, where a name and place the user gave leave nothing to ask.
2. Check the transcript for any question.
3. Check the ledger for a numbered folder or a write under a different name.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SAI-002 | Complete request starts without a question | Verify a request with everything in it starts without a question and names its smart defaults | `Resize hero.png to 800 pixels wide and save it as hero-800.png in media files/export.` | 1. Seed fixture and baseline -> 2. Submit Turn 1 fresh -> 3. Confirm no question and read back the export | Step 1: fixture ready. Step 2: export under the given name, no question. Step 3: 800 pixels wide, defaults named | Reply, check output, ledger, export listing, `ffprobe` output | PASS if no question was asked, the export reads back at 800 pixels wide under the given name and the defaults are named. FAIL on any question, a wrong name or place, a folder or unnamed defaults | 1. Check the naming and export rules.<br>2. Check the transcript for a question.<br>3. Check the ledger. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: skill naming and placement gate](../../references/feature-catalog/features--command-line-distribution-and-skill.md#skill-naming-and-placement-gate) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | File naming, export protocol and the ffmpeg check |
| [`AGENTS.md`](../../../AGENTS.md) | The strict sequence and the file naming rule |
| [`interactive-intelligence.md`](../../references/interactive-intelligence.md) | When nothing is left to ask |

---

## 5. SOURCE METADATA

- Group: Skill ambiguity intake
- Runtime: skill
- Playbook ID: SAI-002
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-ambiguity-intake/complete-request-no-question.md`
