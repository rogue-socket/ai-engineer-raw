---
type: kg-entity
kg_id: llm-multiple-choice-evaluation
entity_kind: method
aliases: ["Multiple-choice LLM evaluation"]
tags: ["kg/method", "topic/llm-evaluation", "topic/evaluation"]
---
# Multiple-choice LLM evaluation

Measure accuracy of a model’s selected predefined answer options.

## Outgoing

- **has value** MMLU includes ~16,000 questions from 57 subjects. Format question and A/B/C/D, add ‘Answer: ’ and optionally few-shot demonstrations. Generate up to eight tokens, find first valid choice letter, compare with reference. Alternative methods rank choice log probabilities. This primarily measures selection/knowledge, not free-form usefulness or complete reasoning traces. · description · listings = F.1–F.3 · figures = F.1–F.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-49be22e11fec|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mmlu|Massive Multitask Language Understanding (MMLU)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-b9b892073364|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-predict-choice|predict_choice]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-03b6f2801320|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appf|Common approaches to model evaluation]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-3cf73aa8212f|Raschka · Common approaches to model evaluation (PDF 402–421)]]
