---
type: kg-entity
kg_id: rl-compound-backup
entity_kind: concept
aliases: ["Compound backup"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Compound backup

A convex mixture of simpler backup targets, possibly with different horizons.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · example = Equal mixture of two-step and four-step returns, first available at t+4. Positive weights sum to one; error-reduction results carry across convex mixtures. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-742ec7b02f83|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **has part** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-223bbb67fbf3|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **implements** this entity · description · weights = Weight the first backup by 1−λ, each subsequent term by an extra factor of λ, and put remaining terminal mass on the full return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a6d49695439f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
