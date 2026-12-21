---
type: kg-entity
kg_id: rl-nstep-error-reduction
entity_kind: rule
aliases: ["n-step return error reduction"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# n-step return error reduction

The expected n-step target error contracts the largest state-value error by at most the discount raised to n.

## Outgoing

- **has value** maxₛ |Eπ[Gₜ:ₜ₊ₙ∣Sₜ=s]−vπ(s)| ≤ γⁿ maxₛ |Vₜ₊ₙ₋₁(s)−vπ(s)| · definition · equation = 7.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-ccb509bca922|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · description · scope = Under appropriate technical conditions n-step TD converges to correct predictions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-20f2cc0988d5|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-2aaa8032d983|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
