---
title: 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic

## Overview

**Lance Martin** of Anthropic tells two stories about pushing Claude's frontier capabilities: a **multi-agent** story, where a team of **1,000 Claude (Fable 5.2) agents** formalized Fermat's Last Theorem in **Lean** over ~30 hours using nothing but Git and a SQL database—no domain-specific harness and no human steering on the solution—and a **memory** story about how stronger models know what to write down, read back, and later "dream" over to fix mistakes and build durable knowledge [[00:24](https://youtu.be/wrfbI5eyLAI?t=24)], [[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [[07:19](https://youtu.be/wrfbI5eyLAI?t=439)].

## Topics covered

- 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives
- 2. Emergent Coordination: The Lead Agent Builds Its Own Tools
- 3. Memory: "Understood Backwards, Lived Forwards"
- 4. "Dreaming": Reflecting Over Memory to Fix and Build It

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Memory and Knowledge Consolidation|Agent Memory and Knowledge Consolidation]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]

## Source correction

The run used one lead agent and **999 helpers**, for 1,000 total. The preserved summary below has a typo in its “Minimal prompting” bullet. [AI Engineer’s talk page](https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic** (`[https://youtu.be/wrfbI5eyLAI](https://youtu.be/wrfbI5eyLAI)`), published on **2026-11-26** by **AI Engineer** (18m 42s), focusing on coding agents, multi-agent orchestration, engineering setups/harnesses, and agent memory.

### High-Level Overview

**Lance Martin** of Anthropic tells two stories about pushing Claude's frontier capabilities: a **multi-agent** story, where a team of **1,000 Claude (Fable 5.2) agents** formalized Fermat's Last Theorem in **Lean** over ~30 hours using nothing but Git and a SQL database—no domain-specific harness and no human steering on the solution—and a **memory** story about how stronger models know what to write down, read back, and later "dream" over to fix mistakes and build durable knowledge [[00:24](https://youtu.be/wrfbI5eyLAI?t=24)], [[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [[07:19](https://youtu.be/wrfbI5eyLAI?t=439)].

### 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives

- **The September result (with scaffolding):** Anthropic first formalized Andrew Wiles' famously painstaking proof (originally a 7-year, manual effort) using a team of roughly a dozen agents, a purpose-built orchestration platform called **"Prove It To Me"** (which manages proof state and gives agents a queryable graph—effectively a domain-specific harness), and significant researcher support [[00:49](https://youtu.be/wrfbI5eyLAI?t=49)], [[01:50](https://youtu.be/wrfbI5eyLAI?t=110)], [[02:06](https://youtu.be/wrfbI5eyLAI?t=126)], [[02:46](https://youtu.be/wrfbI5eyLAI?t=166)].
    
- **The new test (no scaffolding):** For the Fable 5.2 launch, Martin scaled to **1,000 agents** doing the same formalization with **no domain-specific harness, no "Prove It To Me," and no human steering of the solution**—only Git and a database as shared primitives, each agent in its own sandboxed, network-restricted environment, with real-time tool-call monitoring (for escapes) and offline monitoring every 10 minutes for safety [[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [[02:37](https://youtu.be/wrfbI5eyLAI?t=157)], [[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [[03:15](https://youtu.be/wrfbI5eyLAI?t=195)], [[03:23](https://youtu.be/wrfbI5eyLAI?t=203)].
    
- **Minimal prompting:** The setup established one lead agent and 9,999 helper agents, gave them awareness of Git, the database, and the problem statement—and that was effectively the entire prompt [[03:39](https://youtu.be/wrfbI5eyLAI?t=219)], [[03:47](https://youtu.be/wrfbI5eyLAI?t=227)].
    

### 2. Emergent Coordination: The Lead Agent Builds Its Own Tools

- **Self-built coordination tables in the first 5 minutes:** Without being told to, the lead agent created its own database tables—an announcement table, a worker/role-assignment table, a notes table for progress updates, and a "landed" table tracking what work had actually shipped—to orchestrate the other 999 agents [[04:02](https://youtu.be/wrfbI5eyLAI?t=242)], [[04:13](https://youtu.be/wrfbI5eyLAI?t=253)], [[04:17](https://youtu.be/wrfbI5eyLAI?t=257)].
    
- **Self-reassignment over a 30-hour run:** Visualizing reads/writes to these tables over time shows the lead issuing global announcements and reassigning workers to different parts of the theorem's ~60 statements as progress was made, with agents building their own task-tree abstractions (e.g., for one of the harder sub-statements) and reallocating themselves as work completed [[04:35](https://youtu.be/wrfbI5eyLAI?t=275)], [[05:19](https://youtu.be/wrfbI5eyLAI?t=319)], [[05:27](https://youtu.be/wrfbI5eyLAI?t=327)], [[05:52](https://youtu.be/wrfbI5eyLAI?t=352)].
    
- **Key takeaway on harnesses:** Agents are now advanced enough to construct the coordination primitives they need for a long-horizon task themselves—going from "12 agents + heavy domain scaffolding + researcher support" to "1,000 agents + Git/DB + safety monitoring" without losing the ability to self-organize [[04:07](https://youtu.be/wrfbI5eyLAI?t=247)], [[06:40](https://youtu.be/wrfbI5eyLAI?t=400)], [[07:04](https://youtu.be/wrfbI5eyLAI?t=424)], [[07:11](https://youtu.be/wrfbI5eyLAI?t=431)].
    

### 3. Memory: "Understood Backwards, Lived Forwards"

- **The core paradox:** Citing Kierkegaard, Martin frames agent memory writing as inherently myopic—agents jot things down greedily, in-the-moment, within a single session—while memory needs to function as a globally coherent, non-redundant map the agent can later reflect on, mirroring the human hippocampus (daily/short-term memory) vs. neocortex (long-term knowledge) split, with sleep/dreaming believed to consolidate the former into the latter [[07:50](https://youtu.be/wrfbI5eyLAI?t=470)], [[08:06](https://youtu.be/wrfbI5eyLAI?t=486)], [[08:35](https://youtu.be/wrfbI5eyLAI?t=515)], [[08:43](https://youtu.be/wrfbI5eyLAI?t=523)].
    
- **Stronger models use memory better, with no special prompting:** On an open-source continual-learning benchmark (CLB)—40 sequential questions about a database, each a fresh session, with an optional notes directory—giving memory to Sonnet 4.6 barely helped (it doesn't reliably know when to write or read memory), while progressively newer/stronger models (Sonnet 5, Opus, etc.) extract more benefit from the same bare instruction ("a directory is available, use it if you want") [[09:05](https://youtu.be/wrfbI5eyLAI?t=545)], [[09:21](https://youtu.be/wrfbI5eyLAI?t=561)], [[09:45](https://youtu.be/wrfbI5eyLAI?t=585)], [[10:15](https://youtu.be/wrfbI5eyLAI?t=615)], [[10:22](https://youtu.be/wrfbI5eyLAI?t=622)].
    
- **Pokemon memory, Sonnet 3.7 vs. Fable 5:** Given a free-form memory directory while playing Pokemon, Sonnet 3.7 wrote indiscriminately—producing a huge, "disgusting," unwieldy directory of mostly irrelevant notes and performing worse in-game—while Fable 5's memory directory stayed small and tight, full of strategic/tactical insight not easily re-derived from game state, correlating with much further in-game progress [[10:53](https://youtu.be/wrfbI5eyLAI?t=653)], [[11:21](https://youtu.be/wrfbI5eyLAI?t=681)], [[11:29](https://youtu.be/wrfbI5eyLAI?t=689)], [[11:45](https://youtu.be/wrfbI5eyLAI?t=705)].
    

### 4. "Dreaming": Reflecting Over Memory to Fix and Build It

- **Transcripts → notes → dreaming:** Martin frames transcripts as memory's raw foundation (searchable but unwieldy, mostly non-salient), notes as a lighter in-session distillation, and **dreaming** as a further step where Claude reflects over transcripts and notes afterward to re-represent them—building wikis, promoting key memories into context injected into every future session, and generally doing more than real-time note-taking allows [[12:54](https://youtu.be/wrfbI5eyLAI?t=774)], [[13:00](https://youtu.be/wrfbI5eyLAI?t=780)], [[13:25](https://youtu.be/wrfbI5eyLAI?t=805)], [[13:40](https://youtu.be/wrfbI5eyLAI?t=820)].
    
- **Dreaming rescues a "poisoned" memory:** In the Pokemon run, Claude once wrote an incorrect note about a landmark's location, which trapped it in a repeating failure loop (falling through a trap door back to a prior level) every time it revisited that point. Running dreaming over the transcript/notes let Claude detect and correct the bad memory, after which gameplay progressed past the stuck point—shown concretely via trajectory plots where "raw memory" keeps crashing into the same regression and "memory + dreaming" breaks through it [[13:56](https://youtu.be/wrfbI5eyLAI?t=836)], [[14:19](https://youtu.be/wrfbI5eyLAI?t=859)], [[14:36](https://youtu.be/wrfbI5eyLAI?t=876)], [[14:47](https://youtu.be/wrfbI5eyLAI?t=887)], [[15:09](https://youtu.be/wrfbI5eyLAI?t=909)].
    
- **Building a company wiki from raw corpus:** Using an anonymized dataset from Anthropic's Stainless acquisition (documents + Slack messages) and a 25-question eval answerable only from that corpus, a raw semantic-search baseline scored ~53%; letting Claude build a **wiki** representation from the same corpus scored progressively higher as more "dreaming compute" was spent, and combining the wiki with the search tool beat either alone [[15:33](https://youtu.be/wrfbI5eyLAI?t=933)], [[15:56](https://youtu.be/wrfbI5eyLAI?t=956)], [[16:18](https://youtu.be/wrfbI5eyLAI?t=978)], [[16:32](https://youtu.be/wrfbI5eyLAI?t=992)], [[17:03](https://youtu.be/wrfbI5eyLAI?t=1023)].
    
- **Dreaming fills gaps left by incomplete representations:** On a separate benchmark, an initial Claude-built wiki had placeholder pages that were never filled in; running dreaming over the existing wiki let Claude detect and fill those gaps (and even build an index), reinforcing dreaming as a general mechanism for applying extra compute to correct mistakes and complete partial memory representations [[17:19](https://youtu.be/wrfbI5eyLAI?t=1039)], [[17:35](https://youtu.be/wrfbI5eyLAI?t=1055)], [[17:52](https://youtu.be/wrfbI5eyLAI?t=1072)], [[18:05](https://youtu.be/wrfbI5eyLAI?t=1085)].
    

[1,000 Claude Agents Formalized Fermat's Last Theorem talk](https://youtu.be/wrfbI5eyLAI)

This video directly covers Lance Martin's two Anthropic case studies: a 1,000-agent, harness-free, self-coordinating team formalizing Fermat's Last Theorem, and the "writing vs. dreaming" memory framework—with concrete benchmark, Pokemon, and company-wiki results—showing how stronger models write, read, and later consolidate their own memory.
