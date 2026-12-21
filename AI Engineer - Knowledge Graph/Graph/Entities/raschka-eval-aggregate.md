---
type: kg-entity
kg_id: raschka-eval-aggregate
entity_kind: step
aliases: ["Record and aggregate benchmark results"]
tags: ["kg/step", "topic/evaluation"]
---
# Record and aggregate benchmark results

Apply the evaluator to each test problem, save records and compute accuracy.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluate-math500-stream|evaluate_math500_stream]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-3ba54dd4fe83|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-grade|Grade each answer]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-33acf7ab6e7e|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-37ab9d37863e|Raschka · Evaluating reasoning models (PDF 82–118)]]
