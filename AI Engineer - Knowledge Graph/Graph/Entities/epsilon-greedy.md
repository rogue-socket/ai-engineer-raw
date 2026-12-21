---
type: kg-entity
kg_id: epsilon-greedy
entity_kind: method
aliases: ["Epsilon-greedy action selection"]
tags: ["kg/method", "topic/bandits"]
---
# Epsilon-greedy action selection

With probability epsilon choose uniformly at random; otherwise choose greedily with tie handling.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-3f5d48d460e4|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · definition · condition = Greedy selection with probability 1−ε, otherwise sample an action uniformly. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-6e137a3a58d4|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9630f9747358|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-59a43942e523|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** this entity · observation · figure = 2.2 · metric = Mean reward and percent selecting the true best arm · result = Greedy rises quickly but can become stuck. ε=.1 has larger reward and optimal-arm frequency over the displayed horizon than ε=.01, which continues improving. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-58e7efacba70|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] **compares** this entity · description · scope = Learned preferences can approach determinism or learn a specific stochastic mix; fixed ε soaks up probability and argmax switches can be discontinuous. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-365330680ce6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
