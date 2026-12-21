---
type: kg-entity
kg_id: prime-rl
entity_kind: implementation
aliases: ["Prime RL"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# Prime RL

Prime Intellect's training stack for evaluating and post-training model policies.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-c235aabc7d62|Modern Post-Training]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl-configuration|Prime RL training configuration]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-48454627ee6d|RL Environments at Scale]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-algorithm|Training algorithm]] · description · selection scope = Algorithms can differ by environment. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-32fd76749097|Modern Post-Training]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-loss|Training loss]] · description · separation = Loss applies the learning signal provided by rollout preparation. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-03de72c62970|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/intellect-3|INTELLECT-3]] **uses** this entity · reported · scope = Training project, including SFT and RL · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-54b55beb5fbf|RL Environments at Scale]]
