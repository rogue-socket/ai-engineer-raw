---
type: kg-entity
kg_id: raschka-grpo-policy-gradient-loss
entity_kind: concept
aliases: ["Sequence-level GRPO policy-gradient loss"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Sequence-level GRPO policy-gradient loss

Simplified sequence-level advantage-weighted negative log-likelihood objective introduced in chapter 6.

## Outgoing

- **has value** L_PG=−(1/N)Σᵢ Aᵢ Σₜ log pθ(yᵢₜ∣xᵢ,yᵢ₍<t₎) · description · listing = 6.13 · computed loss = −2.5764 for the illustrated group. · reason = Detach advantages so their signs and magnitudes scale log-probability gradients; minimizing the negative objective maximizes advantage-weighted log likelihood. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-a234c7e04f71|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has value** Stack differentiable sequence logprob tensors and compute -(advantages.detach()*logps).mean(). · description · listing = 6.13 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-39272f018970|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-e3f8040c5195|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-loss-step|Compute policy-gradient loss]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-18f8fdaa9107|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-6-13|Listing 6.13 — Computing the policy gradient loss]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-e57c3edb9a13|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
