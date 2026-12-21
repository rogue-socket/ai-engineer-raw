---
type: kg-entity
kg_id: rl-on-policy-state-distribution
entity_kind: concept
aliases: ["On-policy state distribution"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# On-policy state distribution

Long-run state occupancy in continuing settings or normalized expected state visitation in episodic tasks.

## Outgoing

- **has value** Use stationary occupancy in continuing tasks and normalized expected visits in episodic tasks. Discounting can recast occupancy with stochastic termination. Mean squared value error specifies the ideal global minimum, though many methods guarantee only a local optimum or a bounded error. · description · section = 9.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-f2b38964d5c5|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-episode-occupancy|Episodic state occupancy]] · definition · source = Initial state distribution plus incoming transition flows · discounting = Treat γ as survival probability when shaping the discounted occupancy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-6694656d7c3e|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **evaluates** this entity · illustration · outcome = Changing the update distribution from uniform to on-policy in the DP example yields convergence with the on-policy error bound. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-d789944daa52|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **uses** this entity · description · tradeoff = Concentrates effort on likely states, with possible overinvestment in repeatedly traversed areas. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0bc2b5079ef1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] **uses** this entity · description · scope = Projection uses the chosen weighting distribution μ, which need not be the target occupancy in off-policy problems. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-4f69bb67c43f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3f7840cfa769|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
