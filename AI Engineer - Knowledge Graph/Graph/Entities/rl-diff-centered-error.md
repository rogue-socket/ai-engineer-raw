---
type: kg-entity
kg_id: rl-diff-centered-error
entity_kind: step
aliases: ["Compute reward-centered TD error"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Compute reward-centered TD error

Subtract average reward estimate and add the difference between successor and current action estimates.

## Outgoing

- **has value** δ = r − R̄ + q̂(s′,a′,w) − q̂(s,a,w) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-987e9740b471|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-07097207181b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-945b1aea18b9|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-8269f1e95b92|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
