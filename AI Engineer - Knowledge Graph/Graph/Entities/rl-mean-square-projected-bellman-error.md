---
type: kg-entity
kg_id: rl-mean-square-projected-bellman-error
entity_kind: metric
aliases: ["Mean square projected Bellman error"]
tags: ["kg/metric", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Mean square projected Bellman error

Squared norm of the discrepancy after projecting the Bellman update into the function class.

## Outgoing

- **has value** PBE(w) = δ̄_wᵀDX(XᵀDX)⁻¹XᵀDδ̄_w = (XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w) · definition · equations = 11.25 and 11.26 · condition = Linear feature projection with invertible XᵀDX · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1c6be263c003|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** PBE(w) = ‖Πδ̄_w‖²_μ = (Πδ̄_w)ᵀDΠδ̄_w = δ̄_wᵀΠᵀDΠδ̄_w · definition · notation = D is diagonal state weighting and δ̄_w is the vector of expected TD errors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-c58658466c80|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** PBE(w)=‖Πδ̄_w‖²_μ=‖ΠBπv_w−v_w‖²_μ · definition · equation = 11.22 · meaning = Linear TD’s fixed point has zero projected Bellman error even when off-policy semi-gradient updates fail to reach it. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-819d36711875|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-aa963ea66fef|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **optimizes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-3f9b8f90c2f3|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **optimizes** this entity · description · scope = Only the opening derivation lands inside the requested PDF page range. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-3350705c3c11|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **has metric** this entity · observation · figure = 11.5 · axes = One sampled trajectory in steps and one expected trajectory in sweeps; both show √VE, √PBE and plotted weight components. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8c267d45b8e7|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
