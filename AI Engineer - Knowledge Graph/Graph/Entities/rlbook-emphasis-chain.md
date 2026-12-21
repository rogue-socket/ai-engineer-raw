---
type: kg-entity
kg_id: rlbook-emphasis-chain
entity_kind: experiment
aliases: ["Interest and emphasis on a four-state chain"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Interest and emphasis on a four-state chain

An example where the prediction objective prioritizes a start state and follows its bootstrap dependencies.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-35812d1736f3|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3514d8c45cc6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Four states of values 4,3,2,1 share weights in consecutive pairs. Ordinary gradient MC and two-step TD yield (3.5,1.5). Emphasized MC fits the first state at 4 and leaves the second weight untouched. Emphasized two-step TD yields (4,2) by emphasizing the first state and its bootstrap successor. · illustration · example = 9.4 · interest vector = [1,0,0,0] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-c10e02adc7e8|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] · illustration · example = 9.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-7b13d7e1298f|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
