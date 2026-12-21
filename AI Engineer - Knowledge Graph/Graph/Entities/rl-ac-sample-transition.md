---
type: kg-entity
kg_id: rl-ac-sample-transition
entity_kind: step
aliases: ["Sample a policy transition"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Sample a policy transition

Sample from the actor and observe next reward and state.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-440fb88bede4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · condition = Advance I ← γI and S ← S′, then repeat while the successor is nonterminal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d9eab8b972cc|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-07ff3e61e0d8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
