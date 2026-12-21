---
type: kg-entity
kg_id: standard-agent-definition
entity_kind: artifact
aliases: ["Standard agent definition"]
tags: ["kg/artifact", "topic/agent-harnesses"]
---
# Standard agent definition

Typed code packaging an agent, model, prompt, scoped tools, thread behavior and lifecycle.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-8a6869ab3344|Every Company Is Building Agents That Can't Work Together]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-1fc3d0cd27db|Every Company Is Building Agents That Can't Work Together]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-82f10346023a|Every Company Is Building Agents That Can't Work Together]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/model-pinning|Model pinning with fallbacks]] · description · purpose = Pair model capability and cost to the task instead of treating models as interchangeable. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-e71a042534e6|Every Company Is Building Agents That Can't Work Together]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-effect|Scheduled agent effect]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-0d9738bf8646|Every Company Is Building Agents That Can't Work Together]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-thread|Standard Agent thread]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-5bfcd8482224|Every Company Is Building Agents That Can't Work Together]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-rule|Runtime rule]] · recommendation · guidance = Encode process boundary, tools, chosen model, lifecycle and observable outcomes in code. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-2c9006c09561|Every Company Is Building Agents That Can't Work Together]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/typescript|TypeScript]] · description · purpose = Type checking and bundling for distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-b0ba2b92199a|Every Company Is Building Agents That Can't Work Together]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agent-specification|Standard Agent Specification]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026#^a-b4e193bdf789|Every Company Is Building Agents That Can't Work Together]]
