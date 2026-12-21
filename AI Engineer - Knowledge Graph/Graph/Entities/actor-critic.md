---
type: kg-entity
kg_id: actor-critic
entity_kind: method
aliases: ["Actor–critic"]
tags: ["kg/method", "topic/rl-policy-optimization"]
---
# Actor–critic

A policy actor uses feedback from a critic estimating value, usually through bootstrapped TD updates.

## Outgoing

- **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-actor|Policy actor]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-15109503b0df|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-critic|Value critic]] · definition · scope = A critic bootstraps for the actor. Ordinary REINFORCE with a baseline estimates values but lacks this bootstrapping role. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-49a9448c6418|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** Witten 1977; Barto, Sutton and Anderson 1983; Sutton 1984 · reported · scope = Early algorithms. The book’s presentation draws on Degris, White and Sutton 2012. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-4e34692c6b7d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9275ebdfd62c|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-critic-hypothesis|Neural actor–critic hypothesis]] **implements** this entity · hypothesis · figure = 15.5 · schematic = The ANN's δ output is represented by a dopamine pathway; dorsal and ventral striatum are proposed for the actor and the value-learning part of the critic. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3ae7a334859c|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-critic-hypothesis|Neural actor–critic hypothesis]] **uses** this entity · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-cad4f2195cac|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-612cd3672127|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-2caecc601a77|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
