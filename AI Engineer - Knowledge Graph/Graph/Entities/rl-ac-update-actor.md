---
type: kg-entity
kg_id: rl-ac-update-actor
entity_kind: step
aliases: ["Update policy actor"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update policy actor

Use the TD error times discounted eligibility of the sampled action.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · condition = Advance I ← γI and S ← S′, then repeat while the successor is nonterminal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d9eab8b972cc|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-33cc2deab2d8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-09082276fde9|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-55bc4434cd0f|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
