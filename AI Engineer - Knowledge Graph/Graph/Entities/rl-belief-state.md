---
type: kg-entity
kg_id: rl-belief-state
entity_kind: state
aliases: ["POMDP belief state"]
tags: ["kg/state", "topic/reinforcement-learning"]
---
# POMDP belief state

The posterior distribution over latent states conditioned on interaction history.

## Outgoing

- **has value** u(s,a,o)[i]=[Σₓs[x]p(i,o∣x,a)]/[ΣₓΣₓ′s[x]p(x′,o∣x,a)] · definition · equation = 17.10 · condition = Observed o has positive conditional probability. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-31c4f2e507da|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pomdp|Partially observable Markov decision process]] **uses** this entity · definition · constraints = Bayesian update assumes a known model and trades tractable state dimension against potentially expensive inference. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-247978902cdd|Sutton and Barto · Frontiers (PDF 481–502)]]
