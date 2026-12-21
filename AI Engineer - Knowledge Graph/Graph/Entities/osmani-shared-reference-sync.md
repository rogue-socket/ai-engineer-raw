---
type: kg-entity
kg_id: osmani-shared-reference-sync
entity_kind: implementation
aliases: ["Osmani generated shared reference sync"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Osmani generated shared reference sync

Create identical local checklist copies so a single-skill install resolves shared references.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-checklists|Osmani shared skill checklists]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-22f7ccbcc24b|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **uses** this entity · description · scope = CI checks byte-identical generated copies for isolated installs. Root files remain canonical. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-75d69d6b6d65|Agent Skills Architecture: A Bottom-Up Analysis]]
