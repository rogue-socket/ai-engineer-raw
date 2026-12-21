---
type: kg-entity
kg_id: pinterest-journey-feedback-training
entity_kind: process
aliases: ["Pinterest journey preference training"]
tags: ["kg/process", "topic/post-training", "topic/search-recommendations"]
---
# Pinterest journey preference training

Learn from explicit preferences and observed interactions for individual journeys, then restore list quality.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-feedback-as-edit|Fine-tune using feedback as edits]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-fc6ef160dfe5|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-optimize-single-journey|Optimize individual journey preference]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-3e3b97ce2974|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-model|Pinterest Qwen3 journey student]] **uses** this entity · proposal · signal = Explicit yes/no and implicit engagement complement teacher data. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d7be02653ae3|From Activity to Intent]]
