---
type: kg-entity
kg_id: raschka-grpo-loss-step
entity_kind: step
aliases: ["Compute policy-gradient loss"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Compute policy-gradient loss

Average negative products of fixed group advantages and current log probabilities.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-update-step|Apply gradient model update]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-4d004ab346f8|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-policy-gradient-loss|Sequence-level GRPO policy-gradient loss]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-18f8fdaa9107|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-advantage-step|Compute grouped advantages]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-e905a2f0db32|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-logprob-step|Recompute rollout sequence log probabilities]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-35d7907c7416|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-636d4f68e7b6|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
