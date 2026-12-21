---
type: kg-entity
kg_id: rlbook-large-random-walk
entity_kind: experiment
aliases: ["Sutton and Barto 1,000-state random walk"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Sutton and Barto 1,000-state random walk

Illustrates state aggregation, bootstrap horizons and alternative feature bases in approximate prediction.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-cede436b566a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-c7acacb6fb15|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-aggregation|State aggregation]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-8e2c3b5d70ae|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Figure 9.2 shows the limiting one-step TD values are farther from the truth than the gradient Monte Carlo approximation with the same aggregate features. A separate comparison uses 20 groups of 50, 100 runs and the first ten episodes. Intermediate return lengths give the best early RMS error. · illustration · example = 9.2 · figure = 9.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e5d8b95d8927|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** The 1,000-state walk starts at 500 and samples uniformly from offsets −100 through −1 and +1 through +100. Offsets crossing an edge terminate with reward −1 on the left and +1 on the right. Other rewards are zero. Gradient Monte Carlo with ten groups of 100 states learns a constant within each group after 100,000 episodes at α=.00002. The start receives 1.37% of visits and either extreme roughly .0147%, so occupancy pulls edge-group estimates toward their more frequently visited members. · illustration · example = 9.1 · figure = 9.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-5bf2aa9c6601|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-00ea377c9a9a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
