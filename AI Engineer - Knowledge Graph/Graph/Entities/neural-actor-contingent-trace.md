---
type: kg-entity
kg_id: neural-actor-contingent-trace
entity_kind: concept
aliases: ["Contingent actor eligibility trace"]
tags: ["kg/concept", "topic/value-estimation"]
---
# Contingent actor eligibility trace

Action-dependent synaptic eligibility that distinguishes a unit's specific output from other outputs.

## Outgoing

- **has value** Aₜ×x(Sₜ) in early Barto et al.; [Aₜ−π(1∣Sₜ)]x(Sₜ) in the policy-gradient actor · reported · scope = Early linear signal differs from a centered log-probability score. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-cd0c8e089924|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **has value** ∇ ln π(Aₜ∣Sₜ,θ)=(Aₜ−π(1∣Sₜ,θ))x(Sₜ) · definition · equation = 15.3 · scope = Binary actor eligibility distinguishes its observed output from its predicted probability. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c1072a709412|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-d3f377526e4b|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/neural-contingent-credit-timing|Causal timing of actor eligibility]] · description · factorization = Input x(Sₜ) times the actual output minus its probability. The idealized unit neglects activation lag, while the input must precede and help cause output in a realistic model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-aead7420d71a|Sutton and Barto · Neuroscience (PDF 399–442)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-critic-hypothesis|Neural actor–critic hypothesis]] **uses** this entity · hypothesis · scope = The actor changes action probabilities and the critic changes value predictions. They share a TD error in the computational model, with different traces. Similarity to actual circuit function is a hypothesis. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-d0734e03a8f8|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shared-reward-team-learning|Shared-reward team learning]] **requires** this entity · description · scope = For the local actor-rule example, action-contingent credit and variability in collective actions allow team exploration. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-6dd2f2797501|Sutton and Barto · Neuroscience (PDF 399–442)]]
