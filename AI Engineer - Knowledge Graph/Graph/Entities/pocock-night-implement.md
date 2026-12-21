---
type: kg-entity
kg_id: pocock-night-implement
entity_kind: step
aliases: ["Implement one qualified issue"]
tags: ["kg/step", "topic/software-design"]
---
# Implement one qualified issue

Produce a testable change for the planned slice.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-64f113dfab68|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-c3ef75df4b48|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-b50129033200|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] **repeats** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · condition = Review identifies merge, type or test issues that need repair. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-3ef4d9885083|Full Walkthrough Workflow for AI Coding]]
