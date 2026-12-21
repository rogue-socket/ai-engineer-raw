---
type: kg-entity
kg_id: llm-sequence-likelihood
entity_kind: concept
aliases: ["Sequence likelihood"]
tags: ["kg/concept", "topic/reasoning-models"]
---
# Sequence likelihood

Product of conditional probabilities assigned to the tokens of a fixed sequence.

## Outgoing

- **has value** Pθ(x₁:T)=∏ₜ₌₁ᵀPθ(xₜ∣x₁:t−1) · description · figure = 5.11 · note = In the code, positions for which an observed preceding token is available are scored. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-e37de40d883f|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-calc-next-token-probas|calc_next_token_probas]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-1ba5243f3230|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
