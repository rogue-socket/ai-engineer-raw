---
type: kg-entity
kg_id: pocock-day-night-workflow
entity_kind: process
aliases: ["Pocock day shift and night shift workflow"]
tags: ["kg/process", "topic/software-design"]
---
# Pocock day shift and night shift workflow

Resolve design and scope with people, run isolated agent work, and review working behavior with people.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] · recommendation · pull = Load task-specific skill on demand for implementation. · push = Inject required reviewer rules directly. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-96f776b8eafa|Full Walkthrough Workflow for AI Coding]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-context-reset|Manual clean-context reset]] · recommendation · practice = Clear at phase changes and watch measured usage; trade off continuity. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-ae8cfe12ef47|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-0262020018e5|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-qa|Conduct human review and QA]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-60afec5509c0|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-ca474230eb24|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-44855f129f38|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-c3ef75df4b48|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-589c8dbe5ac7|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-0c39fa0d2b49|Full Walkthrough Workflow for AI Coding]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-c878761115bb|Full Walkthrough Workflow for AI Coding]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/explorer-subagent|Explorer subagent]] · recommendation · output = Condensed exploration rather than full exploration context. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-db4f026476f2|Full Walkthrough Workflow for AI Coding]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-coding-workshop|Full Walkthrough Workflow for AI Coding]] **proposes** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-c9ef91f44120|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sand-castle-harness|Sand Castle]] **implements** this entity · description · scope = Night shift after work selection and signoff. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-8c733a6de793|Full Walkthrough Workflow for AI Coding]]
