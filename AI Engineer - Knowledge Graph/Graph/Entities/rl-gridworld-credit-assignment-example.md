---
type: kg-entity
kg_id: rl-gridworld-credit-assignment-example
entity_kind: experiment
aliases: ["Gridworld trace credit assignment"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Gridworld trace credit assignment

A single rewarding episode used to show how far earlier actions receive credit under three methods.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-50f6cb279f24|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · illustration · condition = Initial action values zero, all rewards zero except at the goal. · result = One-step Sarsa increases the last action. Ten-step Sarsa credits ten actions equally when γ=1. Traces spread fading credit over the entire past. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-70fc5fd9d276|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
