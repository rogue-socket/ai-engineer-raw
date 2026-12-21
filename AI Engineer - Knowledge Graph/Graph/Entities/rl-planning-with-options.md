---
type: kg-entity
kg_id: rl-planning-with-options
entity_kind: method
aliases: ["Planning with options"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Planning with options

Uses option models in Bellman backups to plan across variable-duration decisions.

## Outgoing

- **has value** v_π(s)=Σ_{ω∈Ω(s)}π(ω∣s)[r(s,ω)+Σ_s′p(s′∣s,ω)v_π(s′)] · definition · equation = 17.4 · scope = Discount is already in the option model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-49b444417699|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** vₖ₊₁(s)=max_{ω∈Ω(s)}[r(s,ω)+Σ_s′p(s′∣s,ω)vₖ(s′)] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-383aa763d55e|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-1e64f13f211c|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] · description · scope = All primitive actions allow convergence to the usual optimal value; restricting options instead optimizes within the restricted hierarchy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-5033d090be1c|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-learning|Model learning]] **supports** this entity · description · scope = Representation and model scope matter to planning; the cited work discusses selective model construction and deterministic options. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-d07ab39b8019|Sutton and Barto · Frontiers (PDF 481–502)]]
