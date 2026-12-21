---
type: kg-entity
kg_id: td-bootstrap
entity_kind: method
aliases: ["Bootstrapping in reinforcement learning"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Bootstrapping in reinforcement learning

Use estimated future values as a component of the current update target.

## Outgoing

- **has value** vπ(s)=Eπ[Gₜ∣Sₜ=s]=Eπ[Rₜ₊₁+γGₜ₊₁∣Sₜ=s]=Eπ[Rₜ₊₁+γvπ(Sₜ₊₁)∣Sₜ=s] · definition · equations = 6.3–6.4 · contrast = MC samples a completed return. DP takes the model expectation of the bootstrapped target. TD samples the bootstrapped target. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-a57c824fd505|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1150e956da0e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-37cb45a79067|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **uses** this entity · description · limitation = The target depends on current weights, but the update omits its derivative. Linear on-policy convergence is a separate result from true SGD. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-2a5f1c14aeb8|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-db8b266e2c0b|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
