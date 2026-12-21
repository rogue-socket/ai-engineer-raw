---
type: kg-entity
kg_id: pocock-night-review
entity_kind: step
aliases: ["Review the work in fresh context"]
tags: ["kg/step", "topic/context-engineering"]
---
# Review the work in fresh context

Inspect the change and resolve merge, type or test failures.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-qa|Conduct human review and QA]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-b43a84e8924a|Full Walkthrough Workflow for AI Coding]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · condition = Review identifies merge, type or test issues that need repair. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-3ef4d9885083|Full Walkthrough Workflow for AI Coding]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · other signals = ['type check', 'merge resolution'] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-8a27148fd579|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-589c8dbe5ac7|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-64f113dfab68|Full Walkthrough Workflow for AI Coding]]
