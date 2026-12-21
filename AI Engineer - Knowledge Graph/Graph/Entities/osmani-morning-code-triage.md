---
type: kg-entity
kg_id: osmani-morning-code-triage
entity_kind: process
aliases: ["Osmani's morning code triage workflow"]
tags: ["kg/process", "topic/orchestration"]
---
# Osmani's morning code triage workflow

Scheduled triage of CI failures, issues, and commits with isolated fix drafting, secondary review, and human escalation.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · description · scope = Next morning reads attempted, successful, and pending work. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-188f9c278759|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-56f4002f5ee8|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-d4be1e4ebd22|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-320e8617236e|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-36351934b4ad|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-publish|Open PR and update issue]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-91b7bae6517c|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-e339d9359fa2|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-e4d8f0ee5a28|Loop Engineering]]
