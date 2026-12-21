---
type: kg-entity
kg_id: raschka-refine-accept
entity_kind: step
aliases: ["Accept qualifying revision"]
tags: ["kg/step", "topic/reasoning-models"]
---
# Accept qualifying revision

Keep the revision if score is at least the current score; otherwise retain the draft.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-critique|Critique current answer]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · condition = Another configured iteration remains. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-e07294a602b8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-score|Score and compare drafts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-1ed6ae1ef355|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-6cfa54f0334a|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
