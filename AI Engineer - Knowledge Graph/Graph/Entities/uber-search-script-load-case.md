---
type: kg-entity
kg_id: uber-search-script-load-case
entity_kind: experiment
aliases: ["Uber search skill preloading example"]
tags: ["kg/experiment", "topic/agent-skills"]
---
# Uber search skill preloading example

Precompute small necessary script result at load time and avoid one model turn.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · reported · scope = Run a necessary small script at skill load to avoid a model turn. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1876cf202278|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 3 model turns · reported · metric = new turns · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-90729fe6192b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 32 percent reduction · reported · metric = mean cost · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-3e4ef890fb85|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 4 model turns · reported · metric = previous turns · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-6f5c7a44f7fb|How Uber Evals 1 Million Agent Skill Invocations a Month]]
