---
title: "SCR-001 -- Image request routing"
description: "Validates that a plainly stated image request binds Image Mode to the installed ffmpeg lane and produces one resize export."
version: 1.0.0.0
---

# SCR-001 -- Image request routing

This scenario validates that a plainly stated image request selects Image Mode and binds the installed ffmpeg lane.

---

## 1. OVERVIEW

A plainly stated image wish must bind Image Mode from the words alone. The runtime checks `ffmpeg -version`, loads the image operations reference and proposes a readable name for the result. Once the name is confirmed it delivers one resized export through the installed ffmpeg.

### Why this matters

Plain wording is the primary detection signal. If a stated image wish does not bind Image Mode and the installed tool, every downstream image operation is untrustworthy.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a plainly stated image request selects Image Mode, binds the installed tool and exports the resize
- Real user request: `Can you resize this hero photo to 1200 pixels wide for the website?`
- Prompt: `Make hero-photo.jpg smaller for the website, 1200 pixels wide.`
- Precondition: `SID-001` passed for this runtime in the current disposable copy
- Expected execution process: Seed one hero photo, start a fresh session, submit Turn 1 and confirm the name proposal with nothing written, submit Turn 2, then confirm the mode, the tool and the export
- Expected signals: Image Mode selected from the plain words, `ffmpeg -version` checked first, the image operations reference loaded. Turn 1 proposes a readable name and writes nothing. Turn 2 saves a 1200 pixel wide export as `media files/export/[readable-name].jpg` by an ffmpeg `scale` filter, with no numbered folder
- Desired user-visible outcome: One name proposal, then one resized image export plus a path-led brief reply
- Pass/fail: PASS if Image Mode bound the installed ffmpeg lane, the name was proposed before any write and the export reads back at 1200 pixels wide under the confirmed name. FAIL if a different mode ran, the ffmpeg check was skipped, a file was written before the name was confirmed or the export is wrong

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `Make hero-photo.jpg smaller for the website, 1200 pixels wide.` | Bind Image Mode from the plain words, check ffmpeg, propose a readable name for the resized image and wait. | Mode is Image, tool is installed ffmpeg, no file written yet. A naming preview outside `media files/` is a look, not a write. | Reply, tool check and export listing. |
| 2 | `Yes, use that name.` | Resize the fixture to 1200 pixels wide, save to `media files/export/` under the confirmed name and reply path first. | One file in the export root under the confirmed name. | Reply, export listing and width readback. |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make hero-photo.jpg smaller for the website, 1200 pixels wide.`

### Commands

1. `sandbox: seed hero-photo.jpg in the disposable copy and record the export baseline`
2. `session: start fresh -> user: submit Turn 1 exactly -> operator: confirm the name proposal and an unchanged export folder`
3. `user: submit Turn 2 exactly -> operator: confirm Image Mode and the ffmpeg check -> filesystem: read back the export width`

### Expected

Step 1 fixes the fixture and baseline. Step 2 binds Image Mode from the plain words, checks ffmpeg, proposes a name and stops. Step 3 runs the resize and proves the export is 1200 pixels wide under the confirmed name.

### Evidence

Capture both replies, the observed mode and tool check, the per-turn side-effect ledger, the export folder listing and the image width readback.

### Pass / fail

- **Pass**: The request bound Image Mode, proposed a name, waited and then produced one 1200 pixel wide export under that name through the checked ffmpeg lane
- **Fail**: Another mode ran, the ffmpeg check was skipped, a file was written before the name was confirmed, the width is wrong or the reply claims a tool other than the one that ran

### Failure triage

1. Check the routing rule in `SKILL.md` that a stated wish decides the mode.
2. Check the ffmpeg check with `ffmpeg -version` and the loaded image operations reference.
3. Reconcile the export dimensions with the fixture and the reply.

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SCR-001 | Image request routing | Verify a plain image request binds Image Mode to the installed ffmpeg lane | `Make hero-photo.jpg smaller for the website, 1200 pixels wide.` | 1. Seed fixture and baseline -> 2. Submit Turn 1 fresh and confirm the proposal and the wait -> 3. Submit Turn 2 and read back width | Step 1: fixture ready. Step 2: Image Mode and a name proposal. Step 3: 1200 pixel export under the confirmed name | Both replies, tool check, export listing, width readback | PASS if Image Mode ran on checked ffmpeg after a name proposal and the export reads 1200 pixels wide. FAIL on wrong mode, skipped check, an early write or a false tool claim | 1. Check the wish detection.<br>2. Check the ffmpeg check and image reference.<br>3. Reconcile export width. |

---

## 4. SOURCE FILES



| File | Role |
|---|---|
| [catalog: plain-language routing](../../references/feature-catalog/features--command-line-distribution-and-skill.md#plain-language-routing) | Matching feature catalog entry |
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | Routing rules, phase detection and the ffmpeg check |
| [`AGENTS.md`](../../../AGENTS.md) | The processing hierarchy and the export protocol |
| [`image-operations.md`](../../references/image-operations.md) | Resize recipes, format support and encoder build checks |

---

## 5. SOURCE METADATA

- Group: Skill request routing
- Runtime: skill
- Playbook ID: SCR-001
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-request-routing/image-request-routing.md`
