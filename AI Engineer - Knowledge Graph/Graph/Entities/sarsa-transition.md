---
type: kg-entity
kg_id: sarsa-transition
entity_kind: step
aliases: ["Execute action and observe transition"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Execute action and observe transition

Receive reward and successor state.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-7c15f1c7689d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick|Choose action under the current policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-aee394388488|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · condition = Episode continues; carry the chosen next action forward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-a64573cc0d46|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6d7cf07bf69b|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
