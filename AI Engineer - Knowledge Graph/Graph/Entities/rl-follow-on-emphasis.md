---
type: kg-entity
kg_id: rl-follow-on-emphasis
entity_kind: concept
aliases: ["Follow-on emphasis"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Follow-on emphasis

The sum of current interest and decayed emphasis inherited from earlier states through importance ratios.

## Outgoing

- **has value** Mₜ = γρₜ₋₁Mₜ₋₁ + Iₜ · definition · scope = One-step Emphatic TD · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-e14dea4368d3|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] · definition · condition = Initialize M₋₁=0 and allow arbitrary interest Iₜ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-cbfdccef4f71|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **uses** this entity · definition · scope = Can guarantee linear convergence with state-dependent λ under appropriate assumptions, at a cost of high variance. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-64d0655e017c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-5d78a0655ed9|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
