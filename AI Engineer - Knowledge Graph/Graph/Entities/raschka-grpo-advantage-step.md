---
type: kg-entity
kg_id: raschka-grpo-advantage-step
entity_kind: step
aliases: ["Compute grouped advantages"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Compute grouped advantages

Normalize rewards within the prompt group.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-loss-step|Compute policy-gradient loss]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-e905a2f0db32|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-standardized-advantage|Group-standardized advantage]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c4cee7125193|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-reward-step|Calculate rollout rewards]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-92503e61ddb7|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-230ec2eb28de|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
