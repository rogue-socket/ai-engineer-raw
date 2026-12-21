---
type: kg-entity
kg_id: cognition-bug-intake
entity_kind: step
aliases: ["Forward customer bug evidence"]
tags: ["kg/step", "topic/software-factories"]
---
# Forward customer bug evidence

Route relevant customer context to Devin from an internal channel.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/bug-reproduction-evidence|Bug reproduction evidence]] · illustration · channel = Forward customer Slack evidence to the internal agent channel. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-7d6e155c7a7e|40× More Merged PRs With 2.7× the Engineers]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-f718e75f0c14|40× More Merged PRs With 2.7× the Engineers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-3f4d73d8955b|40× More Merged PRs With 2.7× the Engineers]]
