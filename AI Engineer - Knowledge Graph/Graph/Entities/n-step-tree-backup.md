---
type: kg-entity
kg_id: n-step-tree-backup
entity_kind: method
aliases: ["n-step tree backup"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# n-step tree backup

Follow the sampled spine and weight off-spine action value leaves by the target policy without a full importance ratio.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · mechanism = Back up sampled successors and the known action-policy probabilities of side branches; no full sampling ratio. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-6a630d3d6a39|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₜ₊ₙ = Rₜ₊₁ + γΣₐ≠Aₜ₊₁π(a∣Sₜ₊₁)Qₜ₊ₙ₋₁(Sₜ₊₁,a) + γπ(Aₜ₊₁∣Sₜ₊₁)Gₜ₊₁:ₜ₊ₙ · definition · equations = 7.15–7.16 · boundary = Use the one-step expectation or last terminal reward at the leaf, then update as in n-step Sarsa. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a1c40ccc3ca1|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₜ₊ₙ=q̂(Sₜ,Aₜ,w)+Σₖ₌ₜ^{t+n−1}δₖ∏ᵢ₌ₜ₊₁ᵏγπ(Aᵢ∣Sᵢ); w′=w+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w) · definition · equations = 11.7–11.8 · variant = Semi-gradient tree backup with expectation-based TD errors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1660847b02a2|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Initialize the tail by the terminal reward or one-step expected target, back up to τ with target-weighted sampled and unsampled branches, and update the eligible pair. · description · listing = n-step Tree Backup · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-db1e18937b31|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** The three-step diagram expands only the sampled action branch at each successor and bootstraps the values of all other actions. Target probabilities weight the branches, with no division by behavior probabilities. · description · diagram = Three-step tree backup · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-6b3bbbee7834|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **compares** this entity · description · role = The expectation-based endpoint of the mix can be selected separately at each step. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-d15714eb570e|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **supports** this entity · description · condition = All σ values set to zero gives the expectation end of the interpolation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b924a13874c6|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/tree-backup-lambda|Tree Backup(λ)]] **subtype of** this entity · description · scope = λ-return extension with branches weighted by target-policy probabilities. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-91b0305913f8|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
