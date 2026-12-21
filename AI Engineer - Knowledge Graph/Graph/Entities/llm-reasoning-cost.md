---
type: kg-entity
kg_id: llm-reasoning-cost
entity_kind: metric
aliases: ["Reasoning inference compute cost"]
tags: ["kg/metric", "topic/model-serving"]
---
# Reasoning inference compute cost

Resources consumed by reasoning-token generation and additional model invocations.

## Outgoing

- **has value** More generated reasoning tokens require more sequential decoding forward passes. Multiple sampled solutions, model calls, tool calls and verification also consume compute. Complex problems can warrant the expense, while simple prompts can be handled by a shorter direct generation. · description · figure = 1.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch01#^a-53c037abb949|Raschka · Understanding reasoning models (PDF 26–42)]]
