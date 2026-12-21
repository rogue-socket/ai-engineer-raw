---
type: kg-entity
kg_id: score-rollout
entity_kind: activity
aliases: ["Score a rollout"]
tags: ["kg/activity", "topic/evaluation", "topic/rl-environments", "topic/prompt-optimization"]
---
# Score a rollout

Use an evaluator to assign a task-dependent outcome score to an attempted trajectory.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-1090368c2667|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-score-sample|Score sampled attempts]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-5aebfa38fe08|RL Environments Explained]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-013d51831266|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-d098566147c5|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **applies** this entity · description · scope = Uses sampled cumulative rewards from a base policy for local action comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-667bef4e5243|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] **performs** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-843b2ff18d67|Let LLMs Wander]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] **performs** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-1aa86fbfae18|RL Environments Explained]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-98e43930e74c|Let LLMs Wander]]
