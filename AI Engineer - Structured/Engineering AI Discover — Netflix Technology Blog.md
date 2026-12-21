---
title: Engineering AI Discover — Netflix Technology Blog
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Engineering AI Discover — Netflix Technology Blog

## Overview

Netflix built **AI Discover**, a new TV-app tab where members pick a conversational theme (e.g., "Quick Watches") and get a steerable row of matching titles plus narrower sub-themes to explore. The engineering problem wasn't the UX—it was designing an **intelligence layer** (an "agent harness") that decides, per request, how to combine LLMs with Netflix's existing recommendation systems, without sacrificing the speed, reliability, and safety a TV-scale product requires. The post walks through seven design challenges and the architectural decisions made for each, centered on a **plan-and-execute agent** pattern rather than a free-running reasoning loop.

## Topics covered

- 1. Why an Intelligence Layer, Not a Bare LLM
- 2. System Architecture: Controller + Executor
- 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable
- 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic
- 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory
- 6. Scope Discipline and What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Engineering AI Discover** (`[https://netflixtechblog.com/engineering-ai-discover-e244944cdc38](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38)`), written by **Varun Khaitan, Peng Ren, Gary Tang, Itay Teller, Atif Faheem, Nipun Kumar, Donnie DeBoer, Eduardo Lundgren, Matteo Rinaldi, and Raghav Bakshi**, published on **2026-11-17** on the Netflix Technology Blog, focusing on harnesses/scaffolding, verification, and agentic architecture for a production LLM-driven TV recommendation experience.

### High-Level Overview

Netflix built **AI Discover**, a new TV-app tab where members pick a conversational theme (e.g., "Quick Watches") and get a steerable row of matching titles plus narrower sub-themes to explore. The engineering problem wasn't the UX—it was designing an **intelligence layer** (an "agent harness") that decides, per request, how to combine LLMs with Netflix's existing recommendation systems, without sacrificing the speed, reliability, and safety a TV-scale product requires. The post walks through seven design challenges and the architectural decisions made for each, centered on a **plan-and-execute agent** pattern rather than a free-running reasoning loop.

### 1. Why an Intelligence Layer, Not a Bare LLM

- **Governed results over probabilistic output:** Handing an entire request to an LLM to pick titles, write labels, and decide what happens next would leave Netflix relying on probabilistic output where governed results are required—every AI Discover turn ends on a screen in someone's living room, and at Netflix's scale even rare failures happen many times a day (*"Why an intelligence layer?"*).
    
- **Seven challenges that shaped the design:** fitting LLMs into a product/architecture built without them; keeping recommendations grounded in a real, changing catalog; working with slow/unpredictable LLM calls as untrusted input; adapting to fast-changing models/tools/prompts; building for TV's remote-only, no-release-cycle constraints; holding a safety/reliability bar at scale with structured failure records; and learning from explicit member feedback alongside implicit viewing behavior (*"Why an intelligence layer?"*).
    

### 2. System Architecture: Controller + Executor

