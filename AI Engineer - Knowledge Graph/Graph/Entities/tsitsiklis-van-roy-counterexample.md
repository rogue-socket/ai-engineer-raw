---
type: kg-entity
kg_id: tsitsiklis-van-roy-counterexample
entity_kind: experiment
aliases: ["Tsitsiklis and Van Roy's counterexample"]
tags: ["kg/experiment", "topic/verification"]
---
# Tsitsiklis and Van Roy's counterexample

A two-dimensional value vector with a shared scalar that diverges under repeated exact least-squares fitting to expected backups.

## Outgoing

- **has value** wₖ₊₁=argmin_w[(w−2γwₖ)²+(2w−2(1−ε)γwₖ)²]=((6−4ε)/5)γwₖ · definition · example = 11.1 · equation = 11.10 · condition = Diverges when γ>5/(6−4ε) and w₀≠0. Feature values are 1 and 2. The second state exits with probability ε and all rewards are zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-8354c1beb538|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-4c52b9ecadde|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
