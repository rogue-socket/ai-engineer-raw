---
title: The New Software Lifecycle — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# The New Software Lifecycle — Addy Osmani

## Overview

This is Osmani's own curated pull-out of the ideas he considers most load-bearing from a Google whitepaper he co-wrote, skipping the "Day 1" basics (what an agent is, what vibe coding means) in favor of six specific ideas plus reusable figures: agents are mostly harness, not model; context engineering is the financial lever that decides your bill; verification is what separates vibe coding from engineering; each SDLC phase compresses unevenly; total cost of ownership (not velocity) is the real economic metric; and the same terminal workflow that produces a throwaway script can now produce a production agent.

## Topics covered

- 1. An Agent Is a Model Plus a Harness (Mostly Harness)
- 2. Context Engineering Is the Line Item That Decides Your Bill
- 3. Verification Is the Line Between Vibe Coding and Engineering
- 4. How Each SDLC Phase Actually Changes (Unevenly)
- 5. The Economics: Context and Routing Are Financial Levers
- 6. The Prototype Is Becoming the Production Agent
- 7. Adoption Numbers for Skeptics
- 8. Where to Start

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **The New Software Lifecycle** (`[https://addyosmani.com/blog/new-sdlc-vibe-coding/](https://addyosmani.com/blog/new-sdlc-vibe-coding/)`), written by **Addy Osmani** (co-authored with **Shubham Saboo** and **Sokratis Kartakis** as a Google whitepaper, *"The New SDLC With Vibe Coding"*), published on **2026-06-16** on addyosmani.com, focusing on harnesses/scaffolding, context engineering, verification, and economics across the AI-era software development lifecycle.

### High-Level Overview

This is Osmani's own curated pull-out of the ideas he considers most load-bearing from a Google whitepaper he co-wrote, skipping the "Day 1" basics (what an agent is, what vibe coding means) in favor of six specific ideas plus reusable figures: agents are mostly harness, not model; context engineering is the financial lever that decides your bill; verification is what separates vibe coding from engineering; each SDLC phase compresses unevenly; total cost of ownership (not velocity) is the real economic metric; and the same terminal workflow that produces a throwaway script can now produce a production agent.

### 1. An Agent Is a Model Plus a Harness (Mostly Harness)

- **The paper's rough split: 10% model, 90% harness.** The harness includes instructions/rule files, tools and MCP servers, sandboxes, orchestration logic (spawning sub-agents, routing between models), hooks that run deterministic code at set points, and observability that detects drift. "The model is the engine. The harness is the car, the road, and the traffic laws." (*"An agent is a model plus a harness"*).
    
- **Two public results that isolate the harness's effect:** On Terminal Bench 2.0, one team moved a coding agent from outside the top 30 into the top 5 by changing *only the harness*, same model underneath. A separate LangChain experiment added 13.7 points on the same benchmark by changing just the system prompt, tools, and middleware—again with a fixed model (*"An agent is a model plus a harness"*).
    
- **Practical implication: debug the harness first.** Most agent failures turn out to be configuration failures (a missing tool, a too-loose rule, a forgotten guardrail, a context window full of junk)—which Osmani finds encouraging, since configuration is fixable today without waiting on a better model (*"An agent is a model plus a harness"*).
    

### 2. Context Engineering Is the Line Item That Decides Your Bill

- **Six context types, split into static vs. dynamic:** The paper sorts agent context into instructions, knowledge, memory, examples, tools, and guardrails—but the decision that actually shows up on your bill is what's loaded **static** (every turn: system instructions, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`, global memory, core guardrails—reliable but expensive) versus **dynamic** (loaded on demand: skills that fire on task match, tool results, RAG-pulled documents—you only pay for what a task touches) (*"Context engineering is the part that decides your bill"*).
    
- **The static/dynamic boundary is a real architecture decision:** Get it wrong in one direction and you burn tokens while burying the signal; wrong in the other and the agent forgets the rules that keep it safe. The paper's recommendation (which Osmani endorses) is to treat this boundary as reviewed-in-PR, versioned-like-code infrastructure, not an afterthought (*"Context engineering is the part that decides your bill"*).
    
- **Agent Skills with progressive disclosure is what makes dynamic context scale:** The agent sees only metadata at startup, loads full instructions when a task matches, and pulls heavy reference material only when actually needed—letting one agent carry dozens of skills while paying only for the one in active use (*"Context engineering is the part that decides your bill"*).
    

### 3. Verification Is the Line Between Vibe Coding and Engineering

- **Where you sit on the vibe-coding-to-engineering spectrum is decided by verification, not by the agent or task type**—the same agent can produce either outcome depending on how rigorously its output is checked (*"Verification is the line between vibe coding and engineering"*).
    
- **Two complementary mechanisms:** Tests cover deterministic input/output pairs. Evals cover the non-deterministic parts, split into **output evaluation** (is the final result correct?) and **trajectory evaluation** (was the *path*—tool calls, reasoning—sound?). You want both, since an answer that looks right but skipped its checks is more dangerous than one that's obviously broken (*"Verification is the line between vibe coding and engineering"*).
    
- **The one-line takeaway for leaders:** "Set the bar at the eval, not the demo." A demo shows an agent can work once; a real eval suite with a rubric shows it works reliably (*"Verification is the line between vibe coding and engineering"*).
    

