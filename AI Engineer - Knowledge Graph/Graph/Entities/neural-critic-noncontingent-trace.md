---
type: kg-entity
kg_id: neural-critic-noncontingent-trace
entity_kind: concept
aliases: ["Noncontingent critic eligibility trace"]
tags: ["kg/concept", "topic/value-estimation"]
---
# Noncontingent critic eligibility trace

Input-driven eligibility used for learning a prediction independent of the critic's emitted action.

## Outgoing

- **has value** v̂(s,w)=wᵀx(s); zʷₜ=γλʷzʷₜ₋₁+∇v̂(Sₜ,w)=γλʷzʷₜ₋₁+x(Sₜ); w←w+αʷδₜzʷₜ · definition · equation = 15.1 and preceding trace updates · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-fb8e991eec84|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c03ef4606575|Sutton and Barto · Neuroscience (PDF 399–442)]]
