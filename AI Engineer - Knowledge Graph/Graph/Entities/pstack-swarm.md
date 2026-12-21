---
type: kg-entity
kg_id: pstack-swarm
entity_kind: implementation
aliases: ["Pstack swarm"]
tags: ["kg/implementation", "topic/orchestration"]
---
# Pstack swarm

Delegate separate verification slices to parallel workers and synthesize results.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-e2e-verification|Pstack end-to-end verification workflow]] · description · execution = Delegate independent slices concurrently and aggregate their findings. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-416b285ac56b|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] · description · scope = Workers take distinct slices and report PASS, ISSUES or BLOCKED. Aggregate evidence without selecting a base. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-715c145523f4|Pstack Architecture: A Bottom-Up Analysis]]
