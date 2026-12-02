---
title: "Media Editor Runtime Assets"
description: "The font the text tools draw with and its licence, shipped inside every bundle."
trigger_phrases:
  - "media editor runtime assets"
  - "bundled font"
---

# Assets

> The font every text overlay and subtitle uses, and its licence.

---

## 1. OVERVIEW

The text overlay and subtitle tools draw with one bundled font, so a result looks the same on every machine. `src/core/font-path.ts` finds the font here, from `src/` while developing and from `dist/` after a build. The bundle build copies this whole folder into every `.mcpb` bundle.

---

## 2. STRUCTURE

```text
assets/
├── fonts/      SourceSans3-Regular.ttf, the bundled font
└── licenses/   SourceSans3-OFL.md, the font's licence
```

`fonts/` carries no README on purpose. Each text filter receives every file in that folder, so it must hold font files only.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`licenses/README.md`](./licenses/README.md) | The font licence |
| [`../licenses/README.md`](../licenses/README.md) | The licences of the bundled third-party code |
| [`../README.md`](../README.md) | The runtime package |
