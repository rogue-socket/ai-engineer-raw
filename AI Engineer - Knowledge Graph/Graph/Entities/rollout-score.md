---
type: kg-entity
kg_id: rollout-score
entity_kind: result
aliases: ["Rollout score"]
tags: ["kg/result", "topic/reinforcement-learning", "topic/evaluation"]
---
# Rollout score

An evaluator's scalar assessment of a task attempt.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · role = Training reward or evaluation measure depending on use · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-3ab691523124|RL Environments Explained]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-92f0fc2549e1|RL Environments at Scale]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-cc8a639af72c|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **uses** this entity · description · role = Steers candidate selection · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-8845b0d03c9c|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] **produces** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-1090368c2667|Beating RL With Reflection]]
