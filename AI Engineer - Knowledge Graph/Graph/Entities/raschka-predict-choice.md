---
type: kg-entity
kg_id: raschka-predict-choice
entity_kind: implementation
aliases: ["predict_choice"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# predict_choice

Generate tokens greedily until a valid multiple-choice letter is produced.

## Outgoing

- **has value** The example asks partitions of four distinguishable balls into two indistinguishable boxes. Given choices 7,11,16,8 and dataset label D, the model generates C and is scored incorrect. · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-7e93c3968d9c|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-multiple-choice-evaluation|Multiple-choice LLM evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-03b6f2801320|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-f-3|Listing F.3 — Extracting the generated letter]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-ce096881dac3|Raschka · Common approaches to model evaluation (PDF 402–421)]]
