---
type: kg-entity
kg_id: raschka-sc-extract
entity_kind: step
aliases: ["Extract each final answer"]
tags: ["kg/step", "topic/reasoning-models"]
---
# Extract each final answer

Return the short answer from each generated response.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sc-vote|Choose the most frequent extracted answer]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-consistency-workflow|Self-consistency voting workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-110c61aadd43|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sc-sample|Generate diverse candidate solutions]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-consistency-workflow|Self-consistency voting workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-1993381d3804|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-consistency-workflow|Self-consistency voting workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-fe6b6e617d70|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
