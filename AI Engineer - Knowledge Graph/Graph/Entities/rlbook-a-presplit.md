---
type: kg-entity
kg_id: rlbook-a-presplit
entity_kind: experiment
aliases: ["Sutton and Barto A-presplit example"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Sutton and Barto A-presplit example

State aliasing demonstrates limits of gradient descent on Bellman error.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ca7dab6c6071|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-cf3c280d0c55|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Start in A₁ or A₂ equally, and alias them to one feature. The paths from each are deterministic, respectively through B and C, and look like the A-split from features alone. Semi-gradient TD produces the desired shared A estimate .5 and B,C values 1,0. With deterministic transitions BE equals TDE and residual gradients give B,C values .75,.25. · illustration · example = 11.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-3709eea4d145|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
