---
title: "Media Editor Grader Fixtures"
description: "A small synthetic run report the grader checks run against."
trigger_phrases:
  - "media editor grader fixtures"
  - "sample report fixture"
---

# Fixtures

> A synthetic run report, so the grader checks have something known to read.

---

## 1. OVERVIEW

`sample-report/` is shaped like a real run folder under `../../reports/`, but it is not a real playbook run. It holds six replies and a `results.csv` in which every twin pair agrees. The grader checks read it to prove they work, and a reader can see the report shape without recording a run.

The folder is fixture data, so it carries no README of its own.

---

## 2. USAGE

Run the report check against the fixture from the system folder:

```bash
bash benchmark/grader/check_report.sh benchmark/grader/fixtures/sample-report
```

Expected output: `twin_divergence` reports `clean`, then `all 1 report checks clean`. Exit 0.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../README.md`](../README.md) | The grader checks and the report shape they expect |
