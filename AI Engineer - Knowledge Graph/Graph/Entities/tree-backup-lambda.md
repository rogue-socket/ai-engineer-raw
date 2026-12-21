---
type: kg-entity
kg_id: tree-backup-lambda
entity_kind: method
aliases: ["Tree Backup(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Tree Backup(λ)

An off-policy λ-backup that weights sampled branches by their target-policy probabilities.

## Outgoing

- **has value** zₜ=γₜλₜπ(Aₜ∣Sₜ)zₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ) · definition · condition = Use the expectation-based TD error and the usual weight update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-f522fa589a10|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · scope = λ-return extension with branches weighted by target-policy probabilities. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-91b0305913f8|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · description · scope = Multiply by target action probability rather than by a ratio. Function approximation can still produce instability. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d9c061f76eb5|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
