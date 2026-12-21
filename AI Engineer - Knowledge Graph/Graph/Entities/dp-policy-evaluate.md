---
type: kg-entity
kg_id: dp-policy-evaluate
entity_kind: step
aliases: ["Evaluate the fixed policy"]
tags: ["kg/step", "topic/evaluation"]
---
# Evaluate the fixed policy

Iterate expected updates for the current policy.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-32934084ffc2|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · condition = The policy changed and requires evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-039a19f2a621|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-init|Initialize a policy and value table]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-a361646df39f|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-d7990ddc95fc|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
