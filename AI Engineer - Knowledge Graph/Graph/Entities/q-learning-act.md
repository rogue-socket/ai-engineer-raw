---
type: kg-entity
kg_id: q-learning-act
entity_kind: step
aliases: ["Take action under behavior policy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Take action under behavior policy

Choose and execute a behavior action, such as epsilon-greedy.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-237e04ca8e11|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · condition = Continue from the successor or start the next episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3510631f43b9|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-bfb062327f93|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
