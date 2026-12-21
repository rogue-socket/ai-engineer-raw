---
type: kg-entity
kg_id: rl-verifiable-rewards
entity_kind: method
aliases: ["Reinforcement learning with verifiable rewards"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/verification"]
---
# Reinforcement learning with verifiable rewards

Use automatically checkable outcomes as the reward signal for reinforcement learning.

## Outgoing

- **has value** Generate responses, compute automatically verifiable outcome rewards, and update the model using a policy gradient objective. This avoids training a separate reward model and enables many samples per labeled task. Requires a reliable verification signal, e.g., math or safely executed code. · description · figure = 6.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-34486678d8f4|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-65cd50f373f5|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-a05c77c4c209|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-answer-verifier|Math answer verifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-93a5f2465d8e|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiable-reward-function|Verifiable reward function]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-52ab04f8be45|Raschka · Understanding reasoning models (PDF 26–42)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-paper|DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning]] **uses** this entity · reported · citation = https://arxiv.org/abs/2501.12948 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-aef04a34db26|Raschka · References and further reading (PDF 330–338)]]
