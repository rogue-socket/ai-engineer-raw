---
type: kg-source
kg_id: martin-agent-coordination-memory-2026
document_key: "youtube:wrfbI5eyLAI"
raw_sha256: 83e7babdce119f07ea762ddb20265d114735d8edabcb8c03ca382a28dce821ae
summary_sha256: 6d2006d3016274c6b4ded2269c3d5acf78084818bed28c012d2c3ca43f0d6887
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-memory", "topic/orchestration", "topic/verification"]
source_url: "https://youtu.be/wrfbI5eyLAI"
published: "2026-11-26"
---
# 1,000 Claude Agents Formalized Fermat’s Last Theorem

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Raw note]] · [[AI Engineer - Structured/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Structured note]]

[Published source](https://youtu.be/wrfbI5eyLAI)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lance-martin|Lance Martin]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r18|r18]] [[#Evidence s01|s01]] ^a-c560efff1e09
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-formalization|Formalize Fermat’s Last Theorem in Lean]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lean|Lean]] · reported · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-1661e7a9c19f
- [[AI Engineer - Knowledge Graph/Graph/Entities/earlier-fermat-run|Earlier scaffolded formalization run]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-formalization|Formalize Fermat’s Last Theorem in Lean]] · reported · agents = Approximately twelve · human support = Significant researcher support · [[#Evidence r04|r04]] [[#Evidence r09|r09]] ^a-6cf25df5e179
- [[AI Engineer - Knowledge Graph/Graph/Entities/earlier-fermat-run|Earlier scaffolded formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prove-it-to-me|Prove It To Me]] · reported · capability = Queryable proof state. · [[#Evidence r04|r04]] ^a-a3b4f915bf4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-formalization|Formalize Fermat’s Last Theorem in Lean]] · reported · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-40a86cd0a2d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fable-5-2|Claude Fable 5.2]] · reported · [[#Evidence r03|r03]] [[#Evidence r05|r05]] ^a-4f1e30426f0d
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git|Git]] · reported · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-fdff472d842e
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sql-database|SQL database]] · reported · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-365c0ff0e1cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · reported · controls = One network-restricted sandbox per agent, live tool monitoring and offline checks every ten minutes. · [[#Evidence r05|r05]] ^a-9340bc12ea30
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prove-it-to-me|Prove It To Me]] · reported · polarity = negative · scope = No specialized proof harness or human steering of the proof in this run. · [[#Evidence r05|r05]] [[#Evidence r09|r09]] ^a-fab4dd9ee46a
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-bee90c163034
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-announcement-table|Fermat announcements table]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-71826d01b8a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-assignment-table|Fermat worker assignments table]] · reported · behavior = Reassign workers when progress changes; agent teams form task trees. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-304651bf0c92
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-progress-notes|Fermat progress notes]] · reported · [[#Evidence r07|r07]] ^a-7acdd3cd3547
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-landed-table|Fermat landed-work table]] · reported · [[#Evidence r07|r07]] ^a-1c5461d0de6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/incorrect-durable-memory|Incorrect durable memory]] · proposal · motivation = In-session writing is local and myopic; offline review can reconcile it. · [[#Evidence r10|r10]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r18|r18]] ^a-0ca8fe3124c8
- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/in-session-note-step|Record useful memory during the session]] · description · [[#Evidence r10|r10]] [[#Evidence r13|r13]] ^a-f0b5bbd9b277
- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-review|Review recorded experience offline]] · description · [[#Evidence r13|r13]] ^a-ff34ca2fb46f
- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] · description · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r16|r16]] ^a-f4bcee6e200b
- [[AI Engineer - Knowledge Graph/Graph/Entities/in-session-note-step|Record useful memory during the session]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · description · [[#Evidence r10|r10]] [[#Evidence r13|r13]] ^a-f587287c4733
- [[AI Engineer - Knowledge Graph/Graph/Entities/in-session-note-step|Record useful memory during the session]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-review|Review recorded experience offline]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · [[#Evidence r13|r13]] ^a-3d2aef954c7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-review|Review recorded experience offline]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-session-transcript|Agent session transcript]] · description · [[#Evidence r13|r13]] ^a-6e1c4c7780f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-review|Review recorded experience offline]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · description · [[#Evidence r13|r13]] ^a-0f8c6d1cf84d
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-review|Review recorded experience offline]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · [[#Evidence r13|r13]] ^a-2a121a9b2d6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · description · scope = Repair errors or promote salient knowledge into future session context. · [[#Evidence r13|r13]] [[#Evidence r14|r14]] ^a-7e06bec74c88
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-built-wiki|Agent-built wiki]] · illustration · [[#Evidence r13|r13]] [[#Evidence r15|r15]] ^a-8ac61c81896a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-clb|Continual learning benchmark memory comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · reported · workload = 40 database questions, each in a fresh session; optional notes directory. · comparison = Low uplift for Sonnet 4.6; newer models gained more on the same basic setup. · [[#Evidence r11|r11]] ^a-bf4c2af81955
- [[AI Engineer - Knowledge Graph/Graph/Entities/pokemon-memory-experiment|Pokémon memory comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · reported · comparison = Fable 5 left shorter strategic notes and got further than Sonnet 3.7, which accumulated irrelevant notes. · interpretation = Correlation in the demonstration. · [[#Evidence r12|r12]] ^a-a0b3fe093cc5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pokemon-memory-experiment|Pokémon memory comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · reported · outcome = Corrected a false location note and allowed progress past repeated failure. · [[#Evidence r14|r14]] ^a-648de72de96e
- [[AI Engineer - Knowledge Graph/Graph/Entities/stainless-wiki-eval|Stainless company wiki evaluation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-built-wiki|Agent-built wiki]] · reported · sample size = 25 · source = Anonymized documents and Slack. · outcome = Combined wiki and search outperformed either alone in this evaluation. · [[#Evidence r15|r15]] ^a-ba33856008ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/stainless-wiki-eval|Stainless company wiki evaluation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-search|Semantic search]] · reported · baseline accuracy percent = 53 · approximate = True · [[#Evidence r15|r15]] ^a-031dab242351
- [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/wiki-placeholder-gap|Wiki placeholder gap]] · illustration · example = Filled missing pages and added an index on a separate benchmark. · [[#Evidence r16|r16]] ^a-b3c389136b9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **has value** 1000 agents · reported · composition = One lead and 999 helpers · source correction = Raw r06 says 9,999 helpers; corrected structured note and other spans give 999. · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-7454df22c531
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-fermat-run|1,000-agent Fable formalization run]] **has value** 30 hours · reported · approximate = True · [[#Evidence r03|r03]] [[#Evidence r08|r08]] [[#Evidence s01|s01]] ^a-61238f5cf785
- [[AI Engineer - Knowledge Graph/Graph/Entities/fermat-coordination-loop|Fermat lead coordination loop]] **has value** 5 minutes · reported · measurement = Approximate time until the lead created the coordination tables · [[#Evidence r07|r07]] ^a-b19f93c8e9bb

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and talk URL.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-c560efff1e09|a-c560efff1e09]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-c560efff1e09|a-c560efff1e09]] [[#^a-1661e7a9c19f|a-1661e7a9c19f]] [[#^a-40a86cd0a2d4|a-40a86cd0a2d4]] [[#^a-4f1e30426f0d|a-4f1e30426f0d]] [[#^a-fdff472d842e|a-fdff472d842e]] [[#^a-365c0ff0e1cb|a-365c0ff0e1cb]] [[#^a-7454df22c531|a-7454df22c531]] [[#^a-61238f5cf785|a-61238f5cf785]]
- r04 · Raw 11–11 · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · [[#Evidence r04|evidence]] for [[#^a-1661e7a9c19f|a-1661e7a9c19f]] [[#^a-6cf25df5e179|a-6cf25df5e179]] [[#^a-a3b4f915bf4b|a-a3b4f915bf4b]]
- r05 · Raw 13–13 · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · [[#Evidence r05|evidence]] for [[#^a-40a86cd0a2d4|a-40a86cd0a2d4]] [[#^a-4f1e30426f0d|a-4f1e30426f0d]] [[#^a-fdff472d842e|a-fdff472d842e]] [[#^a-365c0ff0e1cb|a-365c0ff0e1cb]] [[#^a-9340bc12ea30|a-9340bc12ea30]] [[#^a-fab4dd9ee46a|a-fab4dd9ee46a]] [[#^a-7454df22c531|a-7454df22c531]]
- r06 · Raw 15–15 · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · [[#Evidence r06|evidence]] for [[#^a-365c0ff0e1cb|a-365c0ff0e1cb]] [[#^a-7454df22c531|a-7454df22c531]]
- r07 · Raw 20–20 · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · [[#Evidence r07|evidence]] for [[#^a-bee90c163034|a-bee90c163034]] [[#^a-71826d01b8a0|a-71826d01b8a0]] [[#^a-304651bf0c92|a-304651bf0c92]] [[#^a-7acdd3cd3547|a-7acdd3cd3547]] [[#^a-1c5461d0de6d|a-1c5461d0de6d]] [[#^a-7454df22c531|a-7454df22c531]] [[#^a-b19f93c8e9bb|a-b19f93c8e9bb]]
- r08 · Raw 22–22 · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · [[#Evidence r08|evidence]] for [[#^a-bee90c163034|a-bee90c163034]] [[#^a-71826d01b8a0|a-71826d01b8a0]] [[#^a-304651bf0c92|a-304651bf0c92]] [[#^a-61238f5cf785|a-61238f5cf785]]
- r09 · Raw 24–24 · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · [[#Evidence r09|evidence]] for [[#^a-6cf25df5e179|a-6cf25df5e179]] [[#^a-fab4dd9ee46a|a-fab4dd9ee46a]] [[#^a-bee90c163034|a-bee90c163034]]
- r10 · Raw 29–29 · 3. Memory: "Understood Backwards, Lived Forwards" · [[#Evidence r10|evidence]] for [[#^a-0ca8fe3124c8|a-0ca8fe3124c8]] [[#^a-f0b5bbd9b277|a-f0b5bbd9b277]] [[#^a-f587287c4733|a-f587287c4733]]
- r11 · Raw 31–31 · 3. Memory: "Understood Backwards, Lived Forwards" · [[#Evidence r11|evidence]] for [[#^a-bf4c2af81955|a-bf4c2af81955]]
- r12 · Raw 33–33 · 3. Memory: "Understood Backwards, Lived Forwards" · [[#Evidence r12|evidence]] for [[#^a-a0b3fe093cc5|a-a0b3fe093cc5]]
- r13 · Raw 38–38 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · [[#Evidence r13|evidence]] for [[#^a-0ca8fe3124c8|a-0ca8fe3124c8]] [[#^a-f0b5bbd9b277|a-f0b5bbd9b277]] [[#^a-ff34ca2fb46f|a-ff34ca2fb46f]] [[#^a-f4bcee6e200b|a-f4bcee6e200b]] [[#^a-f587287c4733|a-f587287c4733]] [[#^a-3d2aef954c7a|a-3d2aef954c7a]] [[#^a-6e1c4c7780f7|a-6e1c4c7780f7]] [[#^a-0f8c6d1cf84d|a-0f8c6d1cf84d]] [[#^a-2a121a9b2d6b|a-2a121a9b2d6b]] [[#^a-7e06bec74c88|a-7e06bec74c88]] [[#^a-8ac61c81896a|a-8ac61c81896a]]
- r14 · Raw 40–40 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · [[#Evidence r14|evidence]] for [[#^a-0ca8fe3124c8|a-0ca8fe3124c8]] [[#^a-f4bcee6e200b|a-f4bcee6e200b]] [[#^a-7e06bec74c88|a-7e06bec74c88]] [[#^a-648de72de96e|a-648de72de96e]]
- r15 · Raw 42–42 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · [[#Evidence r15|evidence]] for [[#^a-8ac61c81896a|a-8ac61c81896a]] [[#^a-ba33856008ed|a-ba33856008ed]] [[#^a-031dab242351|a-031dab242351]]
- r16 · Raw 44–44 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · [[#Evidence r16|evidence]] for [[#^a-f4bcee6e200b|a-f4bcee6e200b]] [[#^a-b3c389136b9a|a-b3c389136b9a]]
- r17 · Raw 47–47 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · metadata · Classification and talk URL.
- r18 · Raw 49–49 · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · [[#Evidence r18|evidence]] for [[#^a-c560efff1e09|a-c560efff1e09]] [[#^a-0ca8fe3124c8|a-0ca8fe3124c8]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-c560efff1e09|a-c560efff1e09]] [[#^a-1661e7a9c19f|a-1661e7a9c19f]] [[#^a-40a86cd0a2d4|a-40a86cd0a2d4]] [[#^a-fdff472d842e|a-fdff472d842e]] [[#^a-61238f5cf785|a-61238f5cf785]]
- s02 · Structured 17–17 · Topics covered · navigation · Section list and topic references.
- s03 · Structured 18–18 · Topics covered · navigation · Section list and topic references.
- s04 · Structured 19–19 · Topics covered · navigation · Section list and topic references.
- s05 · Structured 20–20 · Topics covered · navigation · Section list and topic references.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section list and topic references.
- s07 · Structured 25–25 · Knowledge graph · navigation · Section list and topic references.
- s08 · Structured 29–29 · Source correction · [[#Evidence s08|evidence]] for [[#^a-7454df22c531|a-7454df22c531]]

### Evidence r02

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic** (`[https://youtu.be/wrfbI5eyLAI](https://youtu.be/wrfbI5eyLAI)`), published on **2026-11-26** by **AI Engineer** (18m 42s), focusing on coding agents, multi-agent orchestration, engineering setups/harnesses, and agent memory.

### Evidence r03

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · High-Level Overview · lines 7–7

> **Lance Martin** of Anthropic tells two stories about pushing Claude's frontier capabilities: a **multi-agent** story, where a team of **1,000 Claude (Fable 5.2) agents** formalized Fermat's Last Theorem in **Lean** over ~30 hours using nothing but Git and a SQL database—no domain-specific harness and no human steering on the solution—and a **memory** story about how stronger models know what to write down, read back, and later "dream" over to fix mistakes and build durable knowledge [​[00:24](https://youtu.be/wrfbI5eyLAI?t=24)], [​[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [​[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [​[07:19](https://youtu.be/wrfbI5eyLAI?t=439)].

### Evidence r04

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · lines 11–11

> - **The September result (with scaffolding):** Anthropic first formalized Andrew Wiles' famously painstaking proof (originally a 7-year, manual effort) using a team of roughly a dozen agents, a purpose-built orchestration platform called **"Prove It To Me"** (which manages proof state and gives agents a queryable graph—effectively a domain-specific harness), and significant researcher support [​[00:49](https://youtu.be/wrfbI5eyLAI?t=49)], [​[01:50](https://youtu.be/wrfbI5eyLAI?t=110)], [​[02:06](https://youtu.be/wrfbI5eyLAI?t=126)], [​[02:46](https://youtu.be/wrfbI5eyLAI?t=166)].

### Evidence r05

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · lines 13–13

> - **The new test (no scaffolding):** For the Fable 5.2 launch, Martin scaled to **1,000 agents** doing the same formalization with **no domain-specific harness, no "Prove It To Me," and no human steering of the solution**—only Git and a database as shared primitives, each agent in its own sandboxed, network-restricted environment, with real-time tool-call monitoring (for escapes) and offline monitoring every 10 minutes for safety [​[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [​[02:37](https://youtu.be/wrfbI5eyLAI?t=157)], [​[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [​[03:15](https://youtu.be/wrfbI5eyLAI?t=195)], [​[03:23](https://youtu.be/wrfbI5eyLAI?t=203)].

### Evidence r06

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives · lines 15–15

> - **Minimal prompting:** The setup established one lead agent and 9,999 helper agents, gave them awareness of Git, the database, and the problem statement—and that was effectively the entire prompt [​[03:39](https://youtu.be/wrfbI5eyLAI?t=219)], [​[03:47](https://youtu.be/wrfbI5eyLAI?t=227)].

### Evidence r07

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · lines 20–20

> - **Self-built coordination tables in the first 5 minutes:** Without being told to, the lead agent created its own database tables—an announcement table, a worker/role-assignment table, a notes table for progress updates, and a "landed" table tracking what work had actually shipped—to orchestrate the other 999 agents [​[04:02](https://youtu.be/wrfbI5eyLAI?t=242)], [​[04:13](https://youtu.be/wrfbI5eyLAI?t=253)], [​[04:17](https://youtu.be/wrfbI5eyLAI?t=257)].

### Evidence r08

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · lines 22–22

> - **Self-reassignment over a 30-hour run:** Visualizing reads/writes to these tables over time shows the lead issuing global announcements and reassigning workers to different parts of the theorem's ~60 statements as progress was made, with agents building their own task-tree abstractions (e.g., for one of the harder sub-statements) and reallocating themselves as work completed [​[04:35](https://youtu.be/wrfbI5eyLAI?t=275)], [​[05:19](https://youtu.be/wrfbI5eyLAI?t=319)], [​[05:27](https://youtu.be/wrfbI5eyLAI?t=327)], [​[05:52](https://youtu.be/wrfbI5eyLAI?t=352)].

### Evidence r09

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 2. Emergent Coordination: The Lead Agent Builds Its Own Tools · lines 24–24

> - **Key takeaway on harnesses:** Agents are now advanced enough to construct the coordination primitives they need for a long-horizon task themselves—going from "12 agents + heavy domain scaffolding + researcher support" to "1,000 agents + Git/DB + safety monitoring" without losing the ability to self-organize [​[04:07](https://youtu.be/wrfbI5eyLAI?t=247)], [​[06:40](https://youtu.be/wrfbI5eyLAI?t=400)], [​[07:04](https://youtu.be/wrfbI5eyLAI?t=424)], [​[07:11](https://youtu.be/wrfbI5eyLAI?t=431)].

### Evidence r10

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 3. Memory: "Understood Backwards, Lived Forwards" · lines 29–29

> - **The core paradox:** Citing Kierkegaard, Martin frames agent memory writing as inherently myopic—agents jot things down greedily, in-the-moment, within a single session—while memory needs to function as a globally coherent, non-redundant map the agent can later reflect on, mirroring the human hippocampus (daily/short-term memory) vs. neocortex (long-term knowledge) split, with sleep/dreaming believed to consolidate the former into the latter [​[07:50](https://youtu.be/wrfbI5eyLAI?t=470)], [​[08:06](https://youtu.be/wrfbI5eyLAI?t=486)], [​[08:35](https://youtu.be/wrfbI5eyLAI?t=515)], [​[08:43](https://youtu.be/wrfbI5eyLAI?t=523)].

### Evidence r11

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 3. Memory: "Understood Backwards, Lived Forwards" · lines 31–31

> - **Stronger models use memory better, with no special prompting:** On an open-source continual-learning benchmark (CLB)—40 sequential questions about a database, each a fresh session, with an optional notes directory—giving memory to Sonnet 4.6 barely helped (it doesn't reliably know when to write or read memory), while progressively newer/stronger models (Sonnet 5, Opus, etc.) extract more benefit from the same bare instruction ("a directory is available, use it if you want") [​[09:05](https://youtu.be/wrfbI5eyLAI?t=545)], [​[09:21](https://youtu.be/wrfbI5eyLAI?t=561)], [​[09:45](https://youtu.be/wrfbI5eyLAI?t=585)], [​[10:15](https://youtu.be/wrfbI5eyLAI?t=615)], [​[10:22](https://youtu.be/wrfbI5eyLAI?t=622)].

### Evidence r12

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 3. Memory: "Understood Backwards, Lived Forwards" · lines 33–33

> - **Pokemon memory, Sonnet 3.7 vs. Fable 5:** Given a free-form memory directory while playing Pokemon, Sonnet 3.7 wrote indiscriminately—producing a huge, "disgusting," unwieldy directory of mostly irrelevant notes and performing worse in-game—while Fable 5's memory directory stayed small and tight, full of strategic/tactical insight not easily re-derived from game state, correlating with much further in-game progress [​[10:53](https://youtu.be/wrfbI5eyLAI?t=653)], [​[11:21](https://youtu.be/wrfbI5eyLAI?t=681)], [​[11:29](https://youtu.be/wrfbI5eyLAI?t=689)], [​[11:45](https://youtu.be/wrfbI5eyLAI?t=705)].

### Evidence r13

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · lines 38–38

> - **Transcripts → notes → dreaming:** Martin frames transcripts as memory's raw foundation (searchable but unwieldy, mostly non-salient), notes as a lighter in-session distillation, and **dreaming** as a further step where Claude reflects over transcripts and notes afterward to re-represent them—building wikis, promoting key memories into context injected into every future session, and generally doing more than real-time note-taking allows [​[12:54](https://youtu.be/wrfbI5eyLAI?t=774)], [​[13:00](https://youtu.be/wrfbI5eyLAI?t=780)], [​[13:25](https://youtu.be/wrfbI5eyLAI?t=805)], [​[13:40](https://youtu.be/wrfbI5eyLAI?t=820)].

### Evidence r14

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · lines 40–40

> - **Dreaming rescues a "poisoned" memory:** In the Pokemon run, Claude once wrote an incorrect note about a landmark's location, which trapped it in a repeating failure loop (falling through a trap door back to a prior level) every time it revisited that point. Running dreaming over the transcript/notes let Claude detect and correct the bad memory, after which gameplay progressed past the stuck point—shown concretely via trajectory plots where "raw memory" keeps crashing into the same regression and "memory + dreaming" breaks through it [​[13:56](https://youtu.be/wrfbI5eyLAI?t=836)], [​[14:19](https://youtu.be/wrfbI5eyLAI?t=859)], [​[14:36](https://youtu.be/wrfbI5eyLAI?t=876)], [​[14:47](https://youtu.be/wrfbI5eyLAI?t=887)], [​[15:09](https://youtu.be/wrfbI5eyLAI?t=909)].

### Evidence r15

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · lines 42–42

> - **Building a company wiki from raw corpus:** Using an anonymized dataset from Anthropic's Stainless acquisition (documents + Slack messages) and a 25-question eval answerable only from that corpus, a raw semantic-search baseline scored ~53%; letting Claude build a **wiki** representation from the same corpus scored progressively higher as more "dreaming compute" was spent, and combining the wiki with the search tool beat either alone [​[15:33](https://youtu.be/wrfbI5eyLAI?t=933)], [​[15:56](https://youtu.be/wrfbI5eyLAI?t=956)], [​[16:18](https://youtu.be/wrfbI5eyLAI?t=978)], [​[16:32](https://youtu.be/wrfbI5eyLAI?t=992)], [​[17:03](https://youtu.be/wrfbI5eyLAI?t=1023)].

### Evidence r16

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · lines 44–44

> - **Dreaming fills gaps left by incomplete representations:** On a separate benchmark, an initial Claude-built wiki had placeholder pages that were never filled in; running dreaming over the existing wiki let Claude detect and fill those gaps (and even build an index), reinforcing dreaming as a general mechanism for applying extra compute to correct mistakes and complete partial memory representations [​[17:19](https://youtu.be/wrfbI5eyLAI?t=1039)], [​[17:35](https://youtu.be/wrfbI5eyLAI?t=1055)], [​[17:52](https://youtu.be/wrfbI5eyLAI?t=1072)], [​[18:05](https://youtu.be/wrfbI5eyLAI?t=1085)].

### Evidence r18

[[AI Engineer - Raw/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · 4. "Dreaming": Reflecting Over Memory to Fix and Build It · lines 49–49

> This video directly covers Lance Martin's two Anthropic case studies: a 1,000-agent, harness-free, self-coordinating team formalizing Fermat's Last Theorem, and the "writing vs. dreaming" memory framework—with concrete benchmark, Pokemon, and company-wiki results—showing how stronger models write, read, and later consolidate their own memory.

### Evidence s01

[[AI Engineer - Structured/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · Overview · lines 13–13

> **Lance Martin** of Anthropic tells two stories about pushing Claude's frontier capabilities: a **multi-agent** story, where a team of **1,000 Claude (Fable 5.2) agents** formalized Fermat's Last Theorem in **Lean** over ~30 hours using nothing but Git and a SQL database—no domain-specific harness and no human steering on the solution—and a **memory** story about how stronger models know what to write down, read back, and later "dream" over to fix mistakes and build durable knowledge [​[00:24](https://youtu.be/wrfbI5eyLAI?t=24)], [​[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [​[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [​[07:19](https://youtu.be/wrfbI5eyLAI?t=439)].

### Evidence s08

[[AI Engineer - Structured/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Source note]] · Source correction · lines 29–29

> The run used one lead agent and **999 helpers**, for 1,000 total. The preserved summary below has a typo in its “Minimal prompting” bullet. [AI Engineer’s talk page](https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last)

<!-- kg-data
{
  "id": "martin-agent-coordination-memory-2026",
  "raw": "1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic.md",
  "title": "1,000 Claude Agents Formalized Fermat’s Last Theorem",
  "source_kind": "talk",
  "url": "https://youtu.be/wrfbI5eyLAI",
  "published": "2026-11-26",
  "entities": {
    "lance-martin": [
      "Lance Martin",
      "person",
      "Anthropic presenter of the Lean formalization and agent-memory demonstrations."
    ],
    "fermat-formalization": [
      "Formalize Fermat’s Last Theorem in Lean",
      "task",
      "Produce a machine-checked formalization of the theorem and proof."
    ],
    "lean": [
      "Lean",
      "technology",
      "Formal proof environment used for the reported exercise."
    ],
    "git": [
      "Git",
      "technology",
      "Version control used for shared work and revisions."
    ],
    "sql-database": [
      "SQL database",
      "technology",
      "Relational store used for shared coordination state."
    ],
    "prove-it-to-me": [
      "Prove It To Me",
      "implementation",
      "Domain harness managing an inspectable proof-state graph."
    ],
    "earlier-fermat-run": [
      "Earlier scaffolded formalization run",
      "experiment",
      "Initial run using a specialized proof harness and researcher support."
    ],
    "fable-fermat-run": [
      "1,000-agent Fable formalization run",
      "experiment",
      "Large-scale reported Lean formalization using Git, database and safety monitoring."
    ],
    "fermat-announcement-table": [
      "Fermat announcements table",
      "artifact",
      "Shared table for messages from the lead to workers."
    ],
    "fermat-assignment-table": [
      "Fermat worker assignments table",
      "artifact",
      "Shared assignment state used for allocation and reassignment."
    ],
    "fermat-progress-notes": [
      "Fermat progress notes",
      "artifact",
      "Worker updates on unfinished or completed proof work."
    ],
    "fermat-landed-table": [
      "Fermat landed-work table",
      "artifact",
      "Shared state tracking work that actually shipped."
    ],
    "fermat-coordination-loop": [
      "Fermat lead coordination loop",
      "process",
      "Use shared tables to announce work, assign workers and reassign as proofs progress."
    ],
    "agent-session-transcript": [
      "Agent session transcript",
      "artifact",
      "Original retained record of an agent session."
    ],
    "agent-memory-note": [
      "Agent memory note",
      "artifact",
      "Durable summary of information from one or more interactions."
    ],
    "memory-consolidation": [
      "Agent memory consolidation",
      "process",
      "Review stored notes and transcripts to repair or promote durable knowledge."
    ],
    "in-session-note-step": [
      "Record useful memory during the session",
      "step",
      "Distill salient knowledge from a live agent session into notes."
    ],
    "offline-memory-review": [
      "Review recorded experience offline",
      "step",
      "Reflect on transcripts and notes after the original sessions."
    ],
    "offline-memory-promote": [
      "Repair and promote memory",
      "step",
      "Update faulty memories, fill gaps or promote shared knowledge into later context."
    ],
    "incorrect-durable-memory": [
      "Incorrect durable memory",
      "problem",
      "A persistent memory record encodes a false claim that misdirects later work."
    ],
    "agent-memory-clb": [
      "Continual learning benchmark memory comparison",
      "experiment",
      "Test versions of Claude on 40 sequential database questions with optional notes."
    ],
    "pokemon-memory-experiment": [
      "Pokémon memory comparison",
      "experiment",
      "Qualitative game comparison of notes and consolidation behavior."
    ],
    "agent-built-wiki": [
      "Agent-built wiki",
      "artifact",
      "Structured knowledge pages generated from prior records or source material."
    ],
    "semantic-search": [
      "Semantic search",
      "technology",
      "Retrieval using meaning-based representations of documents and queries."
    ],
    "stainless-wiki-eval": [
      "Stainless company wiki evaluation",
      "experiment",
      "Question answering from anonymized company records, comparing raw search with a generated wiki."
    ],
    "wiki-placeholder-gap": [
      "Wiki placeholder gap",
      "problem",
      "A generated knowledge page is referenced but its substance remains incomplete."
    ]
  },
  "claims": [
    [
      "lance-martin",
      "performs",
      "multi-agent-orchestration",
      "reported",
      [
        "r02",
        "r03",
        "r18",
        "s01"
      ]
    ],
    [
      "fermat-formalization",
      "uses",
      "lean",
      "reported",
      [
        "r03",
        "r04",
        "s01"
      ]
    ],
    [
      "earlier-fermat-run",
      "addresses",
      "fermat-formalization",
      "reported",
      [
        "r04",
        "r09"
      ],
      {
        "agents": "Approximately twelve",
        "human_support": "Significant researcher support"
      }
    ],
    [
      "earlier-fermat-run",
      "uses",
      "prove-it-to-me",
      "reported",
      [
        "r04"
      ],
      {
        "capability": "Queryable proof state."
      }
    ],
    [
      "fable-fermat-run",
      "addresses",
      "fermat-formalization",
      "reported",
      [
        "r03",
        "r05",
        "s01"
      ]
    ],
    [
      "fable-fermat-run",
      "uses",
      "fable-5-2",
      "reported",
      [
        "r03",
        "r05"
      ]
    ],
    [
      "fable-fermat-run",
      "uses",
      "git",
      "reported",
      [
        "r03",
        "r05",
        "s01"
      ]
    ],
    [
      "fable-fermat-run",
      "uses",
      "sql-database",
      "reported",
      [
        "r03",
        "r05",
        "r06"
      ]
    ],
    [
      "fable-fermat-run",
      "runs_in",
      "sandbox",
      "reported",
      [
        "r05"
      ],
      {
        "controls": "One network-restricted sandbox per agent, live tool monitoring and offline checks every ten minutes."
      }
    ],
    [
      "fable-fermat-run",
      "uses",
      "prove-it-to-me",
      "reported",
      [
        "r05",
        "r09"
      ],
      {
        "polarity": "negative",
        "scope": "No specialized proof harness or human steering of the proof in this run."
      }
    ],
    [
      "fable-fermat-run",
      "uses",
      "fermat-coordination-loop",
      "reported",
      [
        "r07",
        "r08",
        "r09"
      ]
    ],
    [
      "fermat-coordination-loop",
      "uses",
      "fermat-announcement-table",
      "reported",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "fermat-coordination-loop",
      "uses",
      "fermat-assignment-table",
      "reported",
      [
        "r07",
        "r08"
      ],
      {
        "behavior": "Reassign workers when progress changes; agent teams form task trees."
      }
    ],
    [
      "fermat-coordination-loop",
      "uses",
      "fermat-progress-notes",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "fermat-coordination-loop",
      "uses",
      "fermat-landed-table",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "memory-consolidation",
      "addresses",
      "incorrect-durable-memory",
      "proposal",
      [
        "r10",
        "r13",
        "r14",
        "r18"
      ],
      {
        "motivation": "In-session writing is local and myopic; offline review can reconcile it."
      }
    ],
    [
      "memory-consolidation",
      "has_step",
      "in-session-note-step",
      "description",
      [
        "r10",
        "r13"
      ]
    ],
    [
      "memory-consolidation",
      "has_step",
      "offline-memory-review",
      "description",
      [
        "r13"
      ]
    ],
    [
      "memory-consolidation",
      "has_step",
      "offline-memory-promote",
      "description",
      [
        "r13",
        "r14",
        "r16"
      ]
    ],
    [
      "in-session-note-step",
      "produces",
      "agent-memory-note",
      "description",
      [
        "r10",
        "r13"
      ]
    ],
    [
      "in-session-note-step",
      "precedes",
      "offline-memory-review",
      "description",
      [
        "r13"
      ],
      {
        "workflow": "memory-consolidation"
      }
    ],
    [
      "offline-memory-review",
      "consumes",
      "agent-session-transcript",
      "description",
      [
        "r13"
      ]
    ],
    [
      "offline-memory-review",
      "consumes",
      "agent-memory-note",
      "description",
      [
        "r13"
      ]
    ],
    [
      "offline-memory-review",
      "precedes",
      "offline-memory-promote",
      "description",
      [
        "r13"
      ],
      {
        "workflow": "memory-consolidation"
      }
    ],
    [
      "offline-memory-promote",
      "modifies",
      "agent-memory-note",
      "description",
      [
        "r13",
        "r14"
      ],
      {
        "scope": "Repair errors or promote salient knowledge into future session context."
      }
    ],
    [
      "offline-memory-promote",
      "produces",
      "agent-built-wiki",
      "illustration",
      [
        "r13",
        "r15"
      ]
    ],
    [
      "agent-memory-clb",
      "evaluates",
      "agent-memory-note",
      "reported",
      [
        "r11"
      ],
      {
        "workload": "40 database questions, each in a fresh session; optional notes directory.",
        "comparison": "Low uplift for Sonnet 4.6; newer models gained more on the same basic setup."
      }
    ],
    [
      "pokemon-memory-experiment",
      "evaluates",
      "agent-memory-note",
      "reported",
      [
        "r12"
      ],
      {
        "comparison": "Fable 5 left shorter strategic notes and got further than Sonnet 3.7, which accumulated irrelevant notes.",
        "interpretation": "Correlation in the demonstration."
      }
    ],
    [
      "pokemon-memory-experiment",
      "uses",
      "memory-consolidation",
      "reported",
      [
        "r14"
      ],
      {
        "outcome": "Corrected a false location note and allowed progress past repeated failure."
      }
    ],
    [
      "stainless-wiki-eval",
      "uses",
      "agent-built-wiki",
      "reported",
      [
        "r15"
      ],
      {
        "sample_size": 25,
        "source": "Anonymized documents and Slack.",
        "outcome": "Combined wiki and search outperformed either alone in this evaluation."
      }
    ],
    [
      "stainless-wiki-eval",
      "uses",
      "semantic-search",
      "reported",
      [
        "r15"
      ],
      {
        "baseline_accuracy_percent": 53,
        "approximate": true
      }
    ],
    [
      "offline-memory-promote",
      "mitigates",
      "wiki-placeholder-gap",
      "illustration",
      [
        "r16"
      ],
      {
        "example": "Filled missing pages and added an index on a separate benchmark."
      }
    ],
    [
      "fable-fermat-run",
      "has_value",
      {
        "value": 1000,
        "unit": "agents",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "r05",
        "r06",
        "r07",
        "s08"
      ],
      {
        "composition": "One lead and 999 helpers",
        "source_correction": "Raw r06 says 9,999 helpers; corrected structured note and other spans give 999."
      }
    ],
    [
      "fable-fermat-run",
      "has_value",
      {
        "value": 30,
        "unit": "hours",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "r08",
        "s01"
      ],
      {
        "approximate": true
      }
    ],
    [
      "fermat-coordination-loop",
      "has_value",
      {
        "value": 5,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "measurement": "Approximate time until the lead created the coordination tables"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification and talk URL."
    ],
    "r17": [
      "metadata",
      "Classification and talk URL."
    ],
    "s02": [
      "navigation",
      "Section list and topic references."
    ],
    "s03": [
      "navigation",
      "Section list and topic references."
    ],
    "s04": [
      "navigation",
      "Section list and topic references."
    ],
    "s05": [
      "navigation",
      "Section list and topic references."
    ],
    "s06": [
      "navigation",
      "Section list and topic references."
    ],
    "s07": [
      "navigation",
      "Section list and topic references."
    ]
  },
  "raw_sha256": "83e7babdce119f07ea762ddb20265d114735d8edabcb8c03ca382a28dce821ae",
  "summary_sha256": "6d2006d3016274c6b4ded2269c3d5acf78084818bed28c012d2c3ca43f0d6887"
}
-->
