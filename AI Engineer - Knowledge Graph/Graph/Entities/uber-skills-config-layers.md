---
type: kg-entity
kg_id: uber-skills-config-layers
entity_kind: rule
aliases: ["Uber additive skill configuration"]
tags: ["kg/rule", "topic/agent-skills"]
---
# Uber additive skill configuration

Merge company, team/program, repository, working directory, user and local settings additively.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-aifx|Uber aifx CLI]] **enforces** this entity · description · order = ['company', 'team or program', 'repository', 'working directory', 'user', 'local override'] · clients = ['Claude Code', 'Codex', 'OpenCode', 'Uber internal'] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-0bd976a5384d|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **has constraint** this entity · description · tiers = Domain team-owned with CI and peer approval; Core platform-reviewed and tested; Always-on shared basics for new employees. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-18f281769734|How Uber Evals 1 Million Agent Skill Invocations a Month]]
