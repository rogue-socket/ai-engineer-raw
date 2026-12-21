---
type: kg-entity
kg_id: pinterest-journey-generation
entity_kind: method
aliases: ["Pinterest generative journey inference"]
tags: ["kg/method", "topic/search-recommendations", "topic/model-serving"]
---
# Pinterest generative journey inference

Generate a structured ranked list of localized journeys directly from activity evidence.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-activity-log|Pinterest chronological activity log]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-158bda8d22d9|From Activity to Intent]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-offsite-signal-policy|Pinterest offsite signal weighting]] · proposal · weighting = Onsite outweighs offsite. Checkout outweighs cart add and visit. An offsite-only journey cannot lead. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-85544d3f0ff0|From Activity to Intent]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-038df6e796d0|From Activity to Intent]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] · proposal · other output = Journey labels at multiple granularities in one call. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d805c6f02dcc|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-prompt|Pinterest journey policy prompt]] · description · input design = Date/action groups, explicit action strength, dislikes, and compressed formatting. · parameters = Temperature zero and reasoning tokens disabled. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-0d617dda384d|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-article|From Activity to Intent]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-3d6e4b580c80|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-9184898dd0a8|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **compares** this entity · reported · role = Treatment; accompanying significant sitewide engagement and retention lift. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-71e5ac152ffd|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-multilingual-rollout|Pinterest international multilingual rollout]] **evaluates** this entity · reported · result = Replicated directional improvement and lift in DAU, WAU and MAU. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-7d3430cefcce|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-same-user-inspection|Pinterest same-user journey inspection]] **compares** this entity · reported · failure examples = Over-generalization and too few outputs. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-e2cf9f2157eb|From Activity to Intent]]
