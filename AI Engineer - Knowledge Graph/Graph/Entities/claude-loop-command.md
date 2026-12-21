---
type: kg-entity
kg_id: claude-loop-command
entity_kind: implementation
aliases: ["Claude Code /loop"]
tags: ["kg/implementation", "topic/agent-harnesses"]
---
# Claude Code /loop

Session-local command that runs work at a fixed cadence.

## Outgoing

- **has value** 7 days · reported · metric = recurring task expiry · scope = From creation in the session-local implementation described. · correction = Osmani corrects the earlier three-day statement. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-9bac09277ba4|Practical Loop Engineering]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-7720710157a8|Loop Engineering]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/time-based-agent-loop|Time-based agent loop]] · description · environment = Local session. Turning the machine off stops it. Resuming can restore an unexpired loop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-124977f6da5c|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **uses** this entity · reported · task = Summarize new issue urgency and reconcile affected issues with active rework. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-5236b234f41d|Practical Loop Engineering]]
