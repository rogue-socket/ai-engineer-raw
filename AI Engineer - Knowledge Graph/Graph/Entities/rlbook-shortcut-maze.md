---
type: kg-entity
kg_id: rlbook-shortcut-maze
entity_kind: environment
aliases: ["Shortcut maze"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Shortcut maze

A new shorter route opens while the known longer route remains viable.

## Outgoing

- **has value** At step 3000 a shorter route opens on the right without invalidating the existing left route. Ordinary Dyna-Q keeps using the old path. Dyna-Q+ discovers the shortcut. · illustration · example = 8.3 · figure = 8.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-ab8382af49a0|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **runs in** this entity · observation · condition = The shorter path opens after 3000 steps, without disturbing the known path · outcome = Regular Dyna-Q never switched to the shortcut in the reported test · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-11d819aa7bde|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-a37e28641d3c|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
