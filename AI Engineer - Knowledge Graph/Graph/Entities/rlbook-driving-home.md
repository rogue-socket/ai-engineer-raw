---
type: kg-entity
kg_id: rlbook-driving-home
entity_kind: artifact
aliases: ["Driving home prediction example"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Driving home prediction example

Illustrates why TD revises total-time predictions as new information arrives.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-49a7ee0073a1|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-eb376dc51e84|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · illustration · prediction = TD revises leave-office estimates when a traffic jam raises the estimated time remaining. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-07be11a966ab|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Elapsed / time-to-go / predicted total, in minutes, across the six states are (0,30,30), (5,35,40), (20,15,35), (30,10,40), (40,3,43), (43,0,43). Elapsed times are rewards here. The completed return after exiting the highway is 23, so the Monte Carlo error is +8 and the update at α=.5 is +4. · illustration · example = 6.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-696ac38efd1c|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Figure 6.1 contrasts updates toward final time 43 with online updates toward the next prediction, such as 30→40 at the first transition and 40→35 at the second. TD still updates when the journey is unfinished. · illustration · figure = 6.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-25e3f8a50890|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
