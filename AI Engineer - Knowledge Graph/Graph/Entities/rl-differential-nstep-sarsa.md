---
type: kg-entity
kg_id: rl-differential-nstep-sarsa
entity_kind: method
aliases: ["Differential semi-gradient n-step Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Differential semi-gradient n-step Sarsa

Use n reward deviations and the later action prediction for continuing control.

## Outgoing

- **has value** Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿ(Rₜ₊ᵢ−R̄ₜ₊ₙ₋₁)+q̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); δₜ=Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁) · definition · equations = 10.14–10.15 · listing = Differential semi-gradient n-step Sarsa · updates = Use the delayed error to update both the baseline and the value weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-81b668d015e2|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-8514e87ffd63|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
