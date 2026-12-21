---
type: kg-entity
kg_id: model-context-protocol
entity_kind: technology
aliases: ["Model Context Protocol"]
tags: ["kg/technology", "topic/context-engineering", "topic/agent-harnesses"]
---
# Model Context Protocol

Protocol connecting AI applications to external tools and context resources.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-transport|MCP transport]] · description · examples = Local subprocess over stdio or HTTP endpoint. · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-e65bf3700340|My Last Video About AI Harnesses]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-accessible-method-platform|Agent-accessible methods platform]] **uses** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/instacart-applied-science-roles#^a-99fd32376837|How AI Changes the Role of Applied Scientists]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** this entity · description · other components = ['instructions', 'sandbox', 'orchestration', 'hooks', 'observability'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-823ea6ba0b69|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin|Agent plugin]] **contains** this entity · description · role = MCP servers alongside skills and resources. · [[AI Engineer - Knowledge Graph/Graph/Sources/kundel-guo-codex-workflows-2026#^a-f8a5a7b4e3ae|New Ways of Working with Codex]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-connector|Agent tool connector]] **uses** this entity · description · scope = Can support portability between MCP-speaking clients. The article says usually, with platform details potentially varying. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-0c4cda92e72f|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agents-cli-delivery|Agents CLI deployment workflow]] **uses** this entity · illustration · scope = Tool connections. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-7c6dd7deda5a|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **uses** this entity · reported · scope = Internal cloud abstraction over Claude Code and Codex, plus GitHub Actions, labels and PRs. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-f4b9a18f69fe|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shihipar-sweet-lesson-talk|The Sweet Side of the Bitter Lesson]] **proposes** this entity · recommendation · alternatives = ['code mode', 'skills', 'progressive disclosure'] · scope = Personal preference over ubiquitous CLIs. · [[AI Engineer - Knowledge Graph/Graph/Sources/shihipar-sweet-bitter-lesson#^a-28b135481e28|The Sweet Side of the Bitter Lesson]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-builder|Standard Agent Builder]] **uses** this entity · description · scope = Expose the agent itself while runtime semantics are covered elsewhere. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-88bb959a3184|Every Company Is Building Agents That Can't Work Together]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-shared-mcp-server|T3 Code shared MCP server]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-26602334a54c|My Last Video About AI Harnesses]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] **uses** this entity · description · tool = Chrome DevTools MCP · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-4602bca356d7|Practical Loop Engineering]]
