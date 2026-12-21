---
type: kg-entity
kg_id: weighted-importance-sampling
entity_kind: method
aliases: ["Weighted importance sampling"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Weighted importance sampling

Divide summed weighted returns by the sum of weights, falling back to zero if no positive weight exists.

## Outgoing

- **has value** V(s) = (Σₜ∈T(s) ρₜ:T(t)−1 Gₜ)/(Σₜ∈T(s) ρₜ:T(t)−1) · definition · equation = 5.6 · zero denominator = Estimate zero · bias = Ordinary first-visit is unbiased. Weighted first-visit bias tends to zero. · variance = The weighted estimate's variance tends to zero when returns are bounded, even if the ratios have infinite variance. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d1cef0aabb00|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f6ce2cf901f6|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-04198e9348da|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-caa9da8e71ff|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-81935d8ba4fc|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-prediction|Off-policy Monte Carlo prediction]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0c8c509937a3|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-1d3882dc5546|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-58d6ac1040d4|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
