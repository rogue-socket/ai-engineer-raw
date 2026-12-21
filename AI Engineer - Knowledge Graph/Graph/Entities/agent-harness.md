---
type: kg-entity
kg_id: agent-harness
entity_kind: system
aliases: ["Agent harness"]
tags: ["kg/system", "topic/agent-harnesses"]
---
# Agent harness

Software that manages model interaction, available tools, execution, and agent control flow.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-tool-request|Model tool request]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-2f5317edc30d|My Last Video About AI Harnesses]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] · definition · other parts = Procedural skills, governed plugin access, permissions, tests, logs and recovery. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-05a81260ec6e|Brownfield Agentic Engineering]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-144d33f29802|Software Factories, Light and Dark]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-3a10694927d0|My Last Video About AI Harnesses]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime|Agent runtime]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-854ebc19c121|Modern Post-Training]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-f57defea236d|Software Factories, Light and Dark]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · other components = ['instructions', 'sandbox', 'orchestration', 'hooks', 'observability'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-823ea6ba0b69|The New Software Lifecycle]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · definition · other components = ['tools', 'durable memory', 'completion gates'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-bfecd29e90ab|Software Factories, Light and Dark]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-c0e94e1d115e|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **depends on** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-1cdc8b2fb24a|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-ui|Agent interface]] **exposes** this entity · description · boundary = The interface presents workflow to human; the harness implements tool behavior. · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-420b43da1f21|My Last Video About AI Harnesses]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-8444c8188275|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] **evaluates** this entity · recommendation · control = Keep tasks and scoring fixed; vary one component at a time. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-0b9398f18d8c|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025#^a-74bd324e690c|RL Environments at Scale]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-portability|Agent runtime portability]] **requires** this entity · description · constraint = Explicit integration of the skills, tools, permissions and configuration of each runtime. · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-272f77649c82|My Last Video About AI Harnesses]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-v1|Verifiers V1]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-6945bc3e26c9|Modern Post-Training]]
