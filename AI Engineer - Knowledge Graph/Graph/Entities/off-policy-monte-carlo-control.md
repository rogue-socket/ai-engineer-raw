---
type: kg-entity
kg_id: off-policy-monte-carlo-control
entity_kind: method
aliases: ["Off-policy Monte Carlo control"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Off-policy Monte Carlo control

Use a soft behavior policy, weighted episode-tail returns, and a greedy target policy.

## Outgoing

- **has value** The behavior policy is soft so all actions remain available for exploration as the target becomes greedy. · description · condition = Every state–action probability is positive. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f2492ab8aecd|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Update Q with the weighted return in reverse order and change π(Sₜ) to a consistently tie-broken greedy action. Break if Aₜ differs from it; otherwise W←W/b(Aₜ∣Sₜ). Only the episode tail that agrees with the target policy can be used. · description · listing = Off-policy MC control · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-9e25e55ec033|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2d1d9dbd0656|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-81935d8ba4fc|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
