---
type: kg-entity
kg_id: pstack-cleanup-worktrees
entity_kind: implementation
aliases: ["Pstack worktree cleanup playbook"]
tags: ["kg/implementation", "topic/orchestration"]
---
# Pstack worktree cleanup playbook

Audit active usage, merge state and uncommitted work before cleaning checkouts.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · requirement = Protect active and uncommitted checkouts and pause for a person if needed. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d17dbcac92d7|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-fa29ec0d9056|Pstack Architecture: A Bottom-Up Analysis]]
