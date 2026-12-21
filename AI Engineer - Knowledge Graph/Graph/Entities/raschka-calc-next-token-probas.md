---
type: kg-entity
kg_id: raschka-calc-next-token-probas
entity_kind: implementation
aliases: ["calc_next_token_probas"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# calc_next_token_probas

Use a forward pass and gather probabilities for the actual next tokens.

## Outgoing

- **has value** Use one teacher-forced pass on the fixed sequence, apply softmax over vocabulary, gather at shifted token IDs and positions 0..T−2, then torch.prod. Unlike greedy and sampling generation, this scores known tokens without drawing tokens. The example likelihoods are 5.9372e−8 (Berlin) and 1.0481e−13 (Bridge) in bfloat16. Small products can underflow. · description · listing = 5.5 · figure = 5.12 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-52e1b70750f8|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-sequence-likelihood|Sequence likelihood]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-1ba5243f3230|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-5-5|Listing 5.5 — Calculating next-token probabilities]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-6d1a395a4915|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
