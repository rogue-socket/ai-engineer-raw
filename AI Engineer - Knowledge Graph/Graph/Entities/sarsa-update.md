---
type: kg-entity
kg_id: sarsa-update
entity_kind: step
aliases: ["Update current state–action pair"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update current state–action pair

Use reward plus discounted value of the sampled next pair, with terminal bootstrap zero.

## Outgoing

- **has value** Q(s,a) ← Q(s,a) + α[r + γQ(s′,a′) − Q(s,a)] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9fad535ffe28|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · condition = Episode continues; carry the chosen next action forward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-a64573cc0d46|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-83c0aa2dde29|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-d66fa2fa2236|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
