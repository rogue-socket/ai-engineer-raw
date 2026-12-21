---
type: kg-entity
kg_id: rl-importance-weight-variance
entity_kind: problem
aliases: ["Importance weight variance"]
tags: ["kg/problem", "topic/reinforcement-learning"]
---
# Importance weight variance

Noise added to an estimate by variable importance ratios, which can become large when trajectory probabilities differ.

## Outgoing

- **has value** Var[X] = E[X²] − E[X]²; E_b[(ρG)²] = 0.2 Σₖ₌₀^∞1.8ᵏ = ∞ · definition · derivation = Only all-left paths contribute. For k loops and one terminal left, probability is (0.5)^(k+1)·0.9^k·0.1 and squared weight is 2^(2k+2). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-284de4e7d2d1|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **mitigates** this entity · description · scope = Discounted returns with later independent ratios that add variance without changing the expected update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-bde90ce93f47|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **warns about** this entity · description · scope = Products of ratios can have high variance even with unit expectation. Averaging, control variates and normalization are approaches discussed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-f31032bcd2d1|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **warns about** this entity · description · status as of the text = Relative merits of competing methods and combinations with variance reduction remain open. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-c24678175fbf|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-importance-variance-counterexample|Infinite-variance importance-sampling example]] **validates** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-83b11a79f254|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
