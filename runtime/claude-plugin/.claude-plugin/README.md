---
title: "Media Editor Plugin Manifests"
description: "The two manifests Claude Code reads to install the Media Editor plugin from a local build."
trigger_phrases:
  - "media editor plugin manifest"
  - "claude plugin marketplace json"
---

# Plugin Manifests

> The two files Claude Code reads to find and install the plugin.

---

## 1. OVERVIEW

Claude Code looks for this folder to learn what the plugin is and where it comes from.

| File | What it says |
| --- | --- |
| `plugin.json` | The plugin's name, version, description, author and licence |
| `marketplace.json` | A local marketplace named `media-editor-local` that serves the plugin from `./` |

`npm run plugin` refuses to build when the version in `plugin.json` differs from `package.json`. It also refuses a `plugin.json` that registers an MCP server, because the plugin ships the `media-editor` command instead.

---

## 2. USAGE

Raise the version in both files together with `../../package.json` for every release, so the three always match.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../README.md`](../README.md) | How to build, install and use the plugin |
