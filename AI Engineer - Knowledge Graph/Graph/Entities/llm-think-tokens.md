---
type: kg-entity
kg_id: llm-think-tokens
entity_kind: concept
aliases: ["Reasoning delimiter tokens"]
tags: ["kg/concept", "topic/reasoning-models"]
---
# Reasoning delimiter tokens

Special <think> and </think> tokens identifying the bounds of a reasoning segment.

## Outgoing

- **has value** The base tokenizer initially breaks <think> into [13708,766,29]. Adding tool-response delimiters and <think>/</think> uses reserved IDs 151667 and 151668 for the latter. The 151,936-entry embedding already accommodates them. The reasoning tokenizer includes these delimiters. · description · listings = 7.10–7.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-c4363003cbe2|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-think-token-ablation|Distillation delimiter ablation]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-2420aa43c503|Raschka · Exercise solutions (PDF 339–360)]]
