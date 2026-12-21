---
type: kg-entity
kg_id: rl-diff-act
entity_kind: step
aliases: ["Sample on-policy action and transition"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Sample on-policy action and transition

Observe reward, next state and an action chosen according to the same control policy.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-945b1aea18b9|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · condition = Continue online in the ongoing task. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-80602f9492b3|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3b18c90dca91|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
