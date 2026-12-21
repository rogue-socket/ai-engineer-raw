---
type: kg-entity
kg_id: netflix-discover-memory-read
entity_kind: step
aliases: ["Load required member context"]
tags: ["kg/step", "topic/context-engineering", "topic/agent-memory"]
---
# Load required member context

Fetch data needed by the accepted plan from Memory Hub.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-acknowledge|Acknowledge a generation request]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = Generation is required. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-9f4254eea4bd|Engineering AI Discover]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-execute|Execute typed capabilities]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = The accepted plan can execute inline without generation. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-ca7feec82471|Engineering AI Discover]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-memory-hub|Netflix Memory Hub]] · description · scope = Retrieve only what the plan declares. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-02f745088580|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-plan-validate|Validate plan and fill typed parameters]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] · condition = The plan passes validation. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-ed0f0e1b178d|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|AI Discover request workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-8ca872e846b7|Engineering AI Discover]]
