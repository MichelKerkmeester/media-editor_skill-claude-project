---
title: "Media Editor Media Files"
description: "The three working folders for media: what you bring in, what the Media Editor writes and the files used for tests."
trigger_phrases:
  - "media editor media files"
  - "media files folder"
---

# Media Files

> Where your media goes in and where the edited results come out.

---

## 1. OVERVIEW

The Media Editor reads media from this folder and writes every result here. Git keeps only the three folders and their `.gitkeep` files. The media inside them stays on your machine.

| Folder | Holds |
| --- | --- |
| `import/` | The files you want edited |
| `export/` | Every result the Media Editor writes, one file or one numbered folder per request |
| `tests/` | Sample and test files for checks and the playbook |

The three folders carry no README, because they hold your media and nothing else.

---

## 2. USAGE

Put a file in `import/` and ask for the edit. The result lands in `export/` under a name you confirm, such as `export/team-offsite-hero.webp`. A request with several inputs writes into one folder named like `export/001 - product-shot-sizes/`.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../USER-GUIDE.md`](../USER-GUIDE.md) | How to ask for an edit and where it lands |
| [`../AGENTS.md`](../AGENTS.md) | The export rules the Media Editor follows |
