---
type: kg-entity
kg_id: rl-td-gammon-board-encoder
entity_kind: implementation
aliases: ["TD-Gammon 198-input encoder"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/rl-case-studies"]
---
# TD-Gammon 198-input encoder

Represents positions through piece counts, bar and borne-off counts, and side to move.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** this entity · reported · features = Four units per side per point: first piece, at least two, at least three, and (n−3)/2 beyond three. Plus count on bar over two, count borne off over 15, and indicators of side to play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-78878d850a30|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
