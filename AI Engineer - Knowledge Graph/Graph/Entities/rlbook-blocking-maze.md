---
type: kg-entity
kg_id: rlbook-blocking-maze
entity_kind: environment
aliases: ["Blocking maze"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Blocking maze

The original short route closes, forcing its replacement by a longer route.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] · observation · outcome = Both agents pause in cumulative reward and eventually find the new route · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f304bdece584|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · observation · change = Original short path is blocked after 1000 time steps · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-79b55c9c4014|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** At step 1000, a barrier blocks the formerly short route and opens a passage on the other side. The cumulative-reward curves show a flat period while the agents find the new route. Dyna-Q+ recovers sooner and draws more reward. · illustration · example = 8.2 · figure = 8.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d4a07e4e42cd|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7d3c0e525186|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
