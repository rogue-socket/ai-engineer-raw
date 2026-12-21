---
type: kg-entity
kg_id: raschka-self-consistency-workflow
entity_kind: process
aliases: ["Self-consistency voting workflow"]
tags: ["kg/process", "topic/reasoning-models", "topic/inference-time-scaling"]
---
# Self-consistency voting workflow

Draw candidate solutions, extract short answers, and use their occurrence counts to select a response.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sc-extract|Extract each final answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-fe6b6e617d70|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sc-sample|Generate diverse candidate solutions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-82539c98d2ab|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sc-vote|Choose the most frequent extracted answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-c12be9e384e9|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
