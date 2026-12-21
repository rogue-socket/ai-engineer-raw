---
type: kg-entity
kg_id: rl-one-step-actor-critic
entity_kind: process
aliases: ["One-step episodic actor–critic"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# One-step episodic actor–critic

Takes an action, computes a TD error, and updates both weights and policy with it.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-critic|Value critic]] · illustration · scope = Box or equation styling on the anchored page comes with the derivation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-6c6e1853a317|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d5d2357d6ab8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-07ff3e61e0d8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-55bc4434cd0f|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-ee2e6c00abf6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** δ=R+γv̂(S′,w)−v̂(S,w); w←w+αʷδ∇v̂(S,w); θ←θ+αᶿIδ∇ ln π(A∣S,θ) · definition · terminal = v̂(terminal,w)=0 · initial = I=1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-22b76c1b4da7|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** θₜ₊₁=θₜ+α[Gₜ:ₜ₊₁−v̂(Sₜ,w)]∇ ln π(Aₜ∣Sₜ,θₜ)=θₜ+αδₜ∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equations = 13.12–13.14 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-e751ec031c9d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-612cd3672127|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
