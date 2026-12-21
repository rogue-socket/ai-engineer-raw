---
type: kg-entity
kg_id: pinterest-journey-prompt
entity_kind: artifact
aliases: ["Pinterest journey policy prompt"]
tags: ["kg/artifact", "topic/context-engineering", "topic/search-recommendations"]
---
# Pinterest journey policy prompt

Structured activity representation and instructions for valid, diverse, sufficiently supported journeys.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · description · scope = Treat prompt edits as reviewed production launches. Include diversity, negative signals, and tag-noise guidance. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-e427babe2ad8|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **uses** this entity · description · input design = Date/action groups, explicit action strength, dislikes, and compressed formatting. · parameters = Temperature zero and reasoning tokens disabled. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-0d617dda384d|From Activity to Intent]]
