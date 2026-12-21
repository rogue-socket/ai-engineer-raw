---
type: kg-entity
kg_id: pstack-chart-worker-cleanup
entity_kind: rule
aliases: ["Pstack compiler worker cleanup"]
tags: ["kg/rule", "topic/agent-skills"]
---
# Pstack compiler worker cleanup

Use separate supervision to terminate child model-checker processes even when worker exits abruptly.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **enforces** this entity · description · note = Worker termination supervision and atomic output publication protect separate failure paths. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ceca0eb5a12b|Pstack Architecture: A Bottom-Up Analysis]]
