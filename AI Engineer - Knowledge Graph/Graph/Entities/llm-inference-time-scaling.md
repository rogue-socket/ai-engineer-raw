---
type: kg-entity
kg_id: llm-inference-time-scaling
entity_kind: method
aliases: ["Inference-time compute scaling"]
tags: ["kg/method", "topic/reasoning-models", "topic/inference-time-scaling", "topic/model-serving"]
---
# Inference-time compute scaling

Spend additional inference resources to improve a fixed model’s answers.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-time-scaling|Training-time compute scaling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-58b99b48522e|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has value** Increase inference compute through chain-of-thought generation, sampling, evaluation, or refinement while keeping weights fixed. Training methods modify weights instead. The book discusses how public reasoning models o1 and DeepSeek-R1 motivated this development, citing announcements dated September 12 2024 and January 2025. · description · figure = 1.5 · scope = Historical account in the textbook · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-76f76854ce0c|Raschka · Understanding reasoning models (PDF 26–42)]]
- **has value** More inference compute can mean sequentially generating more reasoning tokens, sampling independent answers in parallel or repeatedly refining a candidate. The book selects three practical methods for quality improvement and from-scratch implementation. · description · figures = 4.2–4.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-cf8d62c216b6|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought-prompting|Chain-of-thought prompting]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-1d830238f7f6|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-consistency|Self-consistency sampling]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ce0c59752ba3|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-refinement|Self-refinement]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-152f7f5816b4|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-3c5df40630cc|Raschka · Understanding reasoning models (PDF 26–42)]]
