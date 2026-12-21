---
type: kg-entity
kg_id: baird-counterexample
entity_kind: experiment
aliases: ["Baird's counterexample"]
tags: ["kg/experiment", "topic/rl-function-approximation", "topic/verification"]
---
# Baird's counterexample

Linear bootstrapped value updates can diverge under off-policy state update distributions.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ab74aa67ae04|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · illustration · outcome = Changing the update distribution from uniform to on-policy in the DP example yields convergence with the on-policy error bound. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-d789944daa52|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Figure 11.2 compares weight evolution for sampled off-policy TD steps and expected DP sweeps. With α=.01 and initial w=(1,1,1,1,1,1,10,1), both exhibit expanding weights. The following text also discusses related divergence in Q-learning. · illustration · figure = 11.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1007f2fce41f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Six upper states have values 2wᵢ+w₈ and the lower state w₇+2w₈. The target chooses solid, sending the trajectory to the lower state. Under b, solid probability is 1/7 and dashed probability 6/7, yielding uniform visitation when dashed selects uniformly among the upper states. All rewards are 0 and γ=.99, so true values are exactly representable by zero weights. · illustration · figure = 11.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-6226fde3639b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** wₖ₊₁=wₖ+α|S|⁻¹Σₛ[Eπ(Rₜ₊₁+γv̂(Sₜ₊₁,wₖ)∣Sₜ=s)−v̂(s,wₖ)]∇v̂(s,wₖ) · definition · equation = 11.9 · meaning = Even deterministic expected semi-gradient DP updates can diverge with uniform state weighting. On-policy weighting restores the stated convergence guarantee. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-9a2055184cc4|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-865dd28881d7|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-ee90043063c5|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-11dc4500d1a8|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
