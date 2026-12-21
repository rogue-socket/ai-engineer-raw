---
type: kg-entity
kg_id: rlbook-epsilon-soft-proof
entity_kind: result
aliases: ["Policy improvement for ε-soft policies"]
tags: ["kg/result", "topic/reinforcement-learning", "topic/verification"]
---
# Policy improvement for ε-soft policies

The proof and altered-environment construction that justify Monte Carlo policy iteration with a fixed exploration floor.

## Outgoing

- **has value** Move ε-softness into the environment. With probability ε the environment replaces the selected action by a uniform random action. An unimprovable ε-soft policy has the same value equation as the altered environment’s optimal value and attains that value by uniqueness. · description · scope = Fixed exploration floor · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-6222fd1cf911|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Σₐπ′(a∣s)qπ(s,a) = (ε/|A(s)|)Σₐqπ(s,a) + (1−ε)maxₐqπ(s,a) ≥ Σₐπ(a∣s)qπ(s,a) = vπ(s) · definition · equation = 5.2 · reason = The probabilities left after subtracting the uniform exploration floor sum to 1−ε. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-51d3d5dcfd91|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] · description · condition = ε-soft starting policy and ε-greedy policy improvement · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a166d3492f9a|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
