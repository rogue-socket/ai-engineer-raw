---
type: kg-entity
kg_id: off-policy-monte-carlo-prediction
entity_kind: method
aliases: ["Off-policy Monte Carlo prediction"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Off-policy Monte Carlo prediction

Backward episode processing with weighted importance sampling to estimate a target policy’s action values.

## Outgoing

- **has value** Choose a behavior policy covering π, generate an episode, initialize G=0 and W=1, sweep backward while W≠0, update G, add W to the pair’s cumulative weight C, move Q toward return G by W/C, and multiply W by π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ). · description · listing = Off-policy MC prediction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-41eff4f8e4e5|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a284ce51c5e6|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0c8c509937a3|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
