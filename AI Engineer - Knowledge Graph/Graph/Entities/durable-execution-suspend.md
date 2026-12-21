---
type: kg-entity
kg_id: durable-execution-suspend
entity_kind: step
aliases: ["Suspend agent and sandbox"]
tags: ["kg/step", "topic/agent-safety", "topic/infrastructure"]
---
# Suspend agent and sandbox

Release active resources while waiting for inference or another wake condition.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-resume|Resume checkpointed execution]] · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · condition = Inference or the wait condition clears and the run can continue. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-83af30309330|Build the Workshop Before the Software Factory (AI Engineering)]]
- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · proposal · effect = Suspend sandbox along with agent while long or flex-scheduled inference is paused. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-9b9f55af270a|Build the Workshop Before the Software Factory (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **has step** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-d2ce71c602c2|Build the Workshop Before the Software Factory (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-checkpoint|Checkpoint agent state]] **precedes** this entity · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-4774756878c4|Build the Workshop Before the Software Factory (AI Engineering)]]
