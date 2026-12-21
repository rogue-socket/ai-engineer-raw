---
type: kg-entity
kg_id: raschka-grpo-update-step
entity_kind: step
aliases: ["Apply gradient model update"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Apply gradient model update

Backpropagate loss and step the optimizer.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-step|Sample grouped rollouts]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · condition = More configured training steps remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-7517abb28504|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-train-rlvr-grpo|train_rlvr_grpo]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-9c925cfc4845|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-loss-step|Compute policy-gradient loss]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-4d004ab346f8|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rlvr-grpo-workflow|Raschka’s GRPO update workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-ab92a2733b82|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
