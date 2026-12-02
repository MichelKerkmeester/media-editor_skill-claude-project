---
title: "Implementation Plan: Media Editor user guide and README alignment"
description: "Read the model guides and READMEs, rework USER-GUIDE.md from this repository's files, apply the shared README parts, then validate, scan and check links."
trigger_phrases:
  - "media editor user guide plan"
importance_tier: "normal"
contextType: "documentation"
---
<!-- SPECKIT_TEMPLATE_SOURCE: plan-core | v2.4 -->
# Implementation Plan: Media Editor user guide and README alignment

<!-- SPECKIT_LEVEL: 1 -->

---

<!-- ANCHOR:summary -->
## 1. SUMMARY

### Technical Context

| Aspect | Value |
|--------|-------|
| **Language/Stack** | Markdown |
| **Framework** | sk-doc front-page register and the Human Voice Rules |
| **Storage** | None |
| **Testing** | `validate_document.py`, `hvr_scan.py`, an anchor and link check, the router fixtures |

### Overview
The guide follows the HolyArrs, Muesli and Prompt Improver guides: numbered sections, a short opening quote, setup per route, real request phrasings, checks, updating and a troubleshooting table. The README keeps its content and gains the nav line, FAQ and troubleshooting headings and corrected figures.
<!-- /ANCHOR:summary -->

---

<!-- ANCHOR:quality-gates -->
## 2. QUALITY GATES

### Definition of Ready
- [x] The operator chose the three directions on 2026-12-02
- [x] The model guides, the model READMEs and this README read

### Definition of Done
- [x] `validate_document.py` reports 0 issues on the README
- [x] `hvr_scan.py` shows no hard blocker on either file
- [x] Every anchor and relative link resolves
<!-- /ANCHOR:quality-gates -->

---

<!-- ANCHOR:architecture -->
## 3. ARCHITECTURE

### Pattern
One front page and one operator guide, linked both ways.

### Key Components
- **`USER-GUIDE.md`**: setup per route, everyday requests, results, checks, updating and troubleshooting.
- **`README.md`**: the front page, now opening on OVERVIEW with a nav line.

### Data Flow
None.
<!-- /ANCHOR:architecture -->

---

<!-- ANCHOR:phases -->
## 4. IMPLEMENTATION PHASES

Follow the ordered tasks in `tasks.md`. It owns the Setup, Implementation and Verification phase checkboxes and task state.
<!-- /ANCHOR:phases -->

---

<!-- ANCHOR:testing -->
## 5. TESTING STRATEGY

Run `validate_document.py` and `hvr_scan.py` on both files. Check every in-page anchor against the headings and every relative link against the disk. Scan the guide and the README diff for em dashes and semicolons. Run the router fixtures to show the repository still passes and to read the figures the README must quote.
<!-- /ANCHOR:testing -->

---

<!-- ANCHOR:dependencies -->
## 6. DEPENDENCIES

`validate_document.py` and `hvr_scan.py` from the Skilled repository. No new package.
<!-- /ANCHOR:dependencies -->

---

<!-- ANCHOR:rollback -->
## 7. ROLLBACK PLAN

Delete this packet folder, then run `git checkout README.md USER-GUIDE.md`. Nothing was committed, so git needs no other rollback.
<!-- /ANCHOR:rollback -->

---
