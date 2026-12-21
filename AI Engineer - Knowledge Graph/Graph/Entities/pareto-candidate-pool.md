---
type: kg-entity
kg_id: pareto-candidate-pool
entity_kind: state
aliases: ["Pareto candidate pool"]
tags: ["kg/state", "topic/prompt-optimization"]
---
# Pareto candidate pool

Retained candidates distinguished by performance on specific examples or objectives.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-15a414bdeba2|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] **modifies** this entity · description · condition = The improved child enters the pool and is evaluated on the Pareto set. · selection = Future selection preserves candidates that excel on individual examples. · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-f154c2ce4509|Beating RL With Reflection]]
