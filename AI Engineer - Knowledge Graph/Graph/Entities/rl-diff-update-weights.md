---
type: kg-entity
kg_id: rl-diff-update-weights
entity_kind: step
aliases: ["Update differential action-value weights"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Update differential action-value weights

Apply the prediction gradient scaled by the differential TD error.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · condition = Continue online in the ongoing task. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-80602f9492b3|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-21df912c7c88|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-d62d5f8bcc92|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
