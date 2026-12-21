---
type: kg-entity
kg_id: rl-ac-update-critic
entity_kind: step
aliases: ["Update value critic"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update value critic

Use the TD error times the gradient of the current value estimate.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-09082276fde9|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d427ed3b3e62|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-ee2e6c00abf6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
