---
type: kg-entity
kg_id: raschka-reward-format
entity_kind: implementation
aliases: ["reward_format"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# reward_format

Return one if generated tokens contain a correctly ordered start and end think tag, otherwise zero.

## Outgoing

- **has value** r_fmt=1 if start_think_id and end_think_id occur in generated suffix and first start precedes first end; 0 otherwise. · description · listing = 7.12 · figure = 7.18 · condition = Excludes prompt tokens via prompt_len; checks membership and order, not full balanced syntax. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-604bc2928570|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-format-reward|Auxiliary reasoning format reward]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-338a9c722f0e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-7-12|Listing 7.12 — Implementing a format reward function]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-c6e757205481|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
