---
type: kg-entity
kg_id: rlbook-maximization-bias-mdp
entity_kind: experiment
aliases: ["Maximization-bias MDP"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Maximization-bias MDP

A two-state example where maximizing noisy outcomes can overestimate a genuinely worse choice.

## Outgoing

- **has value** At A, right terminates at 0 and left moves to B at 0. Actions at B terminate with reward N(−.1,1). With ε=.1, α=.1, γ=1 and 10,000 runs, Q-learning heavily over-selects left initially. Double Q-learning approaches the 5% exploration floor much faster. · illustration · example = 6.7 · figure = 6.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-b7fa07f569fe|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] **observed in** this entity · illustration · right = Immediate termination with zero return · left = Transition to B with zero reward, then a terminal reward with mean −0.1 and variance 1 for every action · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0f9298dcbe51|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-eacd0f19c456|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
