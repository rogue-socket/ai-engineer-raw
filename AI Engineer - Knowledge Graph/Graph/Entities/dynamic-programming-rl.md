---
type: kg-entity
kg_id: dynamic-programming-rl
entity_kind: method
aliases: ["Dynamic programming for finite MDPs"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Dynamic programming for finite MDPs

Solve predicted values or control using full environment dynamics and expected updates.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-714c9697d99b|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/optimal-control|Optimal control]] · reported · history = Bellman's dynamic programming, Howard's treatment of MDPs, and Watkins' integration of MDP and learning ideas. Cost grows quickly with state dimension. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-1a500794550b|Sutton and Barto · Introduction (PDF 23–44)]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-49f07e9f4ce4|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** Bellman named dynamic programming; Bellman and Howard are credited for improvement and iteration. Bertsekas developed asynchronous/distributed versions; de Farias is cited for foundational linear programming work. · reported · scope = Further cites Minsky on Samuel's backup, modified policy iteration, fine-grained distributed implementations, and Bellman's curse of dimensionality. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-f190b93f6c8c|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** In tabular finite settings the cited worst-case discussion is polynomial in states/actions, whereas direct enumeration has kⁿ policies. Large state representations still suffer the curse of dimensionality. Classical sweeps use full expectation backups and can improve rapidly with good initialization. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-ae79dd1df6b4|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · definition · scope = Exact DP for a known finite MDP. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-eb8ce7e5e961|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bayesian-bandit-posterior|Bayesian bandit posterior]] · description · condition = A planning horizon and a model of each action’s possible rewards and posteriors · limitation = Exact tree computation is generally intractable. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-437acef5e0eb|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-79ebf0c63a10|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-chapter|Sutton and Barto Chapter 4 on dynamic programming]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d7579b01a73b|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
