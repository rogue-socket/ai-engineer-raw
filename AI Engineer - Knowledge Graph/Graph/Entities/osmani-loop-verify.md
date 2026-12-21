---
type: kg-entity
kg_id: osmani-loop-verify
entity_kind: step
aliases: ["Verify draft against specification"]
tags: ["kg/step", "topic/verification", "topic/software-design"]
---
# Verify draft against specification

Give a separate agent the changes, project skill, and tests.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-7a7b7923ee1c|Loop Engineering]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The loop cannot handle or resolve the finding. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-9dd478d41838|Loop Engineering]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-publish|Open PR and update issue]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The draft meets the specification and check. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-0ddaad8fdcf6|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-18be1b145bfc|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-e339d9359fa2|Loop Engineering]]
