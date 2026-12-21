---
type: kg-entity
kg_id: zazen-factory-command
entity_kind: implementation
aliases: ["ZazenCodes /factory skill"]
tags: ["kg/implementation", "topic/agent-skills", "topic/software-factories"]
---
# ZazenCodes /factory skill

Project skill that routes work to specialist agents and exposes commands for backlog pickup and approval.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-aff44d97bb1b|Build Your Own AI Software Factory with Claude Code]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/opus-5-5|Claude Opus 5.5]] · reported · scope = High effort for scaffolding and nuanced orchestration or escalation. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-319518fd7b3c|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-1240469939c9|Build Your Own AI Software Factory with Claude Code]]
