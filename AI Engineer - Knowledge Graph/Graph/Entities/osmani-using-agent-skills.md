---
type: kg-entity
kg_id: osmani-using-agent-skills
entity_kind: implementation
aliases: ["Osmani using-agent-skills meta-skill"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Osmani using-agent-skills meta-skill

Route task to lifecycle phase to skill and describe cross-cutting operating behaviors.

## Outgoing

- **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] · description · route = Task → phase → skill. · behaviors = ['surface assumptions', 'actively resolve confusion', 'push back', 'simplicity', 'scope discipline', 'verify'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-92a7b7312e3a|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-session-start-adapter|Osmani reference SessionStart adapter]] **invokes** this entity · description · configuration = Reference hook not wired in default plugin; only for hosts without native skill discovery. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-1e64479cf771|Agent Skills Architecture: A Bottom-Up Analysis]]
