---
type: kg-entity
kg_id: osmani-skill-anatomy-contract
entity_kind: rule
aliases: ["Osmani skill file contract"]
tags: ["kg/rule", "topic/agent-skills"]
---
# Osmani skill file contract

Enforce required metadata, permitted optional fields, portable structure and body conventions.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-eb1187e35ecf|Agent Skills Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · scope = Description explains what and when. Put activation indicators where routing can see them. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-c3d08c4f3034|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **enforces** this entity · description · required = ['name', 'description'] · optional = ['license', 'compatibility', 'metadata', 'allowed-tools'] · recommended body = ['Overview', 'When to Use', 'Process', 'Common Rationalizations', 'Red Flags', 'Verification'] · scope = Host-specific controls go in metadata or adapters. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-b5229dbebfa1|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-td-description-routing-study|Osmani TDD description routing study]] **evaluates** this entity · observation · condition = Host point releases and phrase wording changed actual activation; offline proxy and live behavior have distinct evidence. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-0ddb1b71be4b|Agent Skills Architecture: A Bottom-Up Analysis]]
