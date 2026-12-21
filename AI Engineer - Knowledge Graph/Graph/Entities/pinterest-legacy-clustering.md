---
type: kg-entity
kg_id: pinterest-legacy-clustering
entity_kind: process
aliases: ["Pinterest legacy journey clustering"]
tags: ["kg/process", "topic/search-recommendations"]
---
# Pinterest legacy journey clustering

Five-stage keyword and cluster pipeline for labeling and ranking candidate user journeys.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-fragmentation|Journey fragmentation]] · observation · examples = Kitchen-remodel aspects split across labels, overly generic cluster names, and incidental event noise. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-0de30e30af66|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-classify|Infer journey lifecycle stage]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-71bc7678d43d|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-cluster|Embed and cluster terms]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-92c1233509d2|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-extract|Extract action keywords]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-6f765ee13f5f|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-name|Name the cluster]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-186058426a72|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-rank|Rank and diversify journeys]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-be776d753368|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-online-test|Pinterest generative journey rollout comparison]] **compares** this entity · reported · role = Control in initial US and Canada rollout. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-b974f222279d|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-legacy-notifications-test|Legacy journey vs interest notification evaluation]] **evaluates** this entity · reported · baseline = Interest-based notifications. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-0c0c496c88dd|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-same-user-inspection|Pinterest same-user journey inspection]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-1651e722ee2f|From Activity to Intent]]
