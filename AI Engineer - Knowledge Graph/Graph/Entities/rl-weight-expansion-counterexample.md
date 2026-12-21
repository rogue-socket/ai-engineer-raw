---
type: kg-entity
kg_id: rl-weight-expansion-counterexample
entity_kind: experiment
aliases: ["Single-weight off-policy divergence example"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/verification"]
---
# Single-weight off-policy divergence example

Repeated updates from a state of estimated value w to one of 2w can cause the shared weight to expand.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · illustration · multiplier = 1+α(2γ−1) · condition = The same update is repeated with no compensatory state updates, even though its ratio equals one. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ab7afc298d4f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Tsitsiklis and Van Roy, 1996 · reported · scope = The first w-to-2w example known to the authors; the Baird variant is separately traced to Baird 1995. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-ba6d8ed2c3d0|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** v̂(S)=w, v̂(S′)=2w, R=0, ρ=1; δ=(2γ−1)w; w′=[1+α(2γ−1)]w · definition · condition = Repeated updates on this transition diverge for γ>.5, α>0 and nonzero initial w. Off-policy sampling can suppress updates from the successor that would offset the growth. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-bd4dcaadda57|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
