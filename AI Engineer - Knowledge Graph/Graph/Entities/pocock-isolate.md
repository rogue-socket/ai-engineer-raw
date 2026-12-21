---
type: kg-entity
kg_id: pocock-isolate
entity_kind: step
aliases: ["Create isolated worktree in sandbox"]
tags: ["kg/step", "topic/orchestration", "topic/agent-safety", "topic/infrastructure"]
---
# Create isolated worktree in sandbox

Allocate a worktree inside a Docker sandbox for independently executable work.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-b50129033200|Full Walkthrough Workflow for AI Coding]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-383b5bf7710e|Full Walkthrough Workflow for AI Coding]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · implementation = Docker containers. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-33e3dd1c37ea|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-44855f129f38|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-78488087d53d|Full Walkthrough Workflow for AI Coding]]
