---
type: kg-entity
kg_id: rl-all-actions-policy-gradient
entity_kind: method
aliases: ["All-actions policy gradient"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# All-actions policy gradient

Computes the policy-gradient update using a sum over every action with a learned approximate action value.

## Outgoing

- **has value** Expected policy gradients; mean actor critic · reported · scope = Related methods developed from an early circulated proposal by Sutton, Singh and McAllester. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-8edea83c369a|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** θₜ₊₁=θₜ+αΣₐ q̂(Sₜ,a,w)∇π(a∣Sₜ,θₜ) · definition · equations = 13.6 and 13.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-a93ac55089b5|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · condition = Evaluate every available action with approximate q̂. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-7ebf6124975b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
