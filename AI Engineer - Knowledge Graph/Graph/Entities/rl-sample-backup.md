---
type: kg-entity
kg_id: rl-sample-backup
entity_kind: method
aliases: ["Sampled reinforcement learning backup"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Sampled reinforcement learning backup

Use one actual or simulated sampled successor in the update.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] · description · tradeoff = A full expected update removes sampling error but costs more at large branching factor. A sample can be completed within a smaller fixed budget. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9a2e1c8a5a0c|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Q(s,a) ← Q(s,a)+α[R+γmaxₐ′Q(S′,a′)−Q(s,a)] · definition · equation = 8.2 · condition = Draw the successor and reward from the model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-cf83f8dbf314|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** The simulated comparison has b equiprobable successors. One expected update costs b successor computations, while after t samples the depicted normalized RMS term is √[(b−1)/(bt)]. Sampling is particularly competitive when b is large and updates can be spread across many pairs. · description · figure = 8.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-017709bf31a6|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7551e2ccd9b1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-c6adda9013de|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
