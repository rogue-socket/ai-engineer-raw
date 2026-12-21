---
type: kg-entity
kg_id: durable-execution-resume
entity_kind: step
aliases: ["Resume checkpointed execution"]
tags: ["kg/step", "topic/agent-harnesses"]
---
# Resume checkpointed execution

Restart work from saved state rather than beginning the run again.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **has step** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-71bc62c15ead|Build the Workshop Before the Software Factory (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] **branches to** this entity · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · condition = Inference or the wait condition clears and the run can continue. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-83af30309330|Build the Workshop Before the Software Factory (AI Engineering)]]
