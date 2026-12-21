---
type: kg-entity
kg_id: cognition-review-merge
entity_kind: step
aliases: ["Review, merge and follow up"]
tags: ["kg/step", "topic/software-factories"]
---
# Review, merge and follow up

Review the evidence, escalate when judgment is needed, and monitor the result.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · reported · condition = Human judgment when needed; review can happen in the original chat. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-3bbef1337f59|40× More Merged PRs With 2.7× the Engineers]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-b063bc59853c|40× More Merged PRs With 2.7× the Engineers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-db665729644a|40× More Merged PRs With 2.7× the Engineers]]
