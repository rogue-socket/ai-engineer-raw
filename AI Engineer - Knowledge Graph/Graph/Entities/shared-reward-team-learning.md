---
type: kg-entity
kg_id: shared-reward-team-learning
entity_kind: problem
aliases: ["Shared-reward team learning"]
tags: ["kg/problem", "topic/reinforcement-learning"]
---
# Shared-reward team learning

Multiple agents explore and assign credit for joint outcomes given shared feedback.

## Outgoing

- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-contingent-trace|Contingent actor eligibility trace]] · description · scope = For the local actor-rule example, action-contingent credit and variability in collective actions allow team exploration. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-6dd2f2797501|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · reported · scope = The cited work shows a special case of an associative automaton rule can be REINFORCE. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-daa782f4d9cc|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bernoulli-logistic-actor|Bernoulli-logistic actor unit]] · description · scope = Units share a signal reflecting joint behavior, while each needs its contingent trace and variation. Williams showed gradient ascent for a multilayer arrangement under the policy-gradient conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3e9f28be7071|Sutton and Barto · Neuroscience (PDF 399–442)]]
