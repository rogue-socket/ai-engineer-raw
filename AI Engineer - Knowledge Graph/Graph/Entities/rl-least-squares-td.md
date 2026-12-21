---
type: kg-entity
kg_id: rl-least-squares-td
entity_kind: method
aliases: ["Least-squares TD"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Least-squares TD

Estimate the linear TD equation from data and solve for its fixed point rather than incrementing weights by a scalar step size.

## Outgoing

- **has value** Given H=Âₜ₋₁⁻¹, x=xₜ₋₁ and y=xₜ₋₁−γxₜ, update H←H−(Hx yᵀH)/(1+yᵀHx). · definition · equation = 9.22 · listing = LSTD · cost = O(d²) incrementally vs O(d³) for a fresh inverse and O(d) for linear semi-gradient TD. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-efaac3397cd9|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Âₜ=εI+Σₖ₌₀^{t−1}xₖ(xₖ−γxₖ₊₁)ᵀ; b̂ₜ=Σₖ₌₀^{t−1}Rₖ₊₁xₖ; wₜ=Âₜ⁻¹b̂ₜ · definition · equations = 9.20–9.21 · meaning = Estimate the TD fixed point directly from the empirical transition sums. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-def94b5d7db5|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · tradeoff = More data-efficient use of samples with higher per-step calculation cost. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0e7a31cb66d4|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-eec97472f97f|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
