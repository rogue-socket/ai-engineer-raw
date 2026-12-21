---
type: kg-entity
kg_id: dp-policy-improve
entity_kind: step
aliases: ["Make a greedy policy improvement"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Make a greedy policy improvement

Compare actions via one-step lookahead values.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-209ca0e1fdc5|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-32934084ffc2|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-17c3750a0a60|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
