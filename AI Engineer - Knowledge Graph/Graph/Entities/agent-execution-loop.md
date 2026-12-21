---
type: kg-entity
kg_id: agent-execution-loop
entity_kind: process
aliases: ["Agent execution loop"]
tags: ["kg/process", "topic/software-factories"]
---
# Agent execution loop

Repeat context gathering, action, and verification until a condition is met.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-1cdc8b2fb24a|Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-d639e5321fce|Software Factories, Light and Dark]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-check|Check action result]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-fdf3ec3d4cd8|Software Factories, Light and Dark]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-context|Gather loop context]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-89c05ac9dab9|Software Factories, Light and Dark]]
- **has value** 10 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = upper typical bound · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-5248abbc93f9|Software Factories, Light and Dark]]
- **has value** 20 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = after this point attention reportedly starts to degrade · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-914328c21d2d|Software Factories, Light and Dark]]
- **has value** 3 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = lower typical bound · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-f8629b89bac8|Software Factories, Light and Dark]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · recommendation · scope = Fuzzy subjective design or open-ended exploration needs more human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-34e3d2076c77|Practical Loop Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/structured-program-control|Structured control flow]] · description · components = ['sequence', 'conditional branching', 'iteration'] · attribution = Coyle connects the loop to Böhm–Jacopini structured programming. · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-096b62679499|Why Agentic Systems Need Ontologies]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **supports** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-f57defea236d|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] **supports** this entity · description · scope = Can encode workflow. The person evaluates whether its assumptions hold and examines independent evidence. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-3ea180e117b9|Agentic Skill Decay]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **contains** this entity · definition · scope = Many harnessed loops are coordinated under organizational ownership. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-8bd0e3ee70f1|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-inner-loop|Agent inner loop]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-ea216c82f1fe|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-ab07dc407391|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-401452c493de|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **subtype of** this entity · description · scope = Tier in the Claude Code team's taxonomy. Events or schedules trigger tasks, and a separately controlled routine stays active. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-1eda5bb8c033|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-directed-loop|Prompt-directed agent loop]] **subtype of** this entity · definition · control = Human reviews each response and supplies the next prompt. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-14c8489fb2d4|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/time-based-agent-loop|Time-based agent loop]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-3bc30b4059f6|Practical Loop Engineering]]
