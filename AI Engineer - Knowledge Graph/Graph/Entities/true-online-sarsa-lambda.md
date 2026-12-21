---
type: kg-entity
kg_id: true-online-sarsa-lambda
entity_kind: method
aliases: ["True online Sarsa(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# True online Sarsa(λ)

Action-value version of true online TD(λ) with state–action features.

## Outgoing

- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c351cc309b3a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-be3cb1b2d700|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · scope = Initialize zero trace and old action value at the start of each episode, and use state–action feature vectors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c373861dd8c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** this entity · observation · metric = Reward per episode over first 20 episodes and 100 runs. · result = True online outperformed regular accumulating and replacing-trace variants at favorable step sizes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-4df934100543|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
