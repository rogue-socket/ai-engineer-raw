---
type: kg-entity
kg_id: rl-trace-actor-critic
entity_kind: method
aliases: ["Actor–critic with eligibility traces"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Actor–critic with eligibility traces

Uses separate policy and value traces to update parameters following TD feedback.

## Outgoing

- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-2caecc601a77|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · scope = The continuing algorithm box uses average reward and separate traces. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-afe459c25fc0|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · description · scope = Continuing reward-rate variant uses a running reward baseline with differential TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d769cb3d2cbd|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · architecture = Separate actor and critic traces and step sizes, with shared TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-58c6dc234800|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-critic-hypothesis|Neural actor–critic hypothesis]] **uses** this entity · hypothesis · scope = The actor and critic share δ; policy and value traces use different local signals. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-e071cb7e25f4|Sutton and Barto · Neuroscience (PDF 399–442)]]
