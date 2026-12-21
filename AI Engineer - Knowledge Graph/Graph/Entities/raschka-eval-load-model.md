---
type: kg-entity
kg_id: raschka-eval-load-model
entity_kind: step
aliases: ["Load the model for evaluation"]
tags: ["kg/step", "topic/evaluation"]
---
# Load the model for evaluation

Choose base or reasoning variant and prepare tokenizer and weights.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-eval-generate|Generate a candidate answer]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-a7a1ba67372b|Raschka · Evaluating reasoning models (PDF 82–118)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-load-model-and-tokenizer|load_model_and_tokenizer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-b720ac28aefa|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-evaluation-workflow|MATH-500 evaluation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-332932c2f96e|Raschka · Evaluating reasoning models (PDF 82–118)]]
