---
type: kg-entity
kg_id: gepa-update-pool
entity_kind: step
aliases: ["GEPA pool update"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA pool update

Add an improved candidate and record its scores on the Pareto set.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/pareto-candidate-pool|Pareto candidate pool]] · description · condition = The improved child enters the pool and is evaluated on the Pareto set. · selection = Future selection preserves candidates that excel on individual examples. · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-f154c2ce4509|Beating RL With Reflection]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child added and Pareto-set scores recorded · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-843ad650bc0f|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child improves mean score on the feedback minibatch · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-fe9fa217806b|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-c224249c97b4|Beating RL With Reflection]]
