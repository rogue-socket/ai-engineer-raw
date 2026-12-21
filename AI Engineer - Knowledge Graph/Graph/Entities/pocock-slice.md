---
type: kg-entity
kg_id: pocock-slice
entity_kind: step
aliases: ["Create vertical-slice issues"]
tags: ["kg/step", "topic/software-design"]
---
# Create vertical-slice issues

Create small end-to-end issues and explicit precedence.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-63158415a6ad|Full Walkthrough Workflow for AI Coding]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-issue-dependency-graph|Pocock vertical-slice dependency graph]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-be42e36c744d|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-ca5da291ec17|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-c878761115bb|Full Walkthrough Workflow for AI Coding]]
