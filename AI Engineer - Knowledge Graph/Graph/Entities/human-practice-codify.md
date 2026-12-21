---
type: kg-entity
kg_id: human-practice-codify
entity_kind: step
aliases: ["Codify the learned lesson"]
tags: ["kg/step", "topic/human-judgment"]
---
# Codify the learned lesson

Select durable prose or executable constraints to preserve the result for future work.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-lessons-artifact|Durable agent lesson record]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-2de1c1d346d1|Agentic Skill Decay]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · recommendation · scope = Use tests, lint, types or permissions when behavior must hold. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-a7d63fcdefb4|Agentic Skill Decay]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deliberate-agent-assisted-practice|Deliberate agent-assisted practice]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-9fe83d824f83|Agentic Skill Decay]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-practice-inspect|Inspect and verify the result]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/deliberate-agent-assisted-practice|Deliberate agent-assisted practice]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-f199be2fb904|Agentic Skill Decay]]
