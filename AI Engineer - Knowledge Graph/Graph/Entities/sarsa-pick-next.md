---
type: kg-entity
kg_id: sarsa-pick-next
entity_kind: step
aliases: ["Choose next action from the same policy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Choose next action from the same policy

Sample an action at the successor for the bootstrap target.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-83c0aa2dde29|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-7c15f1c7689d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-5ae595b3d057|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
