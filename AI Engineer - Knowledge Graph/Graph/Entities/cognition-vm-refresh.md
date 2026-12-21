---
type: kg-entity
kg_id: cognition-vm-refresh
entity_kind: process
aliases: ["Cognition VM snapshot refresh"]
tags: ["kg/process", "topic/software-factories"]
---
# Cognition VM snapshot refresh

Rebuild a fresh environment from the current repository hourly and repair failures.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/devin|Devin]] · reported · condition = Repair broken snapshots before the next agents start. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-6da266a2e5b1|40× More Merged PRs With 2.7× the Engineers]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/snapshot-environment|Environment snapshot]] · reported · frequency = Hourly from current code. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-a6b7bf836b96|40× More Merged PRs With 2.7× the Engineers]]
