---
type: kg-entity
kg_id: rlbook-evaluation-gridworld
entity_kind: experiment
aliases: ["Gridworld policy evaluation example"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/value-estimation", "topic/evaluation"]
---
# Gridworld policy evaluation example

A 4×4 undiscounted episodic grid demonstrating value estimates for a random policy and its greedy improvements.

## Outgoing

- **has value** [[0, -14, -20, -22], [-14, -18, -20, -20], [-20, -20, -18, -14], [-22, -20, -14, 0]] · observation · quantity = The limiting random-policy values in Figure 4.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-b070382271fe|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · example = 4.1 and Figure 4.1 · scope = 4×4, two drawn terminals, −1 per step and random uniform moves, clipping at edges. The depicted greedy policies become optimal by k=3 although the evaluation target is still the random-policy value. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-cc4c7d65d31c|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · policy = Equiprobable random · transitions = Four cardinal moves; a move beyond the boundary stays in place · reward = −1 per step until terminal · outcome = The greedy policies in the figure are optimal after the third iteration in this example. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-235c3fe0cfd3|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-chapter|Sutton and Barto Chapter 4 on dynamic programming]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-08d6851edff6|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
