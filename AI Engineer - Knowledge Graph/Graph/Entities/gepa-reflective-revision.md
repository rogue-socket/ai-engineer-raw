---
type: kg-entity
kg_id: gepa-reflective-revision
entity_kind: step
aliases: ["GEPA reflective revision"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA reflective revision

Reflect on the evaluated attempt and propose a revised artifact.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-25339c03a9e3|Beating RL With Reflection]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-04d57ec65509|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-329073518f89|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-a3900be61843|Beating RL With Reflection]]
