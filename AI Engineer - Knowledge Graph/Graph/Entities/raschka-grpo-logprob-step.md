---
type: kg-entity
kg_id: raschka-grpo-logprob-step
entity_kind: step
aliases: ["Recompute rollout sequence log probabilities"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Recompute rollout sequence log probabilities

Evaluate answer log likelihood under differentiable current model forward.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-loss-step|Compute policy-gradient loss]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-35d7907c7416|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sequence-logprob|sequence_logprob]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-086270d99085|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-step|Sample grouped rollouts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-5427a58e2604|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-b4013de92cb5|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
