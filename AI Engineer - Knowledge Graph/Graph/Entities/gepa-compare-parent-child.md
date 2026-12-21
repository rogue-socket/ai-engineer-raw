---
type: kg-entity
kg_id: gepa-compare-parent-child
entity_kind: step
aliases: ["GEPA parent-child comparison"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA parent-child comparison

Score the parent and child on the same feedback minibatch.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child improves mean score on the feedback minibatch · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-fe9fa217806b|Beating RL With Reflection]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-feedback-minibatch|GEPA feedback minibatch]] · description · control = Score both candidates on the same minibatch. · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-f28cf23d79bb|Beating RL With Reflection]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child fails to improve mean score on the feedback minibatch · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-8a59881dd67a|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-04d57ec65509|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-e169ac4afdd3|Beating RL With Reflection]]
