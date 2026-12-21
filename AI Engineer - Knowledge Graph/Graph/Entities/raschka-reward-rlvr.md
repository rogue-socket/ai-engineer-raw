---
type: kg-entity
kg_id: raschka-reward-rlvr
entity_kind: implementation
aliases: ["reward_rlvr"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# reward_rlvr

Award a unit reward only for a verifiably correct answer with a valid final box.

## Outgoing

- **has value** r(y)=1 if a nonempty final boxed answer is mathematically correct; otherwise 0. · description · listings = 6.6–6.7 · example = Boxed 83→1, longer boxed 83→1, unboxed 83→0, boxed 38→0. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-aad911652062|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-extract-final-candidate|extract_final_candidate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-6e81fd868c28|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grade-answer|grade_answer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-4963e424f52a|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-format-reward|Auxiliary reasoning format reward]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-dd92207ea623|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-reward-step|Calculate rollout rewards]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-ce151cb3a135|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-6-6|Listing 6.6 — Implementing the reward function]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-d0f0ad8ce788|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
