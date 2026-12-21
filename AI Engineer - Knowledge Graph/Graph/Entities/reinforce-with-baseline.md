---
type: kg-entity
kg_id: reinforce-with-baseline
entity_kind: method
aliases: ["REINFORCE with baseline"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# REINFORCE with baseline

Monte Carlo policy gradient using an action-independent baseline with its own learned weights.

## Outgoing

- **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · observation · setting = Short-corridor experiment; adding a baseline sped learning in the reported setting. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-a69f32a24f80|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** δ=Gₜ−v̂(Sₜ,w); w←w+αʷδ∇v̂(Sₜ,w); θ←θ+αᶿγᵗδ∇ ln π(Aₜ∣Sₜ,θ) · definition · scope = Discounted episodic case · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-f9cf8ebd8e51|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** θₜ₊₁=θₜ+α[Gₜ−b(Sₜ)]∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equation = 13.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-cff19314bf89|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-variance|Policy gradient estimator variance]] · description · scope = A suitable action-independent baseline can lower the variance of the score-function update. The expected gradient stays the same. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-65f149be745e|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-abd9f39d0631|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-dependent-policy-baseline|State-dependent policy-gradient baseline]] · definition · constraint = Must be independent of sampled action at the given state to preserve the expected gradient. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-972ee22c5ff4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-short-corridor-reinforce-comparison|REINFORCE short-corridor comparison]] **compares** this entity · observation · measurement = Episode return averaged across 100 runs, with good step sizes as plotted. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-675f29e4b78b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
