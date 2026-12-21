---
type: kg-entity
kg_id: reward-derived-advantage
entity_kind: result
aliases: ["Reward-derived advantage"]
tags: ["kg/result", "topic/reinforcement-learning"]
---
# Reward-derived advantage

A relative learning signal derived from observed rewards.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-487cfaa6d996|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-relative-advantage|Estimate relative advantage]] **produces** this entity · description · rule = Subtract group mean reward and scale by its spread in the illustrated variant. · failure = Equal rewards provide little relative signal. · baseline = Group statistics in place of a separately trained value model. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-021189e0c6c3|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **uses** this entity · definition · sequence source = Current or recent policy · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-81262cddfaf1|Modern Post-Training]]
