---
type: kg-entity
kg_id: verifiable-reward-function
entity_kind: rule
aliases: ["Verifiable reward function"]
tags: ["kg/rule", "topic/reinforcement-learning", "topic/verification"]
---
# Verifiable reward function

A direct check that scores an attempt against an assessable outcome.

## Outgoing

- **scores** [[AI Engineer - Knowledge Graph/Graph/Entities/answer-correctness|Answer correctness]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-cac0d78d375a|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- **scores** [[AI Engineer - Knowledge Graph/Graph/Entities/output-format-conformance|Output format conformance]] · description · scope = Separate, lower-weight component in the math example. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-91a646e4ee64|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **uses** this entity · description · scope = RL with verifiable rewards; some tasks use learned judges. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-f6a0bba973b5|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/math-answer-verifier|Math answer verifier]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-9f514be1cc27|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-verifiable-rewards|Reinforcement learning with verifiable rewards]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-52ab04f8be45|Raschka · Understanding reasoning models (PDF 26–42)]]
