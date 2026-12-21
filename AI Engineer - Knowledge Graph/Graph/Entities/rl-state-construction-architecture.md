---
type: kg-entity
kg_id: rl-state-construction-architecture
entity_kind: system
aliases: ["Agent architecture for partial observation"]
tags: ["kg/system", "topic/reinforcement-learning", "topic/software-design"]
---
# Agent architecture for partial observation

A conceptual agent composes a state updater, policy, value function, learned model and planner.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-update-function|Recursive state-update function]] · illustration · flow = Combine last action and next observation to form state; state feeds the policy, value function and planner. Action, reward and state train the model; the planner can run outside the interaction cadence. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-04dc54a63964|Sutton and Barto · Frontiers (PDF 481–502)]]
