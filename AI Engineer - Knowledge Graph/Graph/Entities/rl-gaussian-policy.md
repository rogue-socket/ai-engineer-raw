---
type: kg-entity
kg_id: rl-gaussian-policy
entity_kind: implementation
aliases: ["Gaussian continuous-action policy"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Gaussian continuous-action policy

Samples a continuous scalar action using a parameterized mean and positive standard deviation.

## Outgoing

- **has value** Williams 1987 and 1992 · reported · scope = Early treatment of continuous actions credited by the book; the source separately records the plot's attribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d58c65c18a28|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** μ(s,θ)=θ_μᵀx_μ(s); σ(s,θ)=exp(θ_σᵀx_σ(s)) · definition · equation = 13.20 · reason = Exponentiating the scale parameter keeps the standard deviation positive. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d4b84c69313a|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** π(a∣s,θ)=[σ(s,θ)√(2π)]⁻¹ exp[−(a−μ(s,θ))²/(2σ(s,θ)²)] · definition · equations = 13.18 and 13.19 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-78b7dcaa06e6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-4d1478a77753|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · description · scope = The density is normalized over continuous actions and does not give the probability of an exact single action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-3da1ed03b6c0|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
