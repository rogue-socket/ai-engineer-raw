---
type: kg-entity
kg_id: rl-dram-scheduler
entity_kind: system
aliases: ["RL DRAM scheduler"]
tags: ["kg/system", "topic/reinforcement-learning"]
---
# RL DRAM scheduler

A simulated Sarsa controller chooses memory commands under real scheduling and resource constraints.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7ceeabb5d953|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has constraint** Feasible commands depend on resources and timing beyond the transaction features used to estimate value. · description · settings = Six integer state features, 32 hashed tilings × 256 16-bit action-value entries; ε=.05. Two five-stage pipelines calculated and compared action values in the proposed hardware. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-c72b9855b863|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-eacb4548e5b8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dram-row-locality|DRAM row locality]] · description · components = DRAM stores bits in cells requiring refresh. Activate opens a row into the buffer; read/write can reuse the open row. The controller acts on a transaction queue under timing constraints. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-1ea7b37f0b9b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-4dfb11521071|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-benchmark|DRAM controller simulation benchmark]] **evaluates** this entity · reported · metric = Inverse execution time normalized to FR-FCFS · comparison = In-order scheduler, FR-FCFS, RL scheduler, and optimistic upper bound · scope = Simulation across nine applications. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3cddd68c5302|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
