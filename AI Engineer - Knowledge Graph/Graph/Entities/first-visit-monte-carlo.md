---
type: kg-entity
kg_id: first-visit-monte-carlo
entity_kind: method
aliases: ["First-visit Monte Carlo prediction"]
tags: ["kg/method", "topic/value-estimation"]
---
# First-visit Monte Carlo prediction

Average the return following only the first occurrence of a state or state-action pair in each episode.

## Outgoing

- **has value** Initialize return lists and arbitrary state values. Generate an episode under π, sweep backward with G ← γG + Rₜ₊₁, and append G to the state’s returns only at its earliest occurrence in the episode. Set V to their average. · description · listing = First-visit MC prediction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a299c0c438b8|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-b92428a5b4cd|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
