---
type: kg-entity
kg_id: sandbox
entity_kind: environment
aliases: ["Execution sandbox"]
tags: ["kg/environment", "topic/agent-safety", "topic/infrastructure"]
---
# Execution sandbox

An isolated runtime limiting the execution environment and access to resources.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/minimally-privileged-sandbox|Task-limited sandbox privileges]] · illustration · organization = Vercel · scope = Only secrets needed by the specific task. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-842572d3e34b|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** this entity · definition · other components = ['tools', 'durable memory', 'completion gates'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-bfecd29e90ab|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] **uses** this entity · reported · scope = Isolation and least-privilege environment, as summarized from raw technical controls. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-059fb43ea674|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] **uses** this entity · recommendation · scope = Worktrees isolate checkouts. Sensitive unattended operations need environment and credential isolation too. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-c168a1d6532d|Brownfield Agentic Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-cloud-session|Claude cloud session]] **instance of** this entity · description · condition = Fresh remote checkout; restricted network, injected secrets, separate from local keys; survives closing laptop. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-eabe2951a2ea|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-local-command-sandbox|Claude local command sandbox]] **instance of** this entity · description · scope = Enforce local command process, file and network boundaries; some hooks, agent operations and MCP servers are outside that boundary. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-7831d95f2c07|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-isolated-vm|Cognition isolated agent VM]] **instance of** this entity · reported · previous = Shared staging and live dependencies. · impact = Reduced dependence on local machines and keys. · [[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026#^a-2684c6a2430f|40× More Merged PRs With 2.7× the Engineers]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **runs in** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-eb1128ea55f0|The Future Is Domain-Specific Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] **modifies** this entity · proposal · effect = Suspend sandbox along with agent while long or flex-scheduled inference is paused. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-9b9f55af270a|Build the Workshop Before the Software Factory (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] **runs in** this entity · recommendation · scope = Isolated cloud environment for triage, implementation, and testing. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-5fd0772eb8a8|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **runs in** this entity · reported · controls = One network-restricted sandbox per agent, live tool monitoring and offline checks every ten minutes. · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-9340bc12ea30|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **uses** this entity · description · implementation = Docker containers. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-33e3dd1c37ea|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **runs in** this entity · description · purpose = Limit credentials and access per run, preserve auditability and central controls. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-5f4531a5cae0|How to Build a Software Factory That Improves Itself]]
