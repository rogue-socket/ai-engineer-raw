---
type: kg-entity
kg_id: rl-expected-backup
entity_kind: method
aliases: ["Expected reinforcement learning backup"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Expected reinforcement learning backup

Compute target across successor possibilities under their probabilities.

## Outgoing

- **has value** Figure 8.6 compares expected policy evaluation with TD(0), q-policy evaluation with Sarsa, and q-value iteration with Q-learning, and shows state-value iteration for state-optimal values. Branching can occur at actions, successor transitions, and the successor’s actions. · description · figure = 8.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-fc4b1f5e4908|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Q(s,a) ← Σₛ′,ᵣ p̂(s′,r∣s,a)[r+γmaxₐ′Q(s′,a′)] · definition · equation = 8.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-95686c18244a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-distribution-model|Distribution model]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-2a4a1e0f7a97|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] **compares** this entity · description · tradeoff = A full expected update removes sampling error but costs more at large branching factor. A sample can be completed within a smaller fixed budget. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9a2e1c8a5a0c|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-ca91194f7e83|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
