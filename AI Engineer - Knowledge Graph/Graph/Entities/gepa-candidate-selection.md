---
type: kg-entity
kg_id: gepa-candidate-selection
entity_kind: step
aliases: ["GEPA candidate selection"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA candidate selection

Select a parent from the scored candidate pool and a module to revise.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pareto-candidate-pool|Pareto candidate pool]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-15a414bdeba2|Beating RL With Reflection]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-cc8a639af72c|Beating RL With Reflection]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-b2dee9f9972c|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget remains · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-c5e8c654e1fb|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-37599101b874|Beating RL With Reflection]]
