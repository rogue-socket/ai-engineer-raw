---
type: kg-entity
kg_id: n-step-sarsa
entity_kind: method
aliases: ["n-step Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# n-step Sarsa

Use n-step reward prefix and sampled successor action-value from the policy used for behavior.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-rl|On-policy reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-651e350c6c9c|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Choose and store successor actions while the episode runs. Update the eligible pair using the n-step target and, for control, make its policy ε-greedy. A positive terminal reward in Figure 7.4 strengthens one predecessor action for n=1 and the last n predecessor actions for n=10. · description · listing = n-step Sarsa · figure = 7.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-746662529758|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿQₜ₊ₙ₋₁(Sₜ₊ₙ,Aₜ₊ₙ); Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Gₜ:ₜ₊ₙ−Q(Sₜ,Aₜ)] · definition · equations = 7.4–7.5 · figure = 7.3 · condition = Sample actions on-policy for Sarsa. Expected Sarsa averages at the final branch. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-cab1a6f7d2c3|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-8443fb030669|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **supports** this entity · description · condition = σ=1 gives sampling; off-policy formulation uses the book's corrected n-step return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-5227d87fe265|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gridworld-credit-assignment-example|Gridworld trace credit assignment]] **compares** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-50f6cb279f24|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e15e247f5691|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
