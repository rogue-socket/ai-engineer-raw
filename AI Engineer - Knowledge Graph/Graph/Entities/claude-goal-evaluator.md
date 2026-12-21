---
type: kg-entity
kg_id: claude-goal-evaluator
entity_kind: agent
aliases: ["Claude Code goal evaluator"]
tags: ["kg/agent", "topic/evaluation", "topic/agent-harnesses"]
---
# Claude Code goal evaluator

Independent check of a written goal against the conversation transcript.

## Outgoing

- **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · definition · evidence = Conversation transcript. · scope = Checks stated conditions. General content quality requires other evidence or judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-137ad9778970|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **invokes** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-78064b8548c2|Practical Loop Engineering]]
