---
type: kg-entity
kg_id: raschka-refine-score
entity_kind: step
aliases: ["Score and compare drafts"]
tags: ["kg/step", "topic/evaluation"]
---
# Score and compare drafts

Compare the optional scoring function’s result for current and revised answer.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-accept|Accept qualifying revision]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-1ed6ae1ef355|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refine-revise|Revise using critique]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-ee621799afde|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-refinement-workflow|Iterative self-refinement workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-282dbb0bd7f2|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
