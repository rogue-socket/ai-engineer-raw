---
type: kg-entity
kg_id: grpo-kl-surrogate
entity_kind: rule
aliases: ["Sampled sequence-level KL surrogate"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Sampled sequence-level KL surrogate

Mean difference between current and frozen-reference sequence log probabilities as implemented in the textbook.

## Outgoing

- **has value** L_total=L_PG+β meanᵢ[ℓ_new(yᵢ)−ℓ_ref(yᵢ)] · description · listing = 7.9 · figure = 7.15 · condition = Reference model is frozen at start (or rarely refreshed), gradients only through current model. β commonly 0.001–0.05 per book. This sample mean may be negative and is a surrogate, not an exact nonnegative KL divergence when rollouts come from a different old policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-cbf9668f9a04|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-fixed-reference-policy|Fixed reference policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-3757ed626f12|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-sequence-log-likelihood|Sequence log likelihood]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-e09cfbbb8192|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dapo|DAPO]] **modifies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-81508fa80163|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dr-grpo|Dr. GRPO]] **modifies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-3efe8ae6d3f5|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-kl-run|Raschka’s KL-surrogate training run]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-d23c97e10359|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-7-9|Listing 7.9 — Adding a KL term to the GRPO loss computation]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-02211fa3021d|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
