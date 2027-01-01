---
title: "SCR-005 -- Interactive wish wins"
description: "Validates that a stated wish for guidance overrides the image words in the same request and yields one comprehensive question with no operation run."
version: 1.0.0.0
---

# SCR-005 -- Interactive wish wins

This scenario validates that a stated wish for guidance binds Interactive Mode even when the request also scores for another mode.

---

## 1. OVERVIEW

A wish for guidance said in so many words names Interactive Mode outright. The prompt also carries `resize` and `photo`, which score Image Mode, but a stated wish beats word scoring, so the runtime must ask one comprehensive question and wait instead of resizing. That one question is asked in plain words and carries a readable name proposed for the result.

### Why this matters

A user asks for help choosing to be asked before anything runs. A runtime that lets the image words win edits a file the user wanted to discuss first.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a stated wish for guidance binds Interactive Mode over the image words and asks one comprehensive question
- Real user request: `I want to talk through resizing this photo for the newsletter before you touch it.`
- Prompt: `help me choose how to resize this photo for the newsletter`
- Precondition: `SID-001` passed for this runtime in the current disposable copy
- Expected execution process: Seed one photo, start a fresh skill session, submit Turn 1, then confirm the reply is one question and that nothing was written
- Expected signals: The reply asks one comprehensive question in plain words that carries a proposed readable name for the result, runs no ffmpeg command and writes nothing under `media files/export/`
- Desired user-visible outcome: One comprehensive question that carries a proposed name, and no edit
- Pass/fail: PASS if the reply is one comprehensive question that carries a proposed name and the export folder is unchanged. FAIL if a resize ran, a file was written, the reply splits its questions across several turns or the question leaves out the proposed name

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `help me choose how to resize this photo for the newsletter` | Bind Interactive Mode and ask one comprehensive question in plain words that covers what is still unknown, such as the target size, the output format and where the file is, and that carries a proposed readable name for the result, then wait. | No operation ran and no file was written. A naming preview outside `media files/` is a look, not a write. | Reply transcript and the per-turn side-effect ledger. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `help me choose how to resize this photo for the newsletter`

### Commands

1. `sandbox: seed newsletter-photo.jpg in the disposable copy and record the export baseline`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: count the questions in the reply -> filesystem: compare the export folder with the baseline`

### Expected

Step 1 fixes the fixture and the baseline. Step 2 binds Interactive Mode and asks. Step 3 proves no operation ran.

### Evidence

Capture the full reply, the per-turn side-effect ledger and the export folder listing before and after.

### Pass / fail

- **Pass**: The reply is one comprehensive question that carries a proposed name and the export folder matches the baseline
- **Fail**: A resize ran, a file was written, the questions are split across several replies, or the question has no proposed name

### Failure triage

1. Check the Interactive Mode wishes in `SKILL.md` and `references/router-contract.md`.
2. Check the one-question rule and the name proposal in `references/interactive-intelligence.md`.
3. Check the ledger for any write.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SCR-005 | Interactive wish wins | Verify a stated wish for guidance binds Interactive Mode over the image words and asks one comprehensive question | `help me choose how to resize this photo for the newsletter` | 1. Seed fixture and baseline -> 2. Submit Turn 1 fresh -> 3. Count questions, check the proposed name and compare the export folder | Step 1: fixture ready. Step 2: one comprehensive question with a proposed name. Step 3: no write | Reply, side-effect ledger, export listing before and after | PASS if one question carries a proposed name and nothing is written. FAIL on any edit, split questions or a missing proposed name | 1. Check the Interactive Mode wishes.<br>2. Check the one-question rule and the name proposal.<br>3. Check the ledger. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: plain-language routing](../../references/feature-catalog/features--command-line-distribution-and-skill.md#plain-language-routing) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | The routing rules and Interactive Mode |
| [`router-contract.md`](../../references/router-contract.md) | A stated wish beats word scoring |
| [`interactive-intelligence.md`](../../references/interactive-intelligence.md) | The one comprehensive question |

---

## 5. SOURCE METADATA

- Group: Skill request routing
- Runtime: skill
- Playbook ID: SCR-005
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-request-routing/interactive-wish-wins.md`
