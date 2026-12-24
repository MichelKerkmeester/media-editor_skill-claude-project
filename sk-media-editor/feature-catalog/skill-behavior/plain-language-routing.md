---
title: "Plain-language routing"
description: "The skill reads the request in plain words, in English or Dutch. A stated wish wins over topic words and file names. With two wishes, the first one in the text wins."
trigger_phrases:
  - "Plain-language routing"
  - "plain-language routing"
  - "router-contract.md"
version: "1.0.0.0"
---

# Plain-language routing (router-contract.md)

<!-- sk-doc-template: skill_asset_feature_catalog -->

## 1. OVERVIEW

The skill reads the request in plain words, in English or Dutch. A stated wish wins over topic words and file names. With two wishes, the first one in the text wins.

Every wish leads to image, audio, video, streaming, repair or one plain question. The route contract publishes fixtures and a differential script that checks the skill router against the contract.

---

## 2. HOW IT WORKS

Every wish leads to image, audio, video, streaming, repair or one plain question. The route contract publishes fixtures and a differential script that checks the skill router against the contract.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| [../../../sk-media-editor/references/router-contract.md](../../../sk-media-editor/references/router-contract.md) | Reference | Defines the wishes, the signal words and their order. |
| [../../../sk-media-editor/SKILL.md](../../../sk-media-editor/SKILL.md) | Shared | Loads the routing contract. |
| [../../../benchmark/router/route_contract.py](../../../benchmark/router/route_contract.py) | Script | Implements the routing contract oracle. |
| [../../../benchmark/router/differential.py](../../../benchmark/router/differential.py) | Script | Compares the router behavior against fixtures. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [../../../benchmark/router/fixtures.json](../../../benchmark/router/fixtures.json) | Fixture | Contains plain requests with their routes. |
| [../../../benchmark/router/run_fixtures.sh](../../../benchmark/router/run_fixtures.sh) | Benchmark | Runs the route fixtures. |
| [../../../sk-media-editor/manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md](../../../sk-media-editor/manual-testing-playbook/skill-request-routing/two-wishes-pull-apart.md) | Manual playbook | Checks first-command precedence. |
| [../../../sk-media-editor/manual-testing-playbook/skill-request-routing/video-request-routing.md](../../../sk-media-editor/manual-testing-playbook/skill-request-routing/video-request-routing.md) | Manual playbook | Checks a video alias. |

---

## 4. SOURCE METADATA

- Group: Skill Behavior
- Canonical catalog source: `feature-catalog.md`
- Feature file path: skill-behavior/plain-language-routing.md

Related references:
- [Skill naming and placement gate](skill-naming-and-placement-gate.md) - Neighboring skill behavior entry.
- [Skill export delivery](skill-export-delivery.md) - Neighboring skill behavior entry.
