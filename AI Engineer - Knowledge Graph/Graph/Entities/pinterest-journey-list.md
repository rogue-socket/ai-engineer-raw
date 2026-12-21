---
type: kg-entity
kg_id: pinterest-journey-list
entity_kind: artifact
aliases: ["Pinterest generated journey list"]
tags: ["kg/artifact", "topic/search-recommendations"]
---
# Pinterest generated journey list

Ranked JSON array of concise localized journey names, with an empty array allowed.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-user-journey|Pinterest user journey]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-e790ce6ac985|From Activity to Intent]]
- **has value** 1 words · reported · metric = journey name length · scope = Output schema. · bound = lower · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-c81514da65b0|From Activity to Intent]]
- **has value** 12 journey names · reported · metric = maximum list length · scope = Output schema. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-a48ec2522609|From Activity to Intent]]
- **has value** 5 words · reported · metric = journey name length · scope = Output schema. · bound = upper · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-ec0c108682d7|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-generate-copy|Generate notification copy]] **consumes** this entity · proposal · invariant = Copy generation cannot alter the finalized names. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-4a84b6b2754c|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **produces** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-038df6e796d0|From Activity to Intent]]
