---
type: kg-entity
kg_id: best-of-n-select
entity_kind: step
aliases: ["Select a passing alternative"]
tags: ["kg/step", "topic/orchestration"]
---
# Select a passing alternative

Compare and choose candidates using reproducible criteria.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/automated-evaluator|Automated evaluator]] · recommendation · condition = The selector can identify passing candidates and compute budget covers the attempts. · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-d93c1e16028f|7 Agent Orchestration Patterns Backed by Research]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-generate|Generate Best-of-N alternatives]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n|Best of N]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-a16b4382f167|7 Agent Orchestration Patterns Backed by Research]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n|Best of N]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-3af193b129f6|7 Agent Orchestration Patterns Backed by Research]]
