---
type: kg-entity
kg_id: raschka-eval-verify
entity_kind: step
aliases: ["Verify mathematical equivalence"]
tags: ["kg/step", "topic/evaluation", "topic/verification"]
---
# Verify mathematical equivalence

Determine symbolic equality for pairs of normalized expressions.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-grade|Grade each answer]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-c39e59fc0b32|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-equality-check|equality_check]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-0d261711a869|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-normalize|Normalize answer representations]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-0f854a29098d|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-da3aa685aa3c|Raschka · Evaluating reasoning models (PDF 82–118)]]
