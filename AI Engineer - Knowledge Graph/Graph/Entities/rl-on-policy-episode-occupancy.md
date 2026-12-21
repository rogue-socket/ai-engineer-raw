---
type: kg-entity
kg_id: rl-on-policy-episode-occupancy
entity_kind: metric
aliases: ["Episodic state occupancy"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# Episodic state occupancy

Expected visits in one episode, normalized over states to form an on-policy distribution.

## Outgoing

- **has value** η(s)=h(s)+Σₛ̄η(s̄)Σₐπ(a∣s̄)p(s∣s̄,a); μ(s)=η(s)/Σₛ′η(s′) · definition · equations = 9.2–9.3 · definitions = h is the start distribution and η is expected visits per episode. · discount = Multiply the inflow term by γ to treat discount as termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a99c93b2dcd7|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] **uses** this entity · description · mechanism = Repeated unrolling makes successor terms weighted by k-step transition probabilities. Their sum is expected occupancy, which normalizes to μ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-6b93204a526b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] **uses** this entity · definition · source = Initial state distribution plus incoming transition flows · discounting = Treat γ as survival probability when shaping the discounted occupancy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-6694656d7c3e|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
