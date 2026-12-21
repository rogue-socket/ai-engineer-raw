---
type: kg-entity
kg_id: rl-td-fixed-point
entity_kind: concept
aliases: ["Linear TD fixed point"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Linear TD fixed point

Weight vector solving the expected linear semi-gradient TD update equation A w = b.

## Outgoing

- **has value** E[wₜ₊₁∣wₜ]=(I−αA)wₜ+αb; A=XᵀD(I−γP)X; 1ᵀD(I−γP)=(1−γ)μᵀ · definition · equation = 9.13 and convergence proof · condition = Continuing on-policy discounted case with full-column-rank features and strictly positive stationary weights. · reason = Positive column and row sums with nonpositive off-diagonals give positive definiteness. Probability-one convergence also requires step-size and technical conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-1c0e3e77e45a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** PBE(w_TD) = 0 · definition · condition = Linear value approximation in the stated setting · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1847dc4d0a79|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** VE(w_TD) ≤ min_w VE(w)/(1−γ) · definition · equation = 9.14 · condition = Continuing on-policy linear TD. Other standard settings use related bounds. · tradeoff = Bootstrapping reduces variance but the error factor can be large as γ approaches 1. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0b868c8040eb|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** w_TD = A⁻¹b when A is invertible · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-adb9430327c5|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γwₜᵀxₜ₊₁−wₜᵀxₜ]xₜ; E[wₜ₊₁∣wₜ]=wₜ+α(b−Awₜ); b=E[Rₜ₊₁xₜ], A=E[xₜ(xₜ−γxₜ₊₁)ᵀ], w_TD=A⁻¹b · definition · equations = 9.9–9.12 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-de93c355dccd|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **uses** this entity · description · scope = In the linear case, the PBE is zero at the TD fixed point under the chapter's solvable conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-2bc7d1a6b064|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **optimizes** this entity · description · tradeoff = More data-efficient use of samples with higher per-step calculation cost. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0e7a31cb66d4|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-eec97472f97f|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **has outcome** this entity · description · scope = Linear on-policy TD(0) with its regularity conditions. The required state-update distribution matters. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-bd96d1452a2a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
