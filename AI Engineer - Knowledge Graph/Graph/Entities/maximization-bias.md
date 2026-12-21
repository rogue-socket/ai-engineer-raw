---
type: kg-entity
kg_id: maximization-bias
entity_kind: problem
aliases: ["Maximization bias"]
tags: ["kg/problem", "topic/reinforcement-learning"]
---
# Maximization bias

Maximizing over noisy estimates can bias a target upward by making selection and evaluation depend on the same noise.

## Outgoing

- **has value** Using the same noisy estimates to select and value a maximizing action creates upward bias. With two independent estimates, select the action with one and evaluate it with the other. · description · condition = An unbiased evaluation estimate independent of the selected action’s selection estimate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-974e4dd74cc4|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-maximization-bias-mdp|Maximization-bias MDP]] · illustration · right = Immediate termination with zero return · left = Transition to B with zero reward, then a terminal reward with mean −0.1 and variance 1 for every action · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0f9298dcbe51|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/double-q-learning|Double Q-learning]] **mitigates** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0374c43eb632|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **contributes to** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3a292e4adc09|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
