---
type: kg-entity
kg_id: rl-offline-nstep-random-walk-evaluation
entity_kind: experiment
aliases: ["Offline λ-return and n-step TD comparison"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/evaluation"]
---
# Offline λ-return and n-step TD comparison

Figure 12.3 compares error across bootstrapping settings in the 19-state random walk.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e55525546d18|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c63573042a7b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · metric = RMS error over the first ten episodes and all 19 states. · result = Intermediate bootstrapping best for both. The λ-return is slightly better at favorable settings and high α. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-bff32d6f7823|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
