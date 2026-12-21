---
type: kg-entity
kg_id: netflix-plan-controller
entity_kind: implementation
aliases: ["AI Discover controller"]
tags: ["kg/implementation", "topic/search-recommendations"]
---
# AI Discover controller

Gather context, select and validate a plan, and retrieve only needed member data.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-member-data-and-safety-rules|AI Discover member data and content rules]] · description · mechanism = Limited planner input and typed substitution after validation. Code applies maturity, opt-out and step-level access rules. · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-e82a1ea9cdaa|Engineering AI Discover]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-plan-invariants|AI Discover plan invariants]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-f6fb917551db|Engineering AI Discover]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-record|AI Discover request evidence]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-3607f80d4579|Engineering AI Discover]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-capability-plan|AI Discover capability plan]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-9747db9e411f|Engineering AI Discover]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-harness|Netflix AI Discover intelligence layer]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-0849447e90ac|Engineering AI Discover]]
