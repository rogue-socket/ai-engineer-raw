---
type: kg-entity
kg_id: raschka-sequence-logprob
entity_kind: implementation
aliases: ["sequence_logprob"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# sequence_logprob

Differentiably sum log probabilities of generated answer token IDs.

## Outgoing

- **has value** ℓθ(y∣x)=Σₜ log pθ(yₜ∣x,y₍<t₎) · description · listings = 6.9–6.12 · implementation = Unlike the prior average scorer, use .float() logits, log_softmax, gather shifted target IDs and sum from prompt_len−1; computation remains differentiable. Four sequence logprobs −7.9243, −20.1546, −16.6130, −23.3677. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-0eb46b5fe978|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-logprob-step|Recompute rollout sequence log probabilities]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-086270d99085|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-6-11|Listing 6.11 — Optimized sequence-level log probabilities code]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-03da32e9c301|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
