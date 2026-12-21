---
type: kg-entity
kg_id: rl-policy-iteration
entity_kind: process
aliases: ["Policy iteration"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Policy iteration

Alternate evaluation of the current policy and greedy policy improvement until stable.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-459bf8aee7a3|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-dd63420a7ea1|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] · description · implementation = Avoid switching perpetually among equally good policies. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-25b75258739f|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-f2bb0013cb96|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d7990ddc95fc|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-17c3750a0a60|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-init|Initialize a policy and value table]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d5fa5365745d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** Initialize arbitrary V and policy; alternate converged evaluation and greedy improvement until policy stable; take care with ties so greedification cannot flip equally good actions indefinitely. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-b8cbc5e667d1|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d73cfa7ad6e6|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-modified-policy-iteration|Modified policy iteration]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-14dc5f2d973e|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-jacks-car-rental|Jack's car rental MDP]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-546321a3ae7d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
