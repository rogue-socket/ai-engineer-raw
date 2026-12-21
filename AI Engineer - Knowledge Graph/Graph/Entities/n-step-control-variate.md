---
type: kg-entity
kg_id: n-step-control-variate
entity_kind: method
aliases: ["Per-decision n-step control variate"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Per-decision n-step control variate

Recursively correct off-policy targets while centering on a bootstrap value to reduce variance.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-5ec1d47a9a8a|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₕ=Rₜ₊₁ + γ[ρₜ₊₁(Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)) + V̄ₕ₋₁(Sₜ₊₁)] · definition · equation = 7.14 · boundary = Bootstrap at h<T and take the last reward when the next state is terminal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-daa5fb232565|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₕ=ρₜ(Rₜ₊₁+γGₜ₊₁:ₕ)+(1−ρₜ)Vₕ₋₁(Sₜ); Gₕ:ₕ=Vₕ₋₁(Sₕ) · definition · equations = 7.12–7.13 · reason = The correction has zero mean under b and makes the update zero at a zero ratio rather than pushing the estimate toward zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-0285637094b1|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] · description · case = A zero ratio makes the target equal to the current estimate, cancelling the update. · scope = Correction is embedded in the return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a28ca38f11a1|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **uses** this entity · description · scope = Off-policy state- and action-value trace variants with importance sampling; variance limits remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-16223f18b4ef|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **uses** this entity · definition · scope = Off-policy Expected Sarsa(λ) with approximate action values. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e3544e4f7614|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] **uses** this entity · definition · scope = Derive a backward trace from the sum over forward updates. Approximation becomes exact for fixed value weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-ba72002236e2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
