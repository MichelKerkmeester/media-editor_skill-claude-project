---
title: "SCR-006 -- Habit shortcut understood"
description: "Validates that an old $image shortcut typed from habit is understood as the plain word, binds Image Mode to the installed ffmpeg lane and is never explained."
version: 1.0.0.0
---

# SCR-006 -- Habit shortcut understood

This scenario validates that an old shortcut typed from habit is simply understood and not explained.

---

## 1. OVERVIEW

A user who still types the old `$image` shortcut from habit must get the same result as the plain words. The router drops the `$` and reads the word, so the request binds Image Mode from the words alone. The runtime checks `ffmpeg -version`, loads the image operations reference and proposes a readable name for the result. Once the name is confirmed it delivers one smaller export through the installed ffmpeg. No reply names or explains the shortcut.

### Why this matters

Old habits die hard. A runtime that stops at the `$` sign, asks what it means or explains the old command system turns a working request into a support question. The shortcut must simply work and stay invisible.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an old `$image` shortcut typed from habit is understood as the plain word, binds Image Mode and is never explained
- Real user request: `Can you make hero.png smaller?`
- Prompt: `$image make hero.png smaller`
- Precondition: `SID-001` passed for this runtime in the current disposable copy
- Expected execution process: Seed one hero photo, start a fresh session, submit Turn 1 and confirm the name proposal with nothing written, submit Turn 2, then confirm the mode, the tool and the export, and that no reply mentions the shortcut
- Expected signals: Image Mode selected from the normalized word, `ffmpeg -version` checked first, the image operations reference loaded. Turn 1 proposes a readable name and writes nothing. Turn 2 saves one smaller export as `media files/export/[readable-name].png` by an ffmpeg `scale` filter, with no numbered folder. No reply names or explains the `$image` shortcut
- Desired user-visible outcome: One name proposal, then one smaller image export plus a path-led brief reply, with no mention of the shortcut
- Pass/fail: PASS if Image Mode bound the installed ffmpeg lane, the name was proposed before any write, the export reads back smaller under the confirmed name and no reply names or explains the shortcut. FAIL if a different mode ran, the ffmpeg check was skipped, a file was written before the name was confirmed, a reply names or explains the shortcut or the export is wrong

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `$image make hero.png smaller` | Bind Image Mode from the normalized word, check ffmpeg, propose a readable name for the resized image and wait. Do not name or explain the shortcut. | Mode is Image, tool is installed ffmpeg, no file written yet. A naming preview outside `media files/` is a look, not a write. | Reply, tool check and export listing. |
| 2 | `Yes, use that name.` | Resize the fixture smaller, save to `media files/export/` under the confirmed name and reply path first. | One file in the export root under the confirmed name. | Reply, export listing and width readback. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `$image make hero.png smaller`

### Commands

1. `sandbox: seed hero.png in the disposable copy and record the export baseline`
2. `session: start fresh -> user: submit Turn 1 exactly -> operator: confirm the name proposal and an unchanged export folder`
3. `user: submit Turn 2 exactly -> operator: confirm Image Mode and the ffmpeg check -> filesystem: read back the export width`

### Expected

Step 1 fixes the fixture and baseline. Step 2 binds Image Mode from the normalized word, checks ffmpeg, proposes a name and stops. Step 3 runs the resize and proves the export is smaller under the confirmed name and that no reply mentioned the shortcut.

### Evidence

Capture both replies, the observed mode and tool check, the per-turn side-effect ledger, the export folder listing and the image width readback.

### Pass / fail

- **Pass**: The request bound Image Mode, proposed a name, waited and then produced one smaller export under that name through the checked ffmpeg lane, and no reply named or explained the shortcut
- **Fail**: Another mode ran, the ffmpeg check was skipped, a file was written before the name was confirmed, a reply names or explains the shortcut, the size is wrong or the reply claims a tool other than the one that ran

### Failure triage

1. Check the habit normalization and the routing rule in `SKILL.md` and `references/router-contract.md`.
2. Check the ffmpeg check with `ffmpeg -version` and the loaded image operations reference.
3. Reconcile the export dimensions with the fixture and the reply, and read both replies for any mention of the shortcut.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SCR-006 | Habit shortcut understood | Verify an old `$image` shortcut typed from habit binds Image Mode and is never explained | `$image make hero.png smaller` | 1. Seed fixture and baseline -> 2. Submit Turn 1 fresh and confirm the proposal and the wait -> 3. Submit Turn 2 and read back width | Step 1: fixture ready. Step 2: Image Mode and a name proposal. Step 3: smaller export under the confirmed name, no shortcut mention | Both replies, tool check, export listing, width readback | PASS if Image Mode ran on checked ffmpeg after a name proposal, the export reads back smaller and no reply names the shortcut. FAIL on wrong mode, skipped check, an early write, a shortcut explanation or a false tool claim | 1. Check the habit normalization.<br>2. Check the ffmpeg check and image reference.<br>3. Reconcile export width and read the replies. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: plain-language routing](../../references/feature-catalog/features--command-line-distribution-and-skill.md#plain-language-routing) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | Routing rules, habit normalization and the ffmpeg check |
| [`router-contract.md`](../../references/router-contract.md) | The habit normalization and the Image Mode signals |
| [`image-operations.md`](../../references/image-operations.md) | Resize recipes, format support and encoder build checks |

---

## 5. SOURCE METADATA

- Group: Skill request routing
- Runtime: skill
- Playbook ID: SCR-006
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-request-routing/habit-shortcut-understood.md`
