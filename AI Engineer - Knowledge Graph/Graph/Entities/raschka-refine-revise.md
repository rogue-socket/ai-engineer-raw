---
type: kg-entity
kg_id: raschka-refine-revise
entity_kind: step
aliases: ["Revise using critique"]
tags: ["kg/step", "topic/reasoning-models"]
---
# Revise using critique

Ask the model to revise the previous answer using the critique.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-score|Score and compare drafts]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-ee621799afde|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-critique|Critique current answer]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-8c4666238242|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-7501edef4be8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
