---
type: kg-entity
kg_id: raschka-eval-extract
entity_kind: step
aliases: ["Extract a final answer candidate"]
tags: ["kg/step", "topic/evaluation"]
---
# Extract a final answer candidate

Locate final boxed text or apply numeric fallback.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-normalize|Normalize answer representations]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-03b19faf7a02|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-extract-final-candidate|extract_final_candidate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-62990d5360da|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-generate|Generate a candidate answer]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-f29653a60b7d|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-70c615156ca9|Raschka · Evaluating reasoning models (PDF 82–118)]]
