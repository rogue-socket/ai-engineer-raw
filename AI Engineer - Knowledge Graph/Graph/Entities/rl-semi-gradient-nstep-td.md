---
type: kg-entity
kg_id: rl-semi-gradient-nstep-td
entity_kind: method
aliases: ["n-step semi-gradient TD"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# n-step semi-gradient TD

Fits value weights using an n-step prediction target while differentiating only the estimate at the updated state.

## Outgoing

- **has value** wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁); Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁) · definition · equations = 9.15–9.16 · listing = n-step semi-gradient TD · terminal = When the episode ends within n steps, use the complete return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-ec0e0530ece7|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-b181431786c1|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-acc56a4cca5d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3514d8c45cc6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
