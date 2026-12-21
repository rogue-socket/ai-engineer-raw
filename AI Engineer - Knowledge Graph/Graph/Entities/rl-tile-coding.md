---
type: kg-entity
kg_id: rl-tile-coding
entity_kind: method
aliases: ["Tile coding"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Tile coding

Use multiple overlapping partitions, with one binary active feature per tiling.

## Outgoing

- **has value** Each tiling partitions the state space and contributes exactly one active tile. Figure 9.9 shows a two-dimensional point represented by four active features from four tilings. Only active weights need to be stored or summed during evaluation and update. · description · figure = 9.9 · step size = Scale by the reciprocal of the number of active tiles. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-6c97b5c8d00d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** In Figure 9.10, 50 offset tilings reduce root VE faster than a single tiling on the random walk. In Figure 9.11 uniform offsets produce directional artifacts, whereas asymmetric offsets yield more homogeneous generalization. For n tilings of width w, the offset unit is w/n. · illustration · figures = 9.10–9.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-59a0d66ea36e|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Use irregular tiles or stripes when prior information suggests anisotropy or varying resolution. Include separate low-dimensional tilings to limit feature growth. Hash tile indices to share finite memory, trading capacity against unintended collisions. · description · figure = 9.12 · implementation = Tile geometry, subsets of dimensions, and hashing · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-84fea9bb30d1|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-31af38cbdb44|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · description · mechanism = Each offset tiling contributes one active feature. Generalization depends on tiles shared and can vary with offsets. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a0c8a1605044|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-4dfb11521071|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-step-size|Feature-dependent step size]] **uses** this entity · illustration · example = 56 independent stripe tilings and 42 pairwise tilings give 98 active features. A target time constant of about 10 examples motivates α approximately 1/(10×98). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3f4529482a00|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-6f2dd430a3b3|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-0495829d65ab|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
