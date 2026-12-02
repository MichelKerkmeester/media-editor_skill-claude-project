---
title: "Media Editor Benchmark Reports"
description: "One folder per recorded playbook run, each with its own README of results."
trigger_phrases:
  - "media editor benchmark reports"
  - "media editor run reports"
---

# Reports

> One folder per recorded run, named by date, subject and model.

---

## 1. OVERVIEW

Each folder holds one run: its README with the results, the captured replies and the verdicts. A folder name reads `<date>--<subject>--<model and effort>`. A finished run is a record and is not edited, apart from a note in its README when a later change touched its files.

---

## 2. CONTENTS

| Run | What it checked |
| --- | --- |
| [`2026-09-17--manual-testing-playbook--claude-sonnet-5-medium`](./2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md) | The first playbook run on both packagings |
| [`2026-10-05--manual-testing-playbook--claude-sonnet-5-5-medium`](./2026-10-05--manual-testing-playbook--claude-sonnet-5-5-medium/README.md) | A later playbook run on Claude Sonnet 5.5 |

---

## 3. USAGE

Check a finished run from the system folder:

```bash
bash benchmark/grader/check_report.sh benchmark/reports/<run folder>
```

The exit code is how many checks reported findings, and `0` means every check ran clean.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../grader/README.md`](../grader/README.md) | The checks that read a finished run |
| [`../README.md`](../README.md) | The benchmark folder |