- **Controller decides what to run:** It gathers request context (including real-time signals like time of day), settles on a **plan**—either an established, pre-tested plan or one drafted live by its planner—validates it, and retrieves only the member details that plan actually requires from **Memory Hub** (Netflix's per-member memory store), including taste summaries from **MemberLLM** (*"System Architecture"*).
    
- **A plan is a verifiable graph of capabilities:** A capability is a named, versioned unit of work (retrieval, ranking, generation, packaging) that declares its inputs, outputs, visible context, and failure behavior. Before execution, the controller checks that every step is approved, every input has a producer, nothing loops, and the plan ends in exactly one page (*"System Architecture"*).
    
- **Executor runs the validated plan:** Steps pass typed outputs through declared contracts; independent steps run in parallel with their own deadlines and fallbacks; some steps are narrow, single-task LLM calls (writing row titles, suggesting next themes) that act only within the validated plan. Both controller and executor write to request records used for offline evaluation (*"System Architecture"*).
    

### 3. Key Decision 1 & 2: Redesign Around LLMs, Make Existing Systems Composable

- **Design the product around LLMs, not bolt them onto the old stack:** Rather than dropping LLMs in as rankers under today's latency budgets, AI Discover is built around a steerable, theme-based back-and-forth specifically because that gives LLMs work only they can do (generating themes, explaining rows, summarizing taste), while members still interact purely via remote, never typing (*"1. Design the product and architecture around LLMs"*).
    
- **Wrap proven systems as composable capabilities:** Keeping recommendations grounded meant building most capabilities as wrappers around existing, proven Netflix systems (search, large-scale ranking, catalog metadata)—a careful balance, since capabilities too fine-grained give the planner more ways to go wrong, while capabilities too coarse lose compositional richness (*"2. Make existing systems composable"*).
    

### 4. Key Decision 3 & 4: Plan-and-Execute, Stay Model-Agnostic

- **Plan-and-execute instead of reason-act-reason loops:** Rather than the familiar flexible-but-unbounded tool-use loop (reason, call a tool, read result, reason again), Netflix plans every request up front: an LLM can propose the path, but code decides whether it runs. Plans come from either tested, established sources or a live planner draft, routed by code the team controls, with the same validation checks either way—falling back to a tested plan if the live planner is slow or fails validation (*"3. Plan first, then execute"*).
    
- **Model- and capability-agnostic by design:** Because the best model for a task today may not be the best in a few months, every LLM sits behind one common interface, and each task is assigned to whichever model/capability version fits it—switchable live, scored beforehand by automated checks and LLM judges. Much of the system's behavior lives in server-side prompts/config, so models, tools, and capabilities can be swapped without new code or a TV app release (*"4. Stay model and capability agnostic"*).
    

### 5. Key Decision 5, 6 & 7: Async Generation, Code-Enforced Safety, Agent Memory

- **Asynchronous page generation as a first-class serving path:** Since holding a request open for many seconds across services would tie up too many threads, any request involving generation returns an immediate acknowledgement (the TV shows a "thinking" state) while the executor runs the plan in the background and notifies the TV when ready—so slow generation never slows anything else (*"5. Make page generation asynchronous"*).
    
- **Safety enforced in code, not in prompts:** Content/maturity standards, per-step data access, and member opt-outs are enforced in code rather than left as prompt instructions, because prompt-based rules are probabilistic. The planner only sees a stripped-down request and uses placeholders for sensitive parameters (e.g., maturity rating), which the controller fills in after validation by declared type—doubling as prompt-injection protection. Every request leaves a structured record (plan, each step's outcome, which rules applied) enabling root-cause analysis and offline replay (*"6. Enforce safety in code"*).
    
- **Agent memory via taste summaries and direct member feedback:** **MemberLLM** generates short taste-profile summaries ahead of time (off the request path) from viewing history, which theme/explanation-writing steps receive as context. Members can also directly tune recommendations (e.g., "don't recommend"), with those preferences applied immediately and persisted in **Memory Hub** alongside taste summaries, as a new signal layered on top of existing implicit personalization (*"7. Remember what members tell us"*).
    

### 6. Scope Discipline and What's Next

- **Deliberately narrow interaction surface:** Members interact only by selecting themes and tuning options (e.g., "don't recommend")—no free-text input or open-ended chat—keeping the LLM's job narrow by design, with generated text (theme labels, row titles, explanations) safety-evaluated before launch (*"The member holds the remote"*).
    
- **Two open questions guiding future work:** how much members actually want to steer (vs. lean back) and which theme types help; and the cost/latency/error tradeoffs as traffic ramps, including how to evaluate multi-turn sessions differently from single requests (*"What's next"*).
    
- **The long-term goal is a self-improving system:** Today, Netflix replays past requests against a new prompt/model/rule and judges changes via automated checks, LLM judges, and human evaluation. The eventual goal is a system that proposes its own improvements, tests them safely, and keeps only what proves better—with the intelligence layer letting the team deliberately move the line between code-enforced and model-driven behavior as LLMs improve (*"What's next"*).
    

[Engineering AI Discover](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38)

This article directly covers Netflix's agent-harness architecture behind AI Discover: a controller/executor split built on verifiable, capability-based plans, a plan-and-execute pattern chosen over open-ended agent loops, model-agnostic routing, asynchronous generation for TV, code-enforced (not prompt-enforced) safety, and a per-member memory store combining taste summaries with explicit feedback.
