---
type: kg-entity
kg_id: watkins-q-lambda
entity_kind: method
aliases: ["Watkins’s Q(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Watkins’s Q(λ)

Cuts the trace when behavior takes an action outside the greedy target policy.

## Outgoing

- **has value** Watkins 1989; Munos et al. 2016 · reported · scope = Origin and convergence proof for the tabular, episodic, offline version; Tree Backup attributed to Precup, Sutton and Singh 2000. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8dfcaa31a2c1|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-4b86934d0b56|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · termination = Trace ends when a nongreedy action is taken or when the episode ends. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c67e927932a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · description · scope = The greedy policy stops the backup at the first nongreedy action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c12ac70d10db|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
