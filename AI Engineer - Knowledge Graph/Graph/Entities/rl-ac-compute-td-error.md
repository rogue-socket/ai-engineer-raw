---
type: kg-entity
kg_id: rl-ac-compute-td-error
entity_kind: step
aliases: ["Compute actor–critic TD error"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Compute actor–critic TD error

Combine reward and discounted successor value and subtract current value.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d427ed3b3e62|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-440fb88bede4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d5d2357d6ab8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
