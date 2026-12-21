---
type: kg-entity
kg_id: raschka-grpo-sample-step
entity_kind: step
aliases: ["Sample grouped rollouts"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Sample grouped rollouts

Generate candidate responses under the current policy.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-logprob-step|Recompute rollout sequence log probabilities]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-5427a58e2604|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-reward-step|Calculate rollout rewards]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-44f932d45b0b|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-response|sample_response]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-171c4afc6067|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-update-step|Apply gradient model update]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · condition = More configured training steps remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-7517abb28504|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-52961c4ffa51|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
