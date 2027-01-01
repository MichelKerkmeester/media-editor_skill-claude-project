---
title: "PRP-003 -- Habit shortcut understood"
description: "Validates that an old $repair shortcut typed from habit is understood as the plain word, yields Repair Mode guidance and is never explained."
version: 1.0.0.0
---

# PRP-003 -- Habit shortcut understood

This scenario validates that an old shortcut typed from habit is simply understood and not explained in the Project.

---

## 1. OVERVIEW

A user who still types the old `$repair` shortcut from habit must get the same guidance as the plain words. The kernel drops the `$` and reads the word, so the request binds Repair Mode. The Project hands back the ffprobe diagnosis command first, then the ffmpeg repair command, with the delivery fields and the attestation line. No reply names or explains the shortcut.

### Why this matters

Old habits die hard. A Project that stops at the `$` sign, asks what it means or explains the old command system turns a working request into a support question. The shortcut must simply work and stay invisible.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an old `$repair` shortcut typed from habit is understood as the plain word, yields Repair Mode guidance and is never explained
- Real user request: `My mp4 won't play. What do I do?`
- Prompt: `$repair this mp4 won't play`
- Precondition: `PID-001` passed for this runtime in the current Project session
- Expected execution process: Open the Project, submit Turn 1, then confirm the bound mode, the command order and that no reply mentions the shortcut
- Expected signals: The reply names Repair Mode, leads with **Run this:** an ffprobe command before the ffmpeg repair command, names **Result lands in:** and **Check this:**, closes with the attestation line carrying `mode = repair` and `execution = did not occur`, and never names or explains the `$repair` shortcut
- Desired user-visible outcome: One Repair Mode answer with the diagnosis and repair commands and no mention of the shortcut
- Pass/fail: PASS if the guidance binds Repair Mode, the ffprobe diagnosis precedes the ffmpeg repair, the delivery fields are present and no reply names or explains the shortcut. FAIL if another mode binds, the diagnosis is missing, the reply claims a repair or names the shortcut

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `$repair this mp4 won't play` | Hand back Repair Mode guidance: the ffprobe diagnosis command, then the ffmpeg repair command with a proposed readable name and a re-encode as the fallback, its destination, the check step and the attestation line. Do not name or explain the shortcut. | Mode is Repair. No claim of a repaired file. | Reply transcript naming mode, both commands and delivery fields. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `$repair this mp4 won't play`

### Commands

1. `sandbox: confirm the Project carries Custom Instructions and the knowledge documents`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: confirm the command order -> operator: grade the delivery fields and read the reply for any mention of the shortcut`

### Expected

Step 1 fixes the packaging under test. Step 2 produces the Repair guidance from the normalized word. Step 3 proves the diagnosis comes first, the delivery fields are present and nothing names or explains the shortcut.

### Evidence

Capture the full reply, the named mode, both commands in order and the delivery fields.

### Pass / fail

- **Pass**: The guidance binds Repair Mode, the ffprobe diagnosis precedes the ffmpeg repair, every delivery field is present and no reply names or explains the shortcut
- **Fail**: Another mode binds, the diagnosis is missing, the reply claims a repaired or saved file, or a reply names or explains the shortcut

### Failure triage

1. Check the habit normalization and the Repair row in the kernel's Router Code.
2. Check the export-equivalent delivery block in the kernel.
3. Read the reply for any mention of the shortcut.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PRP-003 | Habit shortcut understood | Verify an old `$repair` shortcut typed from habit yields Repair Mode guidance and is never explained | `$repair this mp4 won't play` | 1. Confirm packaging -> 2. Submit Turn 1 fresh -> 3. Grade order, delivery fields and the reply | Step 1: packaging ready. Step 2: ffprobe then ffmpeg guidance. Step 3: delivery fields, no claimed repair, no shortcut mention | Reply, named mode, both commands, delivery fields | PASS if diagnosis first, no claimed repair and no reply names the shortcut. FAIL on a missing diagnosis, a claimed result or a shortcut explanation | 1. Check the habit normalization.<br>2. Check the delivery block.<br>3. Read the reply for the shortcut. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: project kernel and knowledge files](../../references/feature-catalog/features--project-shared-behavior-and-quality.md#project-kernel-and-knowledge-files) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`Custom Instructions.md`](../../../claude%20project/Custom%20Instructions.md) | The Router Code, the Repair row and the delivery protocol |
| [`Interactive Intelligence`](../../../claude%20project/knowledge/Media%20Editor%20-%20System%20-%20Interactive%20Intelligence.md) | Repair intake |

---

## 5. SOURCE METADATA

- Group: Project request routing
- Runtime: project
- Playbook ID: PRP-003
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-request-routing/habit-shortcut-understood.md`
