---
type: kg-entity
kg_id: q-sigma
entity_kind: method
aliases: ["n-step Q(σ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# n-step Q(σ)

Mix sampling and expectation at each decision within a multi-step target.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · role = The expectation-based endpoint of the mix can be selected separately at each step. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-d15714eb570e|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₕ = Rₜ₊₁ + γ[σₜ₊₁ρₜ₊₁+(1−σₜ₊₁)π(Aₜ₊₁∣Sₜ₊₁)] [Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)] + γV̄ₕ₋₁(Sₜ₊₁) · definition · equation = 7.17 · figure = 7.5 · endpoints = σ=1 samples the action, σ=0 takes its expectation. Letting σ vary by time gives mixed backups. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-996c093c2491|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Store successor actions, σ and ratios while sampling under b. Sweep backward from min(t+1,T) to τ+1, setting G to the last reward upon termination or applying the hybrid recursion, then update Q(Sτ,Aτ). · description · listing = Off-policy n-step Q(σ) · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-f1ded1c874ae|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] · description · condition = σ=1 gives sampling; off-policy formulation uses the book's corrected n-step return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-5227d87fe265|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · condition = All σ values set to zero gives the expectation end of the interpolation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b924a13874c6|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
