---
type: kg-entity
kg_id: proactive-agent-loop
entity_kind: process
aliases: ["Proactive agent loop"]
tags: ["kg/process", "topic/orchestration"]
---
# Proactive agent loop

Wake on a relevant trigger, use cross-run context, decide whether to act or ask, and observe the outcome.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · recommendation · scope = Routine work on smaller models and elevated judgment calls on a more capable model. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-970a6d01bb4e|Practical Loop Engineering]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/human-attention-budget|Human attention budget]] · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-c62152e43002|Proactive Agent Engineering]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/missed-opportunity-rate|Missed opportunity rate]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-0ba3ed899584|Proactive Agent Engineering]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/useful-interruption-rate|Useful interruption rate]] · recommendation · measure = Track actions taken on check-ins and time to draft approval, alongside noise. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-fc631977ad1d|Proactive Agent Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-f7a2d928f874|Proactive Agent Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-c36ca800969c|Proactive Agent Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-review|Request human review near the evidence]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-b6c1572f598c|Proactive Agent Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-stay-silent|Finish without interruption]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-110cfe58ff65|Proactive Agent Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-wake|Wake on trigger]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-a39e9ca9d6f4|Proactive Agent Engineering]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · description · scope = Tier in the Claude Code team's taxonomy. Events or schedules trigger tasks, and a separately controlled routine stays active. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-1eda5bb8c033|Practical Loop Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · recommendation · schedule = Periodically revisit traces and update, merge or expire existing memories. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-75086803000d|Proactive Agent Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/langchain-gtm-agent|LangChain GTM agent]] **implements** this entity · illustration · evidence scope = Companion article. · examples = User-requested daily brief and triage of conversations by response need. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-a491de944f77|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/robin-pr-agent|Robin]] **implements** this entity · illustration · evidence scope = Companion article; captions were unavailable. · examples = New PR triggers, Slack contribution decision, short review summary with size and claim action. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-b2b6cc5005be|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sydney-runkle|Sydney Runkle]] **proposes** this entity · proposal · thesis = Human attention and review speed constrain useful autonomy. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-3f5edbec38f3|Proactive Agent Engineering]]
