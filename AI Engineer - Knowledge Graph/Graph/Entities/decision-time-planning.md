---
type: kg-entity
kg_id: decision-time-planning
entity_kind: method
aliases: ["Decision-time planning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Decision-time planning

Use model-guided computation to choose an action for the current state.

## Outgoing

- **has value** Background planning stores improving global estimates or policy parameters. Decision-time planning simulates from the present state, spends computation on its candidate actions, and can discard the temporary values after acting. · description · section = 8.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-5dad51a02762|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-937b13923611|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9ff95ddc2ce5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-heuristic-search|Heuristic search for action choice]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-ec1539986f54|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hippocampal-forward-sweeps|Hippocampal forward sweeps]] **supports** this entity · reported · scope = Decoded hippocampal activity at maze decisions represented future locations on possible paths. The planning interpretation remains an inference. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-53c8195f3888|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-8e6aaa3add02|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · scope = 2.0 and 2.1 added selective two-ply search; 3.0 and 3.1 added selective three-ply search to move selection. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3bb63f7abbd5|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
