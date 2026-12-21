---
type: kg-entity
kg_id: calibration-score-sample
entity_kind: step
aliases: ["Score sampled attempts"]
tags: ["kg/step", "topic/evaluation"]
---
# Score sampled attempts

Evaluate a sample of agent runs with the task rubric.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-5aebfa38fe08|RL Environments Explained]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-compare-judgments|Compare automated and expert judgments]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-7fb739fa312b|RL Environments Explained]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-e7db3cb6a07c|RL Environments Explained]]
