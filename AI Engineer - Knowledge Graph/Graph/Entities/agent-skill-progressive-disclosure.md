---
type: kg-entity
kg_id: agent-skill-progressive-disclosure
entity_kind: method
aliases: ["Progressive disclosure for agent skills"]
tags: ["kg/method", "topic/agent-skills", "topic/context-engineering"]
---
# Progressive disclosure for agent skills

Show metadata early, load matched skill instructions, and retrieve references only as needed.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-body-load|Load matched skill instructions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-3136768d51f3|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-8c3a8d52cf83|The New Software Lifecycle]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-reference-load|Retrieve supporting references]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-b539d04474d6|The New Software Lifecycle]]
- **has value** 1 percent of context window · reported · metric = approximate default skill listing budget · scope = Claude Code discovery metadata at publication. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-4e89eed71b40|Audit Your Agent Files]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] · description · scope = Claude Code lists metadata early and loads full content on invocation. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-2f61ef28c145|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-agent-context|Dynamic agent context]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-53ad42436bfd|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-anatomy-contract|Osmani skill file contract]] **uses** this entity · description · scope = Description explains what and when. Put activation indicators where routing can see them. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-c3d08c4f3034|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-information-hierarchy|Pocock skill information hierarchy]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-49d59b40b38c|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **applies** this entity · description · scope = An index points to separate principle files. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-02d63d01ac26|Pstack: How a Cursor Engineer Ships Code With AI]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-search-script-load-case|Uber search skill preloading example]] **applies** this entity · reported · scope = Run a necessary small script at skill load to avoid a model turn. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1876cf202278|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **applies** this entity · description · scope = Discovery metadata first, body upon invocation, and resources only when necessary. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-609c5eb84e00|How Uber Evals 1 Million Agent Skill Invocations a Month]]
