---
type: kg-entity
kg_id: rl-heuristic-search
entity_kind: method
aliases: ["Heuristic search for action choice"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Heuristic search for action choice

Use deeper expected backups from successors with a heuristic value estimate on the boundary.

## Outgoing

- **has value** Apply a heuristic value estimate at leaf states and back up the values to decide at the root. Figure 8.9 shows a selective depth-first order of ten local one-step backups. More lookahead concentrates updates on likely downstream states and can improve decision quality. · description · figure = 8.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-3206dd630a4e|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-ec1539986f54|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
