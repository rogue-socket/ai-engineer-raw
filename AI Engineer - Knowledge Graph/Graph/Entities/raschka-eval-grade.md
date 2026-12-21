---
type: kg-entity
kg_id: raschka-eval-grade
entity_kind: step
aliases: ["Grade each answer"]
tags: ["kg/step", "topic/evaluation"]
---
# Grade each answer

Combine checks across all answer components.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-aggregate|Record and aggregate benchmark results]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-33acf7ab6e7e|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-generate|Generate a candidate answer]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · condition = An ungraded dataset example remains. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-fab74bfd089b|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-bd61b48468f1|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-verify|Verify mathematical equivalence]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-c39e59fc0b32|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-52bbbb8f6d7c|Raschka · Evaluating reasoning models (PDF 82–118)]]
