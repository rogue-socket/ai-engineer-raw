---
type: kg-entity
kg_id: gepa-budget-check
entity_kind: step
aliases: ["GEPA budget check"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA budget check

Decide whether to start another iteration or return the best candidate.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget remains · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-c5e8c654e1fb|Beating RL With Reflection]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-return-candidate|GEPA final candidate selection]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget exhausted · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-4e1f07ddc272|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child fails to improve mean score on the feedback minibatch · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-8a59881dd67a|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child added and Pareto-set scores recorded · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-843ad650bc0f|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-d0ca16c111bb|Beating RL With Reflection]]
