---
type: kg-entity
kg_id: pstack-playbook-catalog
entity_kind: artifact
aliases: ["Pstack playbook catalog"]
tags: ["kg/artifact", "topic/agent-skills"]
---
# Pstack playbook catalog

Set of separately stored workflows, with some documented variations embedded elsewhere.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-autonomous-playbooks|Pstack autonomous work playbooks]] · description · types = One goal, queue through merge, or stack handed back verified and unmerged. Recheck only changed patch IDs. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-55240c7fb51b|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-babysit|Pstack babysit playbook]] · description · order = ['conflicts', 'review threads', 'CI'] · mode = ['drive', 'threads-only', 'check'] · permission = Cannot merge. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-1fbfae0bad7e|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-build-playbooks|Pstack baseline-first build playbooks]] · description · baseline mapping = {'bug-fix': 'reproduction', 'feature': 'data shape', 'refactor': 'characterization', 'performance': 'measured baseline'} · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0a27fde9ac89|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-cleanup-worktrees|Pstack worktree cleanup playbook]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-fa29ec0d9056|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-diagnosis-playbooks|Pstack read-only diagnosis playbooks]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-dc18c05c69fd|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-hillclimb|Pstack hillclimb playbook]] · description · invariant = Freeze validated measurement and log every attempt. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f95a7c02d921|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-meta-playbooks|Pstack meta-authoring playbooks]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ed0514666d03|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-multi-phase-plan|Pstack multi-phase plan playbook]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b3fa2f4ba4ce|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prototype|Pstack disposable prototype playbook]] · description · local override = Disposable code values speed over refinements; selected direction goes to the feature playbook. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-e284e0e0f07b|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-session-handoff|Pstack session continuation playbooks]] · description · roles = Session pickup consumes authoritative decision log and safe pause persists a checkpoint and resume note. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-2efca6820a76|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-shipping|Pstack shipping playbook]] · description · merge condition = Independent verification, bottom-up order, stop at first PR without proof. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0dea5bc0b488|Pstack Architecture: A Bottom-Up Analysis]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-visual-parity|Pstack visual parity playbook]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f36f91fa8aea|Pstack Architecture: A Bottom-Up Analysis]]
- **has value** 17 files · reported · metric = observed independent playbooks · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-43b602296f3e|Pstack Architecture: A Bottom-Up Analysis]]
- **has value** 22 entries · reported · metric = documented names and variants · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-45609a224dd2|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-1730eb215d4f|Pstack Architecture: A Bottom-Up Analysis]]
