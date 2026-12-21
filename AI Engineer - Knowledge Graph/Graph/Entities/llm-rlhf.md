---
type: kg-entity
kg_id: llm-rlhf
entity_kind: method
aliases: ["Reinforcement learning from human feedback"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Reinforcement learning from human feedback

Train a model with reward signals based on human evaluations or preferences.

## Outgoing

- **has value** Human feedback can mean rankings or judgments of responses for preference alignment; verifiable reasoning rewards can use outcomes such as answers or code execution to guide training. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-fca2bcecf1b6|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has value** Train a separate reward model from human comparisons of alternative completions, then use its scores in RL to optimize the target policy. The book cites InstructGPT (2022) and illustrates two answers to a laptop question, one more specific. Preference tuning and reasoning RL can be ordered or interleaved, including direct reasoning RL from a base model as in the DeepSeek-R1 work. · description · figures = 6.2–6.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-733719cdba83|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-fc6ba8ed511e|Raschka · Understanding reasoning models (PDF 26–42)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-reward-model|Learned reward model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c65e3e7a7a68|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/instructgpt-paper|Training language models to follow instructions with human feedback]] **proposes** this entity · reported · citation = https://arxiv.org/abs/2203.02155 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-4acf96f5c0be|Raschka · References and further reading (PDF 330–338)]]
