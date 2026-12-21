---
type: kg-entity
kg_id: instruction-accumulation-loop
entity_kind: process
aliases: ["Accumulating instructions after every error"]
tags: ["kg/process", "topic/context-engineering"]
---
# Accumulating instructions after every error

Each agent mistake prompts another rule, increasing context overhead and reducing adherence.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] · description · cycle = Failure → new rule → higher context volume → declining compliance → another rule. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-3806e094811b|Audit Your Agent Files]]
