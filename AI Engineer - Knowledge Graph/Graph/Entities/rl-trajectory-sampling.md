---
type: kg-entity
kg_id: rl-trajectory-sampling
entity_kind: method
aliases: ["Trajectory sampling in planning"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Trajectory sampling in planning

Focus simulated updates on states and actions visited from relevant start states.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-cb98c9e3278f|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** The model uses two actions, b equally likely random successors for each pair, .1 probability of termination, and Gaussian rewards of mean 0 and variance 1. Figure 8.8 evaluates greedy start-state value against expected-backup count, with ε=.1 rollouts. On-policy planning leads initially, especially at b=1 and with 10,000 states, while uniform sweeps sometimes catch up or do better late. · illustration · figure = 8.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-5b8ba3bca411|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Uniform expected updates sweep all pairs, while on-policy sampling follows trajectories and visits the states emphasized by the policy. In the comparison, updates themselves remain expected, isolating where the updates occur. · description · section = 8.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f5be19f79143|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · description · tradeoff = Concentrates effort on likely states, with possible overinvestment in repeatedly traversed areas. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0bc2b5079ef1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-3b05bd30aaac|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
