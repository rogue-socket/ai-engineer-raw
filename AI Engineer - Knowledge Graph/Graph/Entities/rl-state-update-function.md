---
type: kg-entity
kg_id: rl-state-update-function
entity_kind: implementation
aliases: ["Recursive state-update function"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# Recursive state-update function

Produces the next internal state from current state, action and next observation.

## Outgoing

- **has value** Sₜ₊₁=u(Sₜ,Aₜ,Oₜ₊₁) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-500205445ea9|Sutton and Barto · Frontiers (PDF 481–502)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] · proposal · scope = The recursive construction is useful when it preserves enough information while staying compact. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-5e37e6850c14|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-construction-architecture|Agent architecture for partial observation]] **uses** this entity · illustration · flow = Combine last action and next observation to form state; state feeds the policy, value function and planner. Action, reward and state train the model; the planner can run outside the interaction cadence. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-04dc54a63964|Sutton and Barto · Frontiers (PDF 481–502)]]
