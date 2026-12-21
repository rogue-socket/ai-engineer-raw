---
type: kg-entity
kg_id: agent-handoff
entity_kind: activity
aliases: ["Agent handoff"]
tags: ["kg/activity", "topic/orchestration"]
---
# Agent handoff

Transfer work, instructions, or results from one agent role to another.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-needs-info-gap|Missing reply path for a blocked run]] · recommendation · condition = A blocked handoff must tell the human what to do and where to respond. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-d3a88d021f87|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/coordination-overhead|Coordination overhead]] · description · observed risks = Delay, repetition of context, and loss of instruction detail. · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-d3e34d0574e0|7 Agent Orchestration Patterns Backed by Research]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/unknown-effect-outcome|Unknown effect outcome]] · description · condition = Fluent output or timeout alone leaves success unestablished. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-67dcf7994649|Your Sub-Agents Are a Distributed System]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-delegation-contract|Agent delegation contract]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-b93c338b936b|The Future Is Domain-Specific Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **uses** this entity · recommendation · context = Pass task, state, work history, remaining work, and reason for handoff. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-652dbdbda397|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/chatgpt-space|ChatGPT Space]] **supports** this entity · reported · artifact = Living plan or runbook; human and agent editing, mentions and visualizations. · [[AI Engineer - Knowledge Graph/Graph/Sources/kundel-guo-codex-workflows-2026#^a-9ffe242cc030|New Ways of Working with Codex]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **supports** this entity · reported · entry points = Slack, issue trackers and GitHub comments; centralized traces and artifacts. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-deaf23eeabe5|How to Build a Software Factory That Improves Itself]]
