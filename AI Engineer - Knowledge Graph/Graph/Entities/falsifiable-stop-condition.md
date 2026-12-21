---
type: kg-entity
kg_id: falsifiable-stop-condition
entity_kind: rule
aliases: ["Falsifiable stop condition"]
tags: ["kg/rule", "topic/orchestration"]
---
# Falsifiable stop condition

Criterion with evidence that can show whether a loop should stop.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **requires** this entity · recommendation · scope = Fuzzy subjective design or open-ended exploration needs more human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-34e3d2076c77|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-evaluator|Claude Code goal evaluator]] **validates** this entity · definition · evidence = Conversation transcript. · scope = Checks stated conditions. General content quality requires other evidence or judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-137ad9778970|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-dashboard-goal-example|Dashboard refactor goal example]] **applies** this entity · illustration · evaluator = Lighthouse CLI. · all of = ['score at least 92', 'LCP under 1.8 seconds'] · invariant = Preserve public hook APIs. · attempt rule = Improve at least one metric in each turn. Abort after two turns without improvement. Limit to 10 turns. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-b529a8cebe72|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **uses** this entity · illustration · case = Use the contribution guidelines to classify an unsupported translation proposal. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-f1993ca785a1|Practical Loop Engineering]]
