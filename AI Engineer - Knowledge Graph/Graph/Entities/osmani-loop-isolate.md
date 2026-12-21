---
type: kg-entity
kg_id: osmani-loop-isolate
entity_kind: step
aliases: ["Isolate selected repair"]
tags: ["kg/step", "topic/orchestration"]
---
# Isolate selected repair

Open a worktree for the actionable finding.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-671acdfde734|Loop Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-8406fa6ed224|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The finding is actionable in the loop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-49266ae18ef6|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-36351934b4ad|Loop Engineering]]
