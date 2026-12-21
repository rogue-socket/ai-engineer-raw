---
type: kg-entity
kg_id: continuing-rl-task
entity_kind: task
aliases: ["Continuing task"]
tags: ["kg/task", "topic/reinforcement-learning"]
---
# Continuing task

Interaction proceeds indefinitely without a natural separate episode boundary.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-064d959841bc|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discount-factor|Discount factor]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f864febf36b7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **instance of** this entity · reported · scope = Simulated training used time-limited runs, with continuing control modeled through discounting. The book also cites a later field application. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a16609c8e56e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **compares** this entity · illustration · example = +1 per successful step until terminal failure versus a continuing −1 failure reward with reset. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d3a70e62afc2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **instance of** this entity · illustration · alternative = Negative unit reward at failure, zero otherwise, with discounted return · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-0d544ad27da7|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
