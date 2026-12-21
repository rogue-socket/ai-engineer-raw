---
type: kg-entity
kg_id: raschka-refine-critique
entity_kind: step
aliases: ["Critique current answer"]
tags: ["kg/step", "topic/reasoning-models"]
---
# Critique current answer

Give the question and draft to the model and request problems and a repair plan.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-revise|Revise using critique]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-8c4666238242|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-accept|Accept qualifying revision]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · condition = Another configured iteration remains. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-e07294a602b8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-initial|Generate initial draft]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-9ab20265f488|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-4ad359e5ae41|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
