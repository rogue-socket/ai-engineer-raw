---
type: kg-entity
kg_id: uber-skill-eval-suite
entity_kind: method
aliases: ["Uber skill evaluation suite"]
tags: ["kg/method", "topic/evaluation", "topic/agent-skills"]
---
# Uber skill evaluation suite

Assess deterministic golden checks, real-world trajectories and author judgment in several environments.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-sensitivity|Skill evaluation sensitivity]] · description · scope = Imperfect scores can be informative. Ground model judges in fresh author annotations. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-bfdbf2b8e5c3|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 15 percent of suite · reported · metric = author-evaluated · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1f7eb1a5f15b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 5 percent of suite · reported · metric = golden cases · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-082dc2579ec2|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 80 percent of suite · reported · metric = real prompts with trajectory rating · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-30b92549cc8d|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-cleanroom|Uber clean-room skill testing]] · description · discovered = Hidden local paths, caches and OS-tool assumptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-cc05d6df705b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trajectory-evaluation|Agent trajectory evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-f41b05512a9c|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-6274a51d0f5b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
