---
type: kg-entity
kg_id: monte-carlo-rl
entity_kind: method
aliases: ["Monte Carlo reinforcement learning"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Monte Carlo reinforcement learning

Estimate policy values by averaging returns from complete sampled episodes.

## Outgoing

- **has value** V(Sₜ) ← V(Sₜ)+α[Gₜ−V(Sₜ)] · definition · equation = 6.1 · estimator = Constant-α Monte Carlo · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-33215c6d4354|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-953051ac8269|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-b7e2fd01db55|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-monte-carlo-state-independence|State-local Monte Carlo estimates]] · description · condition = Estimate a state from a sample of complete returns · consequence = No bootstrapping from neighboring value estimates and no need to estimate unrelated states. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2dade3ffe451|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0ecfe5bf423b|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** this entity · reported · scope = Evaluate the reinforcement-learned policy using outcomes and sparsely sampled positions from self-play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3c22f8233504|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/every-visit-monte-carlo|Every-visit Monte Carlo prediction]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f674c0a3bdfd|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/first-visit-monte-carlo|First-visit Monte Carlo prediction]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-b92428a5b4cd|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-03e6cc3e399c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **applies** this entity · description · scope = At each real decision, collect complete or truncated simulated trajectories from the current root and use their returns to update the tree. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-eb1688ac3915|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-batch-monte-carlo|Batch Monte Carlo prediction]] **implements** this entity · description · condition = Fixed experience, repeated small steps until convergence · objective = Minimum squared error against observed returns. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6d887ce51a34|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **supports** this entity · description · scope = Precompute auxiliary vectors while collecting the episode, then apply the update when the return is observed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-81273a8945b3|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **uses** this entity · description · condition = In the episodic case with λ=1 only the full return survives. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-cfb493cbd878|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **compares** this entity · description · scope = At λ=1 and even with episode-end updates, the correspondence for the discussed off-policy methods is in expected updates, rather than sample-by-sample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-40dd4553e661|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-9d3807956e06|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-49a7ee0073a1|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-1bbf077c80fa|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-cbaa2b8f2b09|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] **uses** this entity · illustration · sampling = Walk uniformly among adjacent grid points until hitting the wire boundary, then average the terminal heights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-171ec72cab06|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **implements** this entity · description · scope = At λ=1 traces preserve the discount. The online algorithm can learn before episode end and apply to discounted continuing tasks. Intermediate λ can balance speed, compute cost and imperfect state representations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d693d4be5b7c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
