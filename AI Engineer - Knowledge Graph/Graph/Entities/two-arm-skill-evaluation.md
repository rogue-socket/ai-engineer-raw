---
type: kg-entity
kg_id: two-arm-skill-evaluation
entity_kind: method
aliases: ["With-and-without skill evaluation"]
tags: ["kg/method", "topic/evaluation", "topic/agent-skills"]
---
# With-and-without skill evaluation

Compare results for the same task or test item with skill exposure and a baseline without exposure.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · recommendation · other metrics = ['task pass rate', 'completion time'] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-64f8eb10dae4|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] **applies** this entity · recommendation · scope = Run the task using the raw model and harness as the comparison arm. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-9c17f1a281f7|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-plugin-live-eval|Osmani plugin live evaluation]] **applies** this entity · description · scope = Whole plugin enabled versus absent on live Claude Code, with delta in judged answer properties. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-3ce4231c99ec|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **applies** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-74cf080503ba|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] **proposes** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-cb94ff6dcb08|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-blind-skill-eval|Pstack eval playbook]] **applies** this entity · description · scope = Blind arms; inspect real file-opening behavior in transcripts, not descriptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c0b39c103f68|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-warehouse-skill-ablation|Uber warehouse skill ablation]] **applies** this entity · reported · controls = Blind judge with variance band; can ablate parts or words as well as entire skills. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-ec7eb3048c98|How Uber Evals 1 Million Agent Skill Invocations a Month]]
