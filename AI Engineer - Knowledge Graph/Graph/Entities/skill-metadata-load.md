---
type: kg-entity
kg_id: skill-metadata-load
entity_kind: step
aliases: ["Expose listed skill metadata"]
tags: ["kg/step", "topic/agent-skills"]
---
# Expose listed skill metadata

Make skill name and summary visible before receiving a task.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-body-load|Load matched skill instructions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · condition = A task matches the skill. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-7734bf0f5e40|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-8c3a8d52cf83|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **uses** this entity · description · scope = Claude Code lists metadata early and loads full content on invocation. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-2f61ef28c145|Audit Your Agent Files]]
