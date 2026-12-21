---
type: kg-entity
kg_id: rl-dram-benchmark
entity_kind: experiment
aliases: ["DRAM controller simulation benchmark"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/evaluation"]
---
# DRAM controller simulation benchmark

Comparative performance over nine simulated memory workloads.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] · reported · metric = Inverse execution time normalized to FR-FCFS · comparison = In-order scheduler, FR-FCFS, RL scheduler, and optimistic upper bound · scope = Simulation across nine applications. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3cddd68c5302|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** 19 percent average improvement · reported · baseline = FR-FCFS · range = 7–33% on nine simulated workloads · metric = Normalized inverse execution time · upper bound = The controller closed 27% of the gap to the unconstrained upper bound. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3235c99197d6|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
