---
type: kg-entity
kg_id: raschka-grpo-reward-step
entity_kind: step
aliases: ["Calculate rollout rewards"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Calculate rollout rewards

Verify candidate answers against the known target.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-advantage-step|Compute grouped advantages]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-92503e61ddb7|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reward-rlvr|reward_rlvr]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-ce151cb3a135|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-step|Sample grouped rollouts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-44f932d45b0b|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-8175e6c0c5d2|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
