---
type: kg-entity
kg_id: prioritized-sweeping
entity_kind: method
aliases: ["Prioritized sweeping"]
tags: ["kg/method", "topic/rl-planning"]
---
# Prioritized sweeping

Queue large predicted changes and their predecessors to focus planning where changes propagate.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · mechanism = Prioritize predecessor updates by estimated impact; model can store empirical counts in stochastic settings. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d496cd13edf2|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** After a surprising transition, back up its value and expand the search backward to its modeled predecessors. Queue a pair whenever its absolute one-step update error exceeds θ. Pop the highest priority pair and recompute the priorities of its predecessors after updating it. · description · listing = Prioritized sweeping for a deterministic environment · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-10dd762ae891|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** For stochastic dynamics one can track transition counts and take a full expected backup. Computing per-transition probability-weighted small backups allows finer control of where computation is spent. Forward prioritization instead emphasizes states reachable from the current policy or state. · description · extension = Stochastic and forward-focused planning · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-bd31a6032e97|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · description · priority = Spend planning effort on predecessors with promising value changes instead of uniformly picking already observed pairs. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-1306988ce96a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rod-maneuvering|Prioritized sweeping for rod maneuvering]] **uses** this entity · illustration · example = 8.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-6b8b64b9e973|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sweeping-maze-test|Prioritized sweeping maze comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-a3302767ece1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
