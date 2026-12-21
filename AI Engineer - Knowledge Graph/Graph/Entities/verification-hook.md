---
type: kg-entity
kg_id: verification-hook
entity_kind: rule
aliases: ["Verification hook"]
tags: ["kg/rule", "topic/verification"]
---
# Verification hook

Deterministic lifecycle trigger that runs a quality check and signals its result.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/integration-check|Integration check]] · recommendation · timing = Lint on file edits, relevant tests at completion, full suite at session end. · retry signal = Exit code 2 reported for triggering correction. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-58eb33e04839|Rethinking Claude Code Best Practices]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-0f27c7706500|Rethinking Claude Code Best Practices]]
