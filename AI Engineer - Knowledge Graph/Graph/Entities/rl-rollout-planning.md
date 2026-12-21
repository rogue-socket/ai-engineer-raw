---
type: kg-entity
kg_id: rl-rollout-planning
entity_kind: method
aliases: ["Rollout planning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Rollout planning

Compare candidate actions via sampled follow-on returns from a base policy for the current decision.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · scope = Uses sampled cumulative rewards from a base policy for local action comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-667bef4e5243|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has constraint** More expensive rollout policies can reduce the number of simulated trajectories that fit the decision-time budget. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9f5356110c09|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** For each candidate first action from the present state, average returns of simulated trajectories generated thereafter by a rollout policy. Act using the highest estimated rollout value and repeat from the next state. Accuracy, simulation cost and the strength of the rollout policy trade off. · description · section = 8.10 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-1516eee22af8|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-8e6aaa3add02|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] **uses** this entity · reported · scope = A fast policy simulates beyond the leaf, and a separately learned value approximator also estimates it. At the root choose the most visited edge. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-43b42e9a81a6|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d890fa65aa7d|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
