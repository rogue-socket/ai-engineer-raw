---
type: kg-entity
kg_id: dp-policy-check-stable
entity_kind: step
aliases: ["Check for a stable policy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Check for a stable policy

Repeat if a meaningful policy change remains; otherwise return the solved policy and value table.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · condition = The policy changed and requires evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-039a19f2a621|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-209ca0e1fdc5|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-f2bb0013cb96|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
