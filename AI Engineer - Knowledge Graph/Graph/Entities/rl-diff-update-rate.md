---
type: kg-entity
kg_id: rl-diff-update-rate
entity_kind: step
aliases: ["Update average reward estimate"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update average reward estimate

Move the average-rate estimate using the TD error and its rate step size.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-21df912c7c88|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-07097207181b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-263d7459890b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
