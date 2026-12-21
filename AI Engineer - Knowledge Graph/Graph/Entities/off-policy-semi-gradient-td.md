---
type: kg-entity
kg_id: off-policy-semi-gradient-td
entity_kind: method
aliases: ["Off-policy semi-gradient TD"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Off-policy semi-gradient TD

Use behavior data, typically with importance ratios for sampled target choices, and a semi-gradient parameter update.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-717a7ef3996e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1150e956da0e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** For n-step Sarsa use w′=w+α(∏ᵢ₌₁ⁿρₜ₊ᵢ)[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w). · definition · equation = 11.6 · boundary = Set ratios after termination to one and use the complete return when the horizon reaches T. The differential case subtracts the time-indexed average reward for each step. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-0c81490ebaa8|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); δₜ=Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)q̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ) · definition · equation = 11.5 · variant = Semi-gradient Expected Sarsa. The continuing version uses Rₜ₊₁−R̄ₜ and γ=1. · ratio = The one sampled initial action is conditioned on, and the successor action is averaged. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-e3d18cd1d6ce|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** ρₜ=π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ); wₜ₊₁=wₜ+αρₜδₜ∇v̂(Sₜ,wₜ) · definition · equations = 11.1–11.4 · targets = Use reward plus discounted successor estimate in episodic tasks, or differential reward plus undiscounted successor estimate in average-reward tasks. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-5bd8a1468b7f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · scope = A one-step ratio corrects the update target; it does not by itself correct the distribution of visited states. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-0066e050f256|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-distribution-mismatch|Off-policy update distribution mismatch]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-6506ebe8c82d|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **evaluates** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ab74aa67ae04|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **warns about** this entity · description · contrast = Projected Bellman error can be optimized with auxiliary Gradient-TD weights. Emphasis instead reweights state updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8a81ef32fe26|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-weight-expansion-counterexample|Single-weight off-policy divergence example]] **evaluates** this entity · illustration · multiplier = 1+α(2γ−1) · condition = The same update is repeated with no compensatory state updates, even though its ratio equals one. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ab7afc298d4f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
