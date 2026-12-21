---
type: kg-entity
kg_id: uber-warehouse-skill-ablation
entity_kind: experiment
aliases: ["Uber warehouse skill ablation"]
tags: ["kg/experiment", "topic/evaluation", "topic/agent-skills"]
---
# Uber warehouse skill ablation

Blind baseline-versus-enabled comparison for a warehouse query skill.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · reported · controls = Blind judge with variance band; can ablate parts or words as well as entire skills. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-ec7eb3048c98|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 13 percent more · reported · metric = tool calls from baseline · baseline = No warehouse-query skill versus equipped runs. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-6187340b6558|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 31 percent longer · reported · metric = baseline task duration · baseline = No warehouse-query skill versus equipped runs. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5d4ab82abc16|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 6 times as many · reported · metric = baseline tool errors · baseline = No warehouse-query skill versus equipped runs. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-38e1bff04846|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 87 percent of blind comparisons · reported · metric = losses by baseline · baseline = No warehouse-query skill versus equipped runs. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-9b96bf6e7776|How Uber Evals 1 Million Agent Skill Invocations a Month]]
