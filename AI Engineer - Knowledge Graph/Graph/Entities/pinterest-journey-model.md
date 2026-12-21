---
type: kg-entity
kg_id: pinterest-journey-model
entity_kind: model
aliases: ["Pinterest Qwen3 journey student"]
tags: ["kg/model", "topic/reasoning-models", "topic/search-recommendations"]
---
# Pinterest Qwen3 journey student

Adapted 4B Qwen3 model trained for activity-to-journey generation.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-9184898dd0a8|From Activity to Intent]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-973fb875a910|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-feedback-training|Pinterest journey preference training]] · proposal · signal = Explicit yes/no and implicit engagement complement teacher data. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d7be02653ae3|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-training-pairs|Pinterest synthetic journey supervision]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-db8d0c776f69|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-student-selection|Pinterest Qwen3 journey student selection]] **selects** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d5779b064df3|From Activity to Intent]]
