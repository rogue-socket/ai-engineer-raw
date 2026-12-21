---
type: kg-entity
kg_id: rl-history-markov-state
entity_kind: concept
aliases: ["Predictively sufficient Markov state"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Predictively sufficient Markov state

A summary of history that preserves every future test probability conditional on chosen actions.

## Outgoing

- **has constraint** For an incrementally updatable state, exact prediction of every one-step test suffices for every future test. · description · cost = Expanding all possible long paths can be exponentially expensive, and small approximate one-step errors accumulate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-d13632fe0dbc|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** f(h)=f(h′) ⇒ Pr(Oₜ₊₁=o∣Hₜ=h,Aₜ=a)=Pr(Oₜ₊₁=o∣Hₜ=h′,Aₜ=a) · definition · equation = 17.8 · condition = For all histories, next observations and actions and with a recursive state update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-0ad1bc7e0d7f|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** f(h)=f(h′) ⇒ p(τ∣h)=p(τ∣h′) for every predictive test τ · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-bc8effd0e3da|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-observation-action-history|Observation–action history]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-a303906ed65b|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-predictive-test|Predictive state test]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-cd43dcde472c|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-update-function|Recursive state-update function]] **produces** this entity · proposal · scope = The recursive construction is useful when it preserves enough information while staying compact. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-5e37e6850c14|Sutton and Barto · Frontiers (PDF 481–502)]]
