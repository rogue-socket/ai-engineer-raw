---
type: kg-entity
kg_id: gsd-host-artifact-reconciliation
entity_kind: method
aliases: ["GSD artifact-based worker completion"]
tags: ["kg/method", "topic/orchestration"]
---
# GSD artifact-based worker completion

Confirm summary and matching recent commits when host terminal signals are ambiguous.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-summary-file|GSD SUMMARY.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-82e391ed8be9|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **applies** this entity · description · cases = Sequential inline execution for unreliable Copilot completion. On Codex check persisted results after turn_aborted. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-5c1adc4aa036|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-f7976a679ca0|GSD Core Architecture: A Bottom-Up Analysis]]
