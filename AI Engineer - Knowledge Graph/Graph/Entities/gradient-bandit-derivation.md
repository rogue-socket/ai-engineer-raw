---
type: kg-entity
kg_id: gradient-bandit-derivation
entity_kind: artifact
aliases: ["Gradient bandit derivation"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/bandits"]
---
# Gradient bandit derivation

Differentiates the expected reward under a softmax and substitutes a sampled reward.

## Outgoing

- **has value** ∂E[Rₜ]/∂Hₜ(a)=Σₓ(q*(x)−Bₜ)∂πₜ(x)/∂Hₜ(a)=E[(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a))] · definition · scope = Baseline vanishes since probability derivatives sum to zero; convert the sum to an expectation by multiplying and dividing by action probability and use the reward as an unbiased observation of its action mean. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-3e7bb902eec5|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** ∂πₜ(x)/∂Hₜ(a)=πₜ(x)[1{a=x}−πₜ(a)] · definition · scope = Quotient rule on the exponential numerator and partition sum. Action-independent baselines preserve the expected gradient. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-d161fcbf9ce2|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-43b606b3dab9|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
