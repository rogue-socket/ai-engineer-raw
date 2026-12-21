---
type: kg-entity
kg_id: gepa-candidate-evaluation
entity_kind: step
aliases: ["GEPA candidate evaluation"]
tags: ["kg/step", "topic/prompt-optimization", "topic/evaluation"]
---
# GEPA candidate evaluation

Evaluate a candidate and collect a score and diagnostic evidence.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-0caed3637af6|Beating RL With Reflection]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-feedback-minibatch|GEPA feedback minibatch]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-3bbac526b1fd|Beating RL With Reflection]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-013d51831266|Beating RL With Reflection]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-329073518f89|Beating RL With Reflection]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-ed6fd0362818|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-b2dee9f9972c|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-2b8df199687b|Beating RL With Reflection]]
