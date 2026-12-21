---
type: kg-entity
kg_id: bandit-average-reward-baseline
entity_kind: artifact
aliases: ["Gradient bandit reward baseline"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/bandits"]
---
# Gradient bandit reward baseline

Action-independent reference reward used to center the gradient update.

## Outgoing

- **has value** In the reported empirical gradient-bandit results, the estimated baseline R̄ₜ included the reward Rₜ from the current step. · reported · scope = Chapter 2 experimental implementation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-da13329c3fd0|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** this entity · observation · figure = 2.5 · scope = When true values are shifted by +4, the mean baseline gives better optimal-arm rates than a zero baseline at α=.1 and .4. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-10267bd82331|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** this entity · definition · property = An action-independent baseline leaves the expected gradient unchanged. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-26d5985d6f92|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
