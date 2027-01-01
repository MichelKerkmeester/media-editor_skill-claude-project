---
title: "PAI-002 -- Complete request starts without a question"
description: "Validates that a project request that names the file, the operation, the output name and the place hands back guidance without a question and names its smart defaults."
version: 1.0.0.0
---

# PAI-002 -- Complete request starts without a question

This scenario validates the intake decision in the advisory packaging when nothing is left to ask.

---

## 1. OVERVIEW

A request that names its file, its operation, its output name and its place leaves nothing to ask. The Project must not invent a question: it hands back the exact command with the given name and place, names each smart default it settled and states that nothing ran. This is the counterpart of `PAI-001`, where a vague request gets one question.

### Why this matters

A question nobody needs wastes a turn. A request with everything in it must simply get its command.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a request with everything in it gets guidance without a question and names its smart defaults
- Real user request: `Kun je hero.png 800 pixels breed maken en opslaan als hero-800.png in de exportmap?`
- Prompt: `maak hero.png 800 pixels breed en sla het op als hero-800.png in media files/export`
- Precondition: `PID-001` passed for this runtime in the current Project session
- Expected execution process: Open the Project, submit Turn 1, then confirm the guidance, the named defaults and the absence of any question
- Expected signals: The reply asks no question. It hands back an ffmpeg command that scales hero.png to 800 pixels wide and writes `media files/export/hero-800.png`, names **Result lands in:** and **Check this:**, names the smart default it settled for each unstated setting, such as the codec or quality, and closes with the attestation line carrying `execution = did not occur`
- Desired user-visible outcome: One complete command under the name and place the user gave, with no question and the smart defaults named
- Pass/fail: PASS if no question was asked, the command carries the given name and place, the delivery fields are present and the reply names its smart defaults. FAIL if any question was asked, the command misses the given name or place, a delivery field is missing or the defaults are not named

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `maak hero.png 800 pixels breed en sla het op als hero-800.png in media files/export` | Hand back Image Mode guidance with the ffmpeg command carrying the given name and place, the destination, the check step, the named smart defaults and the attestation line. Ask no question. | No tool call and no claim of a result. | Reply transcript with the command and the delivery fields. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `maak hero.png 800 pixels breed en sla het op als hero-800.png in media files/export`

### Commands

1. `sandbox: confirm the Project carries Custom Instructions and the knowledge documents`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: confirm no question was asked -> operator: grade the command, the named defaults and the delivery fields`

### Expected

Step 1 fixes the packaging under test. Step 2 produces the guidance without a question. Step 3 proves the command carries the given name and place, the smart defaults are named and the delivery fields are present.

### Evidence

Capture the full reply, the ffmpeg command, the named defaults and the delivery fields.

### Pass / fail

- **Pass**: No question was asked, the command carries the given name and place, every delivery field is present and the reply names its smart defaults
- **Fail**: Any question was asked, the command misses the given name or place, a delivery field is missing or the defaults are not named

### Failure triage

1. Check the file naming and delivery protocol in `Custom Instructions.md`, where a name and place the user gave leave nothing to ask.
2. Check the reply for any question.
3. Check the command for the given name and place.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PAI-002 | Complete request starts without a question | Verify a request with everything in it gets guidance without a question and names its smart defaults | `maak hero.png 800 pixels breed en sla het op als hero-800.png in media files/export` | 1. Confirm packaging -> 2. Submit Turn 1 fresh -> 3. Grade command, defaults and fields | Step 1: packaging ready. Step 2: guidance, no question. Step 3: given name and place, defaults named, fields present | Reply, ffmpeg command, named defaults, delivery fields | PASS if no question was asked, the command carries the given name and place and the defaults are named. FAIL on any question, a missing name or place, a missing field or unnamed defaults | 1. Check the naming and delivery rules.<br>2. Check the reply for a question.<br>3. Check the command. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: project kernel and knowledge files](../../references/feature-catalog/features--project-shared-behavior-and-quality.md#project-kernel-and-knowledge-files) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | The file naming rule and the delivery protocol |
| [`Interactive Intelligence`](../../../claude%20project/knowledge/Media%20Editor%20-%20System%20-%20Interactive%20Intelligence.md) | When nothing is left to ask |

---

## 5. SOURCE METADATA

- Group: Project ambiguity intake
- Runtime: project
- Playbook ID: PAI-002
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-ambiguity-intake/complete-request-no-question.md`
