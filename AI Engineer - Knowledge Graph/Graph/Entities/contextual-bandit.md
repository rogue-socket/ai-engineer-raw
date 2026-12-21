---
type: kg-entity
kg_id: contextual-bandit
entity_kind: task
aliases: ["Contextual bandit"]
tags: ["kg/task", "topic/reinforcement-learning", "topic/bandits"]
---
# Contextual bandit

Observe current context before selecting an arm and improving immediate reward.

## Outgoing

- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · definition · scope = Context-conditioned immediate decisions; action selection does not drive a future state transition in this framing. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-7fce6a568e03|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · scope = The situation can affect the best action, but action affects the immediate reward only. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-0927246d756b|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **compares** this entity · reported · distinction = Greedy immediate click objective resembles contextual bandits. FQI targets repeated visits and longer-term effects. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a759bea21452|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
