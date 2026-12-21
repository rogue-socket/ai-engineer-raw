---
type: kg-entity
kg_id: k-armed-bandit
entity_kind: task
aliases: ["k-armed bandit"]
tags: ["kg/task", "topic/reinforcement-learning", "topic/bandits"]
---
# k-armed bandit

Repeatedly choose among k actions and receive a sampled reward from the chosen arm.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-7cadf4876d79|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Choose actions repeatedly to maximize expected total reward over a horizon. · description · scope = An exact exploration rule depends on value uncertainty and remaining time; theoretical guarantees can require prior knowledge or stationarity. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-4c485cef861f|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · condition = Each action has a stationary reward distribution in the initial formulation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-71e1397a863f|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-a8953d385611|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/constant-step-size-recency|Constant-step-size recency weighting]] **addresses** this entity · recommendation · scope = Nonstationary rewards. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-087cf8f84f6d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] **subtype of** this entity · definition · scope = Context-conditioned immediate decisions; action selection does not drive a future state transition in this framing. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-7fce6a568e03|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/learning-automata|Learning automata]] **addresses** this entity · reported · scope = Parallel developments touched statistics, learning automata, psychology, and economic models. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-7b15de8ae6b1|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-52869869abf9|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
