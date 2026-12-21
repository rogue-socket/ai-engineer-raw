---
type: kg-entity
kg_id: rlbook-windy-gridworld
entity_kind: environment
aliases: ["Windy gridworld"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Windy gridworld

A start-to-goal grid with column-dependent upward wind added to ordinary moves.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · illustration · model = Column-specific upward displacement modifies the selected move. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-a10fef30d594|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** The ten columns shift the next position upward by [0,0,0,1,1,1,2,2,1,0]. Reward is −1 per step until the goal, γ=1. With ε=.1, α=.5 and Q=0 initially, the greedy route shown uses 15 steps, while persistent exploration resulted in about 17 steps per episode by step 8000. · illustration · example = 6.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-f4fd316bdc3d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-35efa3ab75b8|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **runs in** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-c302b4bef5b3|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
