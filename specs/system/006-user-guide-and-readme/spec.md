---
title: "Feature Specification: Media Editor user guide and README alignment"
description: "Media Editor's USER-GUIDE.md is rewritten in the house style, and its README takes the shared front-page parts of the Muesli and HolyArrs READMEs."
trigger_phrases:
  - "media editor user guide"
  - "media editor readme alignment"
importance_tier: "normal"
contextType: "documentation"
---
<!-- SPECKIT_TEMPLATE_SOURCE: spec-core | v2.4 -->
# Feature Specification: Media Editor user guide and README alignment

<!-- SPECKIT_LEVEL: 1 -->
---

<!-- ANCHOR:metadata -->
## 1. METADATA

| Field | Value |
|-------|-------|
| **Level** | 1 |
| **Priority** | P2 |
| **Status** | Complete |
| **Created** | 2026-12-02 |
| **Branch** | `main` of the folder's own repository, uncommitted |
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:problem -->
## 2. PROBLEM & PURPOSE

### Problem Statement
On 2026-12-02 the operator chose a user guide for every public repository, the README shared parts aligned and the existing guides aligned to the house style. This repository had a `USER-GUIDE.md` of 106 lines that covered only the Claude Desktop extension route. Its README opened on `## 1. 📝 SUMMARY`, had no nav line under the first heading and used bold lines for its FAQ questions and troubleshooting entries. Its router figures also disagreed with what `run_fixtures.sh` prints today.

### Purpose
Anyone who clones this repository finds a guide for what they do themselves: setup in each of the four ways to use it, everyday requests, checks, updating and troubleshooting. The README opens like the Muesli and HolyArrs front pages and states the figures its own check prints.
<!-- /ANCHOR:problem -->

<!-- ANCHOR:measured-behavior -->
### Measured Behavior
```text
$ wc -l USER-GUIDE.md   (before)
106 USER-GUIDE.md

$ grep -n '^## 1\.' README.md   (before)
11:## 1. 📝 SUMMARY

$ grep -c '^\*\*Q: ' README.md   (before)
8

$ bash benchmark/router/run_fixtures.sh   (before the README fix, as the tree stands)
PASSED 22/22 fixtures
PASSED 132/132 differential checks (22 inputs x 6 host states, 11 commands, 6 modes in parity)
```
The README said 110 checks over 5 host states. The fixtures file lists a sixth state, `cli without ffmpeg`.
<!-- /ANCHOR:measured-behavior -->

---

<!-- ANCHOR:scope -->
## 3. SCOPE

### In Scope
- Rework `USER-GUIDE.md` in the house style of the HolyArrs, Muesli and Prompt Improver guides, keeping every fact it had and adding only facts from this repository's own files.
- Rename the first README section to OVERVIEW and add a nav line under it.
- Turn the FAQ questions and troubleshooting entries into `###` headings.
- Correct the router figures, the host-state list and the Knowledge file count to what the repository prints today.
- Update the two descriptions of the guide in the README tree and Related Documents.
- Remove the home folder path from every tracked file. Text files take `~` for `/Users/<name>` and `-Users-user` for the scratch-path form. The two scripts that held the path find the repository from their own location instead.
- Delete `specs/system/004-media-editor-tool-alignment/scratch/pre-change.tar`, a 27.9 MB archive of Sync Loop and Media Editor files pushed on 2026-11-02.
- Rewrite the GitHub history to drop the archive and the old paths from every commit. The operator chose this on 2026-12-02. The force-push waits for a separate yes.

### Out of Scope
- A "Make it yours" section. The README's configuration facts sit in other sections, and gathering them into a table would add a section the README does not have today.
- Fixing the other README lines that trail the tree (one captured run where two exist, release notes pointing at v1.0.0.0 where v1.1.0.0 is newest). They are not figures a check prints.
- A commit or a push before the operator says yes to it. The yes came on 2026-12-02.
- The bare user name in captured `ls` output and the coffee link. It is the public GitHub handle, not a path.

### Files to Change

| File Path | Change Type | Description |
|-----------|-------------|-------------|
| `USER-GUIDE.md` | Modify | Guide for anyone who cloned the repository |
| `README.md` | Modify | Shared front-page parts and corrected figures |
| `specs/system/006-user-guide-and-readme/` | Create | This packet |
| 80 tracked text files under `specs/system/` and `benchmark/reports/` | Modify | Home folder path replaced |
| `specs/system/001-media-editor-alignment/003-skill-md-alignment/harness.py` | Modify | Repository root found from the file's location |
| `specs/system/004-media-editor-tool-alignment/scratch/run-gates.sh` | Modify | Repository root found from the script's location |
| `specs/system/004-media-editor-tool-alignment/scratch/pre-change.tar` | Delete | Archive with private paths and other systems' files |
<!-- /ANCHOR:scope -->

---

<!-- ANCHOR:requirements -->
## 4. REQUIREMENTS

REQ ids run in one sequence across the P0 and P1 tables. A new requirement takes the highest REQ id plus one. validate.sh does not link ids between files.

### P0 - Blockers (MUST complete)

| ID | Requirement | Acceptance Criteria |
|----|-------------|---------------------|
| REQ-001 | The guide keeps every fact it had and adds only facts from this repository's files | Each new command, path and number in `USER-GUIDE.md` appears in `README.md`, `AGENTS.md`, `claude project/README.md` or the changelog folder |
| REQ-002 | The README keeps every existing fact, number, command, path, URL and badge, apart from verified corrections | The README diff shows only the structure edits and the corrections listed in scope |

### P1 - Required (complete OR user-approved deferral)

| ID | Requirement | Acceptance Criteria |
|----|-------------|---------------------|
| REQ-003 | Both files validate and carry no hard voice finding | `validate_document.py` prints `Total issues: 0` on the README and `hvr_scan.py` shows no hard blocker on both |
| REQ-004 | Every in-page anchor matches a heading and every relative link resolves | A check script prints no missing anchor and no missing path |
<!-- /ANCHOR:requirements -->

---

<!-- ANCHOR:success-criteria -->
## 5. SUCCESS CRITERIA

- **SC-001**: `validate_document.py README.md` prints `Total issues: 0`.
- **SC-002**: An em dash and semicolon grep finds no prose written for this packet.
- **SC-003**: `bash benchmark/router/run_fixtures.sh` prints both PASSED lines and the README quotes them.
<!-- /ANCHOR:success-criteria -->

---

<!-- ANCHOR:risks -->
## 6. RISKS & DEPENDENCIES

| Type | Item | Impact | Mitigation |
|------|------|--------|------------|
| Risk | A guide step states something the repository does not say | Med | Each step is traced to a source file in the verification table |
| Risk | The nav anchor for an emoji with a variation selector does not match GitHub's | Low | The nav links only to headings whose emoji has none |
<!-- /ANCHOR:risks -->

---

<!-- ANCHOR:questions -->
## 7. OPEN QUESTIONS

- None. The operator chose the three directions on 2026-12-02.
<!-- /ANCHOR:questions -->

---
