---
type: kg-entity
kg_id: same-checkout-conflict
entity_kind: problem
aliases: ["Same-checkout write collision"]
tags: ["kg/problem", "topic/orchestration"]
---
# Same-checkout write collision

Parallel agents interfere by editing a shared checkout.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] **mitigates** this entity · description · scope = Checkout writes are isolated. Changes can still conflict at merge. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-ce7b39419b19|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-environment-isolation|Multi-environment isolation]] **mitigates** this entity · recommendation · scope = Git isolation is necessary for edits, but does not isolate other shared resources. · [[AI Engineer - Knowledge Graph/Graph/Sources/shocks-skill-pack-comparison#^a-97c1cc08676f|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]]
