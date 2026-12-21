---
type: kg-entity
kg_id: go-board-environment
entity_kind: environment
aliases: ["Go board decision task"]
tags: ["kg/environment", "topic/rl-case-studies"]
---
# Go board decision task

Alternating placement of black and white stones on a grid with capture through loss of liberties and terminal area comparison.

## Outgoing

- **has value** About 250 choices per position and 150 moves per game versus about 35 and 80 in chess · reported · scope = The book emphasizes the difficulty of evaluating positions for truncated search, in addition to size. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-866580481c1c|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **runs in** this entity · reported · rules = 19×19 grid, area objective, capture when the opposing group has no empty adjacent liberties. Figure 16.5 shows two outcomes depending on who plays at X. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-840cf60b5985|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
