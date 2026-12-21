---
type: kg-entity
kg_id: llm-judge-evaluation
entity_kind: method
aliases: ["Rubric-based LLM-as-a-judge evaluation"]
tags: ["kg/method", "topic/llm-evaluation", "topic/evaluation"]
---
# Rubric-based LLM-as-a-judge evaluation

Use a separate model to score candidate responses against instructions, a rubric and optional reference.

## Outgoing

- **has value** Grade responses with a stronger or specialized judge using a specified rubric, candidate, instruction and reference. Compared with surface overlap like BLEU, whole-response evaluation can recognize semantically equivalent language. Judges can scale without human votes but have their own model biases. · description · figure = F.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-3c52cc7926d9|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-oss-20b|gpt-oss:20b]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-29f5f1f18818|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appf|Common approaches to model evaluation]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-a8954600ba26|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-rubric-prompt|rubric_prompt]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-bd2d2c24a14e|Raschka · Common approaches to model evaluation (PDF 402–421)]]
