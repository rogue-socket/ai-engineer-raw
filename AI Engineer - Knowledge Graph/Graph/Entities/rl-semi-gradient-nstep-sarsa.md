---
type: kg-entity
kg_id: rl-semi-gradient-nstep-sarsa
entity_kind: method
aliases: ["Episodic semi-gradient n-step Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Episodic semi-gradient n-step Sarsa

Apply semi-gradient descent to a bootstrapped return with n observed rewards.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3924c08db74d|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿq̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁)]∇q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁) · definition · equations = 10.4–10.5 · listing = Episodic semi-gradient n-step Sarsa · boundary = Complete the delayed updates after termination using the actual truncated return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-5a64a0d662fb|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · settings = Tile coding with eight tilings; n=8 learned faster and reached better asymptotic performance than n=1 in the reported comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-0095a4e5c1c9|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-b3d280c844bc|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
