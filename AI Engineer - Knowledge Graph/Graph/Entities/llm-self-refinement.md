---
type: kg-entity
kg_id: llm-self-refinement
entity_kind: method
aliases: ["Self-refinement"]
tags: ["kg/method", "topic/reasoning-models", "topic/inference-time-scaling"]
---
# Self-refinement

Iteratively critique and revise an LLM-generated draft.

## Outgoing

- **has value** Sequentially generate, critique and revise an answer with the same model. The chapter introduces heuristic and model confidence scoring to select responses and accept improvements. Two separately sampled correct answers to the equation have different lengths and readability; shorter outputs consume fewer generated tokens, but qualitative merit requires additional judgment. · description · figures = 5.2–5.3 · listings = 5.1–5.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-a19fe8cc82bc|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-inference-time-scaling|Inference-time compute scaling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-152f7f5816b4|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-ch05|Inference-time scaling via self-refinement]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-160df6e4d047|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-experiment|MATH-500 self-refinement comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-95f60c5d0ae8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-loop|self_refinement_loop]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-05a25f37ad18|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
