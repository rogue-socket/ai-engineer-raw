---
type: kg-entity
kg_id: q-learning-target
entity_kind: step
aliases: ["Compute max-action target"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Compute max-action target

Use reward plus the largest discounted successor action value.

## Outgoing

- **has value** r + γ max_a′ Q(s′,a′) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9c9cb66522aa|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1504c2981637|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-237e04ca8e11|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-e2d124e4bdf5|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