### 4. How Each SDLC Phase Actually Changes (Unevenly)

- **Implementation compresses from weeks to hours; judgment-heavy phases don't.** Requirements, architecture, and verification stay slow because they're judgment work—so specification quality becomes the real bottleneck, and verification shifts toward the middle of the lifecycle rather than the end (*"How each phase actually changes"*).
    
- **Requirements** become a live conversation producing a spec *and* a first working prototype simultaneously—an agent drafting user stories, surfacing edge cases, and turning a description into something runnable in minutes (*"How each phase actually changes"*).
    
- **Architecture remains the most stubbornly human phase:** Trade-offs like consistency vs. availability depend on business context a model can't fully see; the developer's job becomes making and documenting the structural calls an agent then implements (*"How each phase actually changes"*).
    
- **Implementation's real numbers, both true at once:** Surveys show a 25–39% productivity gain, while a METR study found experienced developers going **19% slower** on some tasks once review/fixing time is counted. The honest summary: AI turns implementation from writing into reviewing (*"How each phase actually changes"*).
    
- **Testing/QA flips into the definition mechanism:** Tests and evals become the primary way to tell the agent what "correct" means, wired into a loop—run against a benchmark, cluster failures, fix the prompt/tool that caused them, check against a regression suite, watch production for new ones (*"How each phase actually changes"*).
    
- **Maintenance is the most underrated beneficiary:** Code too risky to touch because only its original authors understood it can now be read, refactored, and modernized by an agent—unlocking migrations and deprecation cleanups that were previously too tedious/risky to attempt (*"How each phase actually changes"*).
    
- **The persistent ceiling: the 80% problem.** Agents get the first 80% of a feature fast; the remaining 20%—edge cases and the seams between systems—still needs context models usually lack (*"How each phase actually changes"*).
    

### 5. The Economics: Context and Routing Are Financial Levers

- **Total cost of ownership, not velocity, is the metric that matters to a leader.** Vibe coding is cheap up front (a subscription and some prompts) but expensive to run: token burn from throwing unstructured files at the model, a maintenance tax when someone reverse-engineers ad-hoc code months later, and security cleanup because fast generation produces vulnerabilities about as fast as features. Agentic engineering flips this—more upfront investment (schemas, tests, structured context), less cost per feature after (*"The economics: context and routing are financial levers"*).
    
- **The "3–10x more per feature" crossover is illustrative, not a measured constant**—but the underlying point stands: context engineering and model routing are financial levers, not just technical ones. You can't pass a 100,000-token repo into every prompt and expect it to scale; route hard reasoning to a big model and routine work (test generation, code review, CI checks) to a small, cheap one to hold quality while cutting cost—what Osmani elsewhere calls the **orchestration tax** (*"The economics: context and routing are financial levers"*).
    

### 6. The Prototype Is Becoming the Production Agent

- **Building, evaluating, and deploying a real agent used to be a separate stack and job; now it folds into the same loop.** Google's **Agents CLI** is built around exactly this: after a one-time setup (`uvx google-agents-cli setup`), you drive the full lifecycle in plain language from inside your existing coding agent—e.g., "Build a support agent that answers questions from our docs. Evaluate it on the FAQ dataset. Deploy it to Agent Engine."—which scaffolds the project, writes the code, generates and runs an eval set, deploys to a managed runtime, and reports back, with no rewrite between prototype and production. Agent-to-agent coordination runs on open standards (MCP for tools, A2A for handoff) (*"The prototype is becoming the production agent"*).
    
- **A headline experiment:** An Anthropic team had a group of agents build a working C compiler in Rust over two weeks, with humans setting direction and reviewing rather than writing the code—roughly the shape of where this is heading (*"The prototype is becoming the production agent"*).
    
- **Conductor vs. orchestrator as day-to-day modes:** The **conductor** mode is real-time, keystroke-by-keystroke in the IDE—good for exploring unfamiliar code. The **orchestrator** mode is async—hand a goal to one or more agents, review what comes back—good for well-specified work like migrations or test generation. Osmani frames the shift from conductor to orchestrator as a skills shift before it's a tooling shift (*"The prototype is becoming the production agent"*).
    

### 7. Adoption Numbers for Skeptics

- **As of early 2026:** 85% of professional developers use AI coding agents regularly, 51% use them daily, and roughly 41% of new code is AI-generated—offered as the figure meant to end the "is this real yet" argument for execs and colleagues who haven't made the jump yet (*"The figure for everyone else"*).
    

### 8. Where to Start

- **The closing thesis:** AI amplifies whatever engineering culture it lands in—the good parts and the bad parts both. Generation is mostly solved; what's left, and worth getting good at, is specification and verification, and the systems that hold them together (*"Where to start"*).
    

[The New Software Lifecycle](https://addyosmani.com/blog/new-sdlc-vibe-coding/)

This article directly covers Addy Osmani's distilled takeaways from Google's "The New SDLC With Vibe Coding" whitepaper: the 10%-model/90%-harness framing backed by benchmark evidence, static-vs-dynamic context engineering as a cost lever, verification (tests + output/trajectory evals) as what separates vibe coding from engineering, how each SDLC phase compresses unevenly, total-cost-of-ownership economics, and the collapse of the prototype-to-production-agent pipeline via Google's Agents CLI.
