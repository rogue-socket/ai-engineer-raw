---
type: kg-entity
kg_id: llm-heuristic-response-score
entity_kind: method
aliases: ["Heuristic response scoring"]
tags: ["kg/method", "topic/evaluation"]
---
# Heuristic response scoring

Rank responses by rule-based answer extractability and brevity.

## Outgoing

- **has value** score = format_bonus + 1.5 exp(−L/500), L=number of answer characters; default format_bonus=2 for a box, 1 for numeric extraction, 0 for full-text fallback. · description · listing = 5.3–5.4 · figure = 5.5–5.6 · condition = Reference answer is unavailable during response selection. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-b1f182cb55e5|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-best-of-n-selection|Best-of-N selection]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-d4eb44d39549|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-heuristic-score|heuristic_score]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-70d599c101be|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-experiment|MATH-500 self-refinement comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-68e737076654|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
