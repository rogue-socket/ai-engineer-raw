---
type: kg-entity
kg_id: chain-of-thought-prompting
entity_kind: method
aliases: ["Chain-of-thought prompting"]
tags: ["kg/method", "topic/reasoning-models", "topic/inference-time-scaling", "topic/context-engineering"]
---
# Chain-of-thought prompting

Prompt a model to articulate intermediate steps before the answer.

## Outgoing

- **has value** Append ‘Explain step by step’ to the prompt. For the example, the model generates a longer derivation and obtains 83. Intermediate tokens can break up complex tasks and match solution styles learned during training; they cost additional forwards and can sometimes introduce extra errors or degrade simple-task performance. · description · figure = 4.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5ea481b1a027|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/chain-of-thought|Chain-of-thought reasoning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-bed2c17ffe44|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-inference-time-scaling|Inference-time compute scaling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-1d830238f7f6|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-scaling-experiment|MATH-500 inference-time scaling comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5d77193049fb|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zero-shot-reasoners-paper|Large Language Models are Zero-Shot Reasoners]] **proposes** this entity · reported · citation = https://arxiv.org/abs/2205.11916 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-8fa3d91d0828|Raschka · References and further reading (PDF 330–338)]]
