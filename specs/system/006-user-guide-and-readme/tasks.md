---
title: "Tasks: Media Editor user guide and README alignment"
description: "Task Format: T### [P?] Description (file path). Verify: <command> prints <expected output>"
trigger_phrases:
  - "media editor user guide tasks"
importance_tier: "normal"
contextType: "documentation"
---
<!-- SPECKIT_TEMPLATE_SOURCE: tasks-core | v2.4 -->
# Tasks: Media Editor user guide and README alignment

<!-- SPECKIT_LEVEL: 1 -->

---

<!-- ANCHOR:notation -->
## Task Notation

| Prefix | Meaning |
|--------|---------|
| `[ ]` | Pending |
| `[x]` | Completed |
| `[P]` | Parallelizable |
| `[B]` | Blocked |

**Task Format**: `T### [P?] Description (file path). Verify: <command> prints <expected output>`
<!-- /ANCHOR:notation -->

---

<!-- ANCHOR:phase-1 -->
## Phase 1: Setup

- [x] T001 Read the model guides, the model READMEs and this README (`README.md`, `AGENTS.md`, `claude project/README.md`, `SYNC.md`). Verify: every guide fact traces to one of these files or to the changelog folder.
<!-- /ANCHOR:phase-1 -->

---

<!-- ANCHOR:phase-2 -->
## Phase 2: Implementation

- [x] T002 Rework the guide (`USER-GUIDE.md`). Verify: `grep -c '^## ' USER-GUIDE.md` prints `8`.
- [x] T003 Align the README (`README.md`). Verify: `grep -n '^## 1\.' README.md` prints `OVERVIEW` and `grep -c '^### ' README.md` counts the FAQ and troubleshooting headings.
- [x] T004 Correct the router figures, host-state list and Knowledge file count (`README.md`). Verify: `run_fixtures.sh` prints `PASSED 132/132 differential checks (22 inputs x 6 host states` and `grep -c '110/110\|five host states\|six files' README.md` prints `0`.
- [x] T011 Name both captured runs and link the newest release notes (`README.md`). Verify: `grep -c 'v1.1.0.0.md' README.md` prints `1` and both `benchmark/reports/` folders are linked or named.
- [x] T005 Write the packet (`specs/system/006-user-guide-and-readme/`). Verify: `ls` prints the four files.
<!-- /ANCHOR:phase-2 -->

---

<!-- ANCHOR:phase-3 -->
## Phase 3: Verification

- [x] T006 Validate both files (`README.md`, `USER-GUIDE.md`). Verify: `validate_document.py` prints `Total issues: 0` for the README and only the `document_type_fallback` warning for the guide.
- [x] T007 Scan the voice (`README.md`, `USER-GUIDE.md`). Verify: `hvr_scan.py --json` shows `hardBlockers` of 0 on both files.
- [x] T008 Check anchors and links (`README.md`, `USER-GUIDE.md`). Verify: the check script prints only `check done`.
- [x] T009 Scan for em dashes and semicolons (`USER-GUIDE.md`, the README diff). Verify: an em dash and semicolon grep prints nothing.
- [x] T012 Replace the home folder path in tracked text files and the two scripts. Verify: a `git grep` for the home folder path and its scratch-path form finds no match, `py_compile` and `bash -n` pass.
- [x] T013 Delete the archive (`specs/system/004-media-editor-tool-alignment/scratch/pre-change.tar`). Verify: `git status` shows it deleted.
- [x] T014 Repair derived metadata and validate the touched packets. Verify: `validate.sh --strict --recursive` prints `RESULT: PASSED` for 001, 002, 004, 005 and 006.
- [x] T015 Commit, rewrite history with `git filter-repo` and force-push, after the operator's yes. Verify: a fresh mirror clone of GitHub holds no `pre-change.tar` and no home folder path in any branch or tag commit.
- [x] T016 Update node-forge and cross-spawn in `runtime/package-lock.json`, lockfile only. Verify: `npm audit --package-lock-only` lists only zod under `@anthropic-ai/mcpb`.
- [x] T010 Run the repository's own check. Verify: `bash benchmark/router/run_fixtures.sh` prints `PASSED 22/22 fixtures` and `PASSED 132/132 differential checks`.
<!-- /ANCHOR:phase-3 -->

---

<!-- ANCHOR:completion -->
## Completion Criteria

- [x] All tasks marked `[x]`
- [x] No `[B]` blocked tasks remaining
- [x] Manual verification passed: both files validate and the router fixtures pass
<!-- /ANCHOR:completion -->

---

<!-- ANCHOR:cross-refs -->
## Cross-References

- **Specification**: See `spec.md`
- **Plan**: See `plan.md`
<!-- /ANCHOR:cross-refs -->

---
