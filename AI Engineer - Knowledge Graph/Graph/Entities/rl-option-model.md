---
type: kg-entity
kg_id: rl-option-model
entity_kind: model
aliases: ["Option model"]
tags: ["kg/model", "topic/reinforcement-learning"]
---
# Option model

Predicts cumulative reward and discounted termination outcomes from invoking an option.

## Outgoing

- **has value** p(s′∣s,ω)=Σ_{k=1}^∞γᵏ Pr{Sₖ=s′,τ=k ∣ S₀=s,A₀:k−1∼π_ω} · definition · equation = 17.3 · meaning = Discounted termination distribution; its mass can be below one. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-f72a6a307871|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** r(s,ω)=E[Σ_{j=0}^{τ−1}γʲRⱼ₊₁ ∣ S₀=s, A₀:τ−1∼π_ω, τ∼γ_ω] · definition · equation = 17.2 · meaning = Discounted reward to option termination · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-0acfb4574fc9|Sutton and Barto · Frontiers (PDF 481–502)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-c98b3b47ccd5|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · proposal · construction = Use reward as the cumulant for the reward model. For each destination state use a termination-weighted indicator as the transition cumulant. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-6f309d95b341|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-1e64f13f211c|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-average-option-exercise|Average reward option exercise]] **addresses** this entity · description · scope = Exercise 17.1 asks how discounted option models and averaging backups generalize to average reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-9158be916eb0|Sutton and Barto · Frontiers (PDF 481–502)]]
