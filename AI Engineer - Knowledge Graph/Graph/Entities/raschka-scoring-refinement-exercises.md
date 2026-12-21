---
type: kg-entity
kg_id: raschka-scoring-refinement-exercises
entity_kind: task
aliases: ["Scoring and refinement exercises"]
tags: ["kg/task", "topic/reasoning-models"]
---
# Scoring and refinement exercises

Try scoring-based voting, best-of-N and alternate self-refinement scorers.

## Outgoing

- **has value** Replace functools.partial bound logprob scorer with heuristic_score when calling self_refinement_loop; results correspond to rows 4,5,10 of Table 5.1. · description · solution = 5.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-7301f3a403d6|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** Resolve voting ties via heuristic or average response logprob, implement best-of-N with the same scores and compare with voting, tune format and brevity bonuses and try heuristic scoring in the refinement loop. · description · exercises = 5.1–5.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-ac7671749651|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
