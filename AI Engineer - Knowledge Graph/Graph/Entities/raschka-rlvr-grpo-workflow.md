---
type: kg-entity
kg_id: raschka-rlvr-grpo-workflow
entity_kind: process
aliases: ["Raschka’s GRPO update workflow"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# Raschka’s GRPO update workflow

Collect grouped completions, score, compute advantages and log probabilities, form loss and update parameters.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-advantage-step|Compute grouped advantages]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-230ec2eb28de|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-logprob-step|Recompute rollout sequence log probabilities]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-b4013de92cb5|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-loss-step|Compute policy-gradient loss]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-636d4f68e7b6|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-reward-step|Calculate rollout rewards]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-8175e6c0c5d2|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-step|Sample grouped rollouts]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-52961c4ffa51|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-update-step|Apply gradient model update]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-ab92a2733b82|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has value** Illustrated example group rewards [1,1,0,0], advantages [.8659,.8659,−.8659,−.8659]. Current sequence logprobs [−7.9243,−20.1546,−16.6130,−23.3677]; reference logprobs [−7.6128,−20.6031,−16.2687,−23.6049]. Diagram reports policy gradient loss −2.5764 and illustrative KL term −.0075; simplified implementation omits the KL term. · illustration · figure = 6.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-0bae83b0ad9e|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-79ac0e4048df|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-compute-grpo-loss|compute_grpo_loss (chapter 6)]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-acac6ddec334|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
