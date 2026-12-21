---
type: kg-entity
kg_id: asynchronous-rl-dp
entity_kind: method
aliases: ["Asynchronous dynamic programming"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Asynchronous dynamic programming

Update selected states in place without requiring a complete synchronized sweep.

## Outgoing

- **has constraint** In the undiscounted episodic case, some update orders fail to converge. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-faeb121bd669|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** In-place updates can occur in any suitable order and focus on states visited by an acting agent. This can improve decisions before a full sweep, even where total computation remains large. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-1f06bc73d5d7|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-79ebf0c63a10|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/real-time-dynamic-programming|Real-time dynamic programming]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9921d86c87d1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
