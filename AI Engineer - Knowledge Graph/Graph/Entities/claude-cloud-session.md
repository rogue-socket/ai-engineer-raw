---
type: kg-entity
kg_id: claude-cloud-session
entity_kind: environment
aliases: ["Claude cloud session"]
tags: ["kg/environment", "topic/agent-harnesses"]
---
# Claude cloud session

Separate machine with fresh checkout and restricted access that continues remotely.

## Outgoing

- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · condition = Fresh remote checkout; restricted network, injected secrets, separate from local keys; survives closing laptop. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-eabe2951a2ea|Rethinking Claude Code Best Practices]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/hard-deny-rule|Hard deny rule]] · recommendation · condition = Commits and connector messages can affect external systems even from a disposable VM. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-eae895fb5a68|Rethinking Claude Code Best Practices]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/cloud-session-adoption|Cloud session adoption trial]] **runs in** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-d89ba1690095|Rethinking Claude Code Best Practices]]
