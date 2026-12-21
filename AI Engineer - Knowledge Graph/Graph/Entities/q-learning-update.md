---
type: kg-entity
kg_id: q-learning-update
entity_kind: step
aliases: ["Update the visited pair"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update the visited pair

Adjust the current estimate toward the max-action target.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · condition = Continue from the successor or start the next episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3510631f43b9|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1504c2981637|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-ff04df8a6924|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
