---
type: kg-entity
kg_id: semi-gradient-td
entity_kind: method
aliases: ["Semi-gradient TD"]
tags: ["kg/method", "topic/rl-function-approximation"]
---
# Semi-gradient TD

Obtain the bootstrap target from current weights and differentiate the prediction term only.

## Outgoing

- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · scope = Linear on-policy TD(0) with its regularity conditions. The required state-update distribution matters. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-bd96d1452a2a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** A bootstrapped target also depends on weights. Differentiate only the current estimate and treat the target as fixed. The tabular-style TD loop uses the sampled reward and successor, with terminal estimate zero, for continual online learning. · description · listing = Semi-gradient TD(0) · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-7e33b11723d0|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** w ← w + α[U − v̂(s,w)]∇_w v̂(s,w) · definition · condition = Semi-gradient when U uses an estimated value based on the same weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-06c117d4d138|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-6ca7a0024a31|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-858585d18de0|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · description · limitation = The target depends on current weights, but the update omits its derivative. Linear on-policy convergence is a separate result from true SGD. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-2a5f1c14aeb8|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-b181431786c1|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **subtype of** this entity · reported · history = The first semi-gradient example was linear TD(λ), Sutton 1988; the book distinguishes subsequent action-value importance-sampling forms attributed to Precup, Sutton and Singh 2000. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-33e35d116849|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
