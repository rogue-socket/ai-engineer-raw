---
type: kg-entity
kg_id: uber-skill-marketplace
entity_kind: system
aliases: ["Uber agent skill marketplace"]
tags: ["kg/system", "topic/agent-skills"]
---
# Uber agent skill marketplace

Multi-tier enterprise catalog of reviewed skills with versioning, discovery, installation and telemetry.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · scope = Discovery metadata first, body upon invocation, and resources only when necessary. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-609c5eb84e00|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-90f6e8794743|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-mcp-install-policy|Uber skill-pack MCP install restriction]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-a6d40213b7f0|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skills-config-layers|Uber additive skill configuration]] · description · tiers = Domain team-owned with CI and peer approval; Core platform-reviewed and tested; Always-on shared basics for new employees. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-18f281769734|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 1 skills · reported · metric = catalog size · date = 2025-10 · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-dab1eba2f8c9|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 100 skills · reported · metric = always-on set · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-857e1b315c2b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 100 tokens · reported · metric = approximate discovery metadata per skill · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-a202091a6ad8|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 1000000 invocations per month · reported · metric = volume · comparison = more than · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-df5f9f35cfa0|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 500 lines · reported · metric = skill body size guideline · comparison = under · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1dc936714d8d|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 5000 skills · reported · metric = catalog size · comparison = more than · window = a year later · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-eddb17b2d0a4|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-telemetry|Uber skill usage telemetry]] · description · mechanism = OpenTelemetry hooks at session or tool events. · data policy = Retain skill, version and invoker class. No prompt text or file contents. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-d65ad64e63c0|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git|Git]] · reported · purpose = Source of truth for version, owner, review and history. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-3d8fa6e916d5|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-7850fc64d160|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-aifx|Uber aifx CLI]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5307c4fa0626|How Uber Evals 1 Million Agent Skill Invocations a Month]]
