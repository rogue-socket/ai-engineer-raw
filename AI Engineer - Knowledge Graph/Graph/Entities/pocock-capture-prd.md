---
type: kg-entity
kg_id: pocock-capture-prd
entity_kind: step
aliases: ["Capture agreed PRD"]
tags: ["kg/step", "topic/software-design"]
---
# Capture agreed PRD

Save the destination and exclusions once the design is shared.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-prd-authoring-skill|Pocock PRD authoring skill]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-4e87265f64dd|Full Walkthrough Workflow for AI Coding]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-ca5da291ec17|Full Walkthrough Workflow for AI Coding]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/product-requirements-document|Product requirements document]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-58fee505a746|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-0262020018e5|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-0fd1ea2cdd5f|Full Walkthrough Workflow for AI Coding]]
