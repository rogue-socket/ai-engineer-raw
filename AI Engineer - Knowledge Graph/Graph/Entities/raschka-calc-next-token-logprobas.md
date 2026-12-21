---
type: kg-entity
kg_id: raschka-calc-next-token-logprobas
entity_kind: implementation
aliases: ["calc_next_token_logprobas"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# calc_next_token_logprobas

Gather token log probabilities and sum for sequence log likelihood.

## Outgoing

- **has value** Replace softmax with log_softmax and replace product with sum, preserving the shifted-index gather. The book’s bfloat16 joint log probabilities are −16.6250 (Berlin) and −29.8750 (Bridge). · description · listing = 5.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-6616d742e3c3|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-sequence-log-likelihood|Sequence log likelihood]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-242561907c12|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-5-7|Listing 5.7 — Calculating next-token log probabilities]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-d29292f684ae|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
