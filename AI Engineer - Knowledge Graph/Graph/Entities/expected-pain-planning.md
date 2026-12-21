---
type: kg-entity
kg_id: expected-pain-planning
entity_kind: method
aliases: ["Expected-pain planning"]
tags: ["kg/method", "topic/software-factories"]
---
# Expected-pain planning

Set planning effort using likelihood and difficulty of later changes.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-difficulty|Difficulty of later change]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-86453e5bbd8f|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-likelihood|Likelihood of future change]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-d1e7b7f90f96|12 Rules for a Software Factory That Doesn't Ship Slop]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** this entity · recommendation · examples = Light planning for trivial changes and more planning for high-change or hard-to-reverse components like schema. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-b471e94de227|12 Rules for a Software Factory That Doesn't Ship Slop]]
