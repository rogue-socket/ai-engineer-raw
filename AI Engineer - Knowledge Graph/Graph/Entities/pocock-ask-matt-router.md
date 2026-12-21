---
type: kg-entity
kg_id: pocock-ask-matt-router
entity_kind: implementation
aliases: ["Pocock ask-matt"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pocock ask-matt

Read-only flow router recommending an appropriate next skill without invoking execution.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-boundary-context-tree|Pocock phase-context decision tree]] · description · ordered options = ['Continue', 'clear', 'handoff', 'subagent', 'compact'] · principle = Preserve full session context where needed; other paths use lossy but smaller handoffs. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-bcbf0b589323|Skills for Real Engineers: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · description · constraint = Recommends routing, checks actual skill instructions, and does not invoke directly. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-1b2681608440|Skills for Real Engineers: A Bottom-Up Analysis]]
