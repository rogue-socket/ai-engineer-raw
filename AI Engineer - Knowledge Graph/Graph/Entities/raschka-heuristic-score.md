---
type: kg-entity
kg_id: raschka-heuristic-score
entity_kind: implementation
aliases: ["heuristic_score"]
tags: ["kg/implementation", "topic/evaluation"]
---
# heuristic_score

Assign configurable bonuses to boxed or numeric extraction and decaying brevity.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-heuristic-response-score|Heuristic response scoring]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-70d599c101be|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-extract-final-candidate|extract_final_candidate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-16c47a52c40c|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-5-3|Listing 5.3 — A simple rule-based scorer]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-c69e7a215b49|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-refinement-loop|self_refinement_loop]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-ec5921803922|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
