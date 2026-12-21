---
type: kg-entity
kg_id: rlbook-nstep-chapter
entity_kind: artifact
aliases: ["Sutton and Barto Chapter 7 on n-step bootstrapping"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Sutton and Barto Chapter 7 on n-step bootstrapping

Unifies one-step TD and Monte Carlo via selectable backup horizons.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a9fb133a67af|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Multi-step returns propagate new information sooner per episode, but the explicit n-step algorithms still wait for the required rewards and bootstrap terms. The summary diagrams contrast a sampled four-step TD backup with a mixed four-step Q(σ) backup. · description · section = 7.7 summary · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-56eb5c9db6b8|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** The backup family starts at one-step TD and extends through finite sampled prefixes to the full-episode Monte Carlo return. The diagram depicts how longer prefixes defer bootstrapping. · description · figure = 7.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a2fb19ec518e|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-09688cb1e887|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
