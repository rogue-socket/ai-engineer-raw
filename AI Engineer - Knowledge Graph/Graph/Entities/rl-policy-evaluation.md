---
type: kg-entity
kg_id: rl-policy-evaluation
entity_kind: method
aliases: ["Policy evaluation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation", "topic/evaluation"]
---
# Policy evaluation

Compute the expected return for a fixed policy by improving the consistency of its value function.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-1b0bb603431d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** vπ(s)=Σₐπ(a∣s)Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)]; update vₖ₊₁ by replacing successor vπ with vₖ. · definition · equations = 4.3–4.5 · scope = Iterate toward unique fixed point under ordinary discount/termination conditions. In-place pseudocode stops when max absolute sweep change Δ is below θ; terminal value zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-43f84737d04e|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · view = Simultaneous linear system when dynamics are known; iterative evaluation repeatedly applies expected one-step updates until a tolerance is met. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-3fced6361749|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-td-simulation|Temporal-difference dopamine simulation]] **uses** this entity · description · simplification = Fixed already learned behavior, repeatedly experienced sequence, predictions confined to one trial. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-ec7f3cd6321d|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-49f07e9f4ce4|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-35aa8fdc0f48|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** this entity · description · scope = Evaluation moves V toward vπ and improvement moves π toward greedy(V). Updating one can invalidate the other, but their joint fixed point is optimal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-7c1841d23683|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gauss-seidel-policy-evaluation|Gauss–Seidel-style policy evaluation]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-e75f77a6c58c|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-jacobi-policy-evaluation|Jacobi-style policy evaluation]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-c65d9659416c|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-459bf8aee7a3|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] **uses** this entity · illustration · example = 4.1 and Figure 4.1 · scope = 4×4, two drawn terminals, −1 per step and random uniform moves, clipping at edges. The depicted greedy policies become optimal by k=3 although the evaluation target is still the random-policy value. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-cc4c7d65d31c|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] **uses** this entity · illustration · policy = Equiprobable random · transitions = Four cardinal moves; a move beyond the boundary stays in place · reward = −1 per step until terminal · outcome = The greedy policies in the figure are optimal after the third iteration in this example. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-235c3fe0cfd3|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-psychology|Sutton and Barto Chapter 14 on psychology]] **compares** this entity · description · scope = The authors compare animal prediction to policy evaluation while cautioning that related psychological terminology serves different theoretical aims. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-e68424a7dd0f|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] **uses** this entity · illustration · analogy = Boundary points fix the height and interior grid heights satisfy the average over four nearest neighbors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-4442bab9af78|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
