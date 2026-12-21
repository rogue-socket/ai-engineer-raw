---
type: kg-entity
kg_id: grpo-relative-advantage
entity_kind: step
aliases: ["Estimate relative advantage"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Estimate relative advantage

Compute each response’s advantage relative to statistics for its prompt group.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-derived-advantage|Reward-derived advantage]] · description · rule = Subtract group mean reward and scale by its spread in the illustrated variant. · failure = Equal rewards provide little relative signal. · baseline = Group statistics in place of a separately trained value model. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-021189e0c6c3|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-6b5286ff7344|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-096b21942fc4|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/partial-credit|Partial credit]] **supports** this entity · description · mechanism = Establish signal on partially successful outputs early in a run. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-671349b7e703|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
