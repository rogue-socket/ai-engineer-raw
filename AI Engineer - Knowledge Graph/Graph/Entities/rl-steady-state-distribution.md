---
type: kg-entity
kg_id: rl-steady-state-distribution
entity_kind: state
aliases: ["Stationary state distribution"]
tags: ["kg/state", "topic/reinforcement-learning"]
---
# Stationary state distribution

A state distribution invariant under the transition law induced by a policy.

## Outgoing

- **has value** μ_π(s′)=Σₛ μ_π(s)Σₐπ(a∣s)p(s′∣s,a) · definition · equation = 10.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-1a706a26f79c|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] **uses** this entity · definition · condition = For long-run policies using the policy’s steady-state distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-308e5ba9fb6e|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient-proof|Continuing policy gradient proof]] **uses** this entity · description · mechanism = Stationarity equates the successor distribution with μ. Thus the weighted current and next value gradients cancel. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-26a8a94791e4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-87f99b3dffa6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
