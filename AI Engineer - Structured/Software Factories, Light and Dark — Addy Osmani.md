---
title: Software Factories, Light and Dark — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Software Factories, Light and Dark — Addy Osmani

## Overview

Osmani defines a **software factory** as "harnessing loops at scale," and frames the central choice as **light vs. dark**: run the loop with humans still reading and judging (light factory—trading speed for retained understanding) or let agents scope/build/ship code with nobody really reading it (dark factory). His core argument, building on Horthy's talk: generation, tests, and scanning are all near-zero-cost at scale, but **verification is the one box that stubbornly resists scaling**—so the real engineering problem isn't producing more code, it's deciding which loops have earned full automation and which still need a human in the loop, and *where in the pipeline* that human judgment should sit.

## Topics covered

- 1. The Three-Layer Stack: Loop → Harness → Factory
- 2. What "Dark" Actually Means, and Why It's Tempting
- 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough
- 4. The Bottleneck Was Never Generation
- 5. Turning the Lights Back On
- 6. What Actually Earns a Loop "Dark" (Fully Automated) Status
- 7. Loops, Graphs, or State Machines?
- 8. Where the Human Actually Goes

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Software Factories, Light and Dark** (`[https://addyosmani.com/blog/software-factories/](https://addyosmani.com/blog/software-factories/)`), written by **Addy Osmani**, published on **2026-07-20** on addyosmani.com (originally on his Substack), building on **Dex Horthy's** (HumanLayer) AI Engineer World's Fair talk *"Harness Engineering is not Enough: Why Software Factories Fail,"* focusing on engineering setups, harnesses/scaffolding, verification, and where human judgment belongs as factories scale.

### High-Level Overview

Osmani defines a **software factory** as "harnessing loops at scale," and frames the central choice as **light vs. dark**: run the loop with humans still reading and judging (light factory—trading speed for retained understanding) or let agents scope/build/ship code with nobody really reading it (dark factory). His core argument, building on Horthy's talk: generation, tests, and scanning are all near-zero-cost at scale, but **verification is the one box that stubbornly resists scaling**—so the real engineering problem isn't producing more code, it's deciding which loops have earned full automation and which still need a human in the loop, and *where in the pipeline* that human judgment should sit.

### 1. The Three-Layer Stack: Loop → Harness → Factory

- **A loop is the atomic unit:** One agent doing a single job on repeat—gather context, take an action, check the result, go again until a condition is met. Loop engineering means designing the small system that prompts the agent, rather than prompting it turn by turn yourself (*"The loop is the atom."*).
    
- **A harness is the walls around the loop:** The sandbox it runs in, the tools it can reach, the memory that survives between runs, and the gates that define "done." A raw model with no harness will happily spin forever—the harness is what makes it safe and useful (*"The loop is the atom."*).
    
- **A factory is many harnessed loops at once:** Fed by a work queue and drained through a review gate into production, with humans owning the whole system from above—"not a bigger agent; it is an org chart made of loops." The real paradigm shift is moving from writing code to building and running the factory that writes it (*"The loop is the atom."*).
    
- **The closed-loop diagram:** Intent (from engineering leadership and engineers) and production signals (incidents, user requests) feed a work queue → the harness builds a change → automated checks (CI, tests, static analysis, scanning) run at near-zero cost → a **review gate** is the one expensive, non-scaling step → deploy ships it → monitoring feeds signals back into the queue. Every box is cheap except the amber "judgment" box (*"The factory, drawn"*).
    

### 2. What "Dark" Actually Means, and Why It's Tempting

- **Borrowed from manufacturing, literally:** The term comes from physical lights-out factories (FANUC since 2001, Xiaomi's 2024 facility) where robots don't need light and no human reads what's assembled. In software, "dark" means the diff ships verified only by machines, with nobody—author, reviewer, or shipper—having actually read it (*"Why we call it 'dark'"*).
    
- **Why it's seductive at first:** Removing the review step makes perceived vertical throughput jump dramatically ("like you've broken the sound barrier")—but surviving dark workflows long-term is harder than it looks, because the costs are buried, not absent (*"Why we call it 'dark'"*).
    

### 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough

- **The core failure mode:** Models are good at bounded tasks but face comprehension debt in anything beyond an immediate, small-scope change—especially in complex brownfield systems. **Comprehension debt** is the widening gap between how much code exists and how much any human still understands; a dark factory doesn't pay this down, it takes it on as fast as possible, with tests staying green the entire time (*"Harness engineering is not enough"*).
    
- **Dex Horthy's concrete failure:** Running a fully automated code factory for ~4 months with no human reading the code required painstaking manual debugging to pinpoint what had gone wrong—the underlying tension is between maximizing token utilization (the metric treated as progress) and preserving how much of the system any human still understands at a given moment (*"Harness engineering is not enough"*).
    
- **The reckoning is quiet, not dramatic:** Where a dark factory shines is burning through pristine-looking code while tests stay green—the eventual failure isn't a dramatic collapse, it's "quiet and late" (*"Harness engineering is not enough"*).
    

### 4. The Bottleneck Was Never Generation

- **Back-pressure as the governing rule:** You can only hand a loop as much autonomy as you can cheaply and reliably verify—not one inch more. Verification, not generation, is the actual constraint on a factory (*"The bottleneck was never generation"*).
    
- **Volume isn't the real problem—unverifiable volume is:** High volume without trustworthy gates produces manufactured defects almost by definition; that's just back-pressure asserting itself again (*"The bottleneck was never generation"*).
    
- **Why better models don't automatically close the gap:** Training a model against architectural excellence is far harder than training it to pass simple tests—cost functions for good architecture aren't measured in seconds but in months/years, so "tidy gradients" for that kind of judgment are effectively impossible to compute. Generation is a wide mouth; verification is the narrow neck; speeding up the mouth just deepens the pile at the neck (*"The bottleneck was never generation"*).
    

### 5. Turning the Lights Back On

- **Lit factories move judgment upstream, not just back to the end:** Rather than tacking review onto the end of the pipeline, a lit factory puts human judgment at the *start*—on product, design, and architecture decisions, before an agent's loop even begins. An upfront hour of decision review turns what would be a frustrating 2,000-line code review into a quick read of a 200-line plan (*"Turning the lights back on"*).
    
- **The safety net is just good architecture, finally paying a second dividend:** Good types/method signatures (catching mistakes at compile time), test seams that pin behavior and make change observable, legible code layout, short call stacks, well-defined component boundaries limiting blast radius, and dependency injection—none of this is new, but it now also functions as a cheap, hard-to-fake safety net against agent mistakes, because coding agents are reinforcement-trained to be fluent with tools, not to preserve long-term maintainability (*"Turning the lights back on"*).
    
- **A concrete safe, unattended loop:** Horthy describes a nightly GitHub Actions cron that fixes exactly one anti-pattern (a lint violation, a needlessly optional prop), commits, and opens one small PR—fully automatable because the scope is tiny and the check is cheap. Loops touching auth, billing, or a public API contract stay lit—you don't want to wake up to a broken one of those (*"Turning the lights back on"*).
    

### 6. What Actually Earns a Loop "Dark" (Fully Automated) Status

- **The test for full automation:** The check must be cheap, run at high frequency, and rely on an oracle that can't be easily faked out (green/red checks, type gates, property tests, a review agent with a real rubric)—and that oracle must answer immediately without drifting over time (*"What earns a loop the dark"*).
    
- **Short loops verify more cheaply than long ones:** Dex's rule of thumb—an agent holds up for roughly 3–10 steps, starts losing the thread past 20—because context accumulation makes longer loops more likely to wander and hide mistakes in the corners. Sprawling loops never earn lights-out status for exactly this reason (*"What earns a loop the dark"*).
    
- **What keeps a loop lit:** If a wrong answer is expensive and only a human can catch it—subtle production bugs tests can't catch, large blast radius, decisions shaping a year or more of future work—keep it lit. The danger is setting every switch the same way: all-dark risks a comprehension-debt collapse months later; all-lit creates a review bottleneck nobody can clear in time. The skilled job is deciding, loop by loop, where each switch goes (*"What earns a loop the dark"*).
    

### 7. Loops, Graphs, or State Machines?

- **Autonomy was always walking a graph:** Any task handed to an agent implicitly becomes a graph/finite-state-machine/control-flow structure—every node an explicit step, every edge an explicit condition. The "new" move of letting a model freely pick its own path tool-call by tool-call felt like liberation until it met a 10-year-old codebase; owning your control flow (i.e., drawing the graph back in) is the discipline people are now rediscovering (*"Loops, graphs or state machines?"*).
    
- **Loop vs. graph in practice (a bug fix):** As a pure loop, the agent decides everything as it goes—what to chase, what to change, which tests to run, whether to retry or declare victory. As a graph, the path is pre-mapped: reproduce the bug (or request more info) → find cause → try a fix → run tests → failing routes back to the fix, passing routes to review → only approval reaches "done." The agent is still clever *inside* each node; it just can't wander off the sanctioned paths (*"Loops, graphs or state machines?"*).
    
- **The graph is back-pressure drawn as a diagram:** You trade some agent freedom for mandatory checks and legible failure points—when a run dies, you can point at the exact node that killed it. Osmani connects this to Horthy's observation that most "agents" are really "mostly deterministic code, with LLM steps sprinkled in at just the right points," and to the broader convergence visible in LangGraph, LlamaIndex Workflows, and David Khourshid's framing of this as state machines and the actor model resurfacing in new clothes. (Clarification: "graph" here means a predefined directed workflow graph, not a knowledge graph.) (*"Loops, graphs or state machines?"*).
    

### 8. Where the Human Actually Goes

- **The human didn't leave—they moved to the outer loop:** Agents can investigate a bug, diagnose it, implement a fix, run tests, and write a report—that's the inner loop, and they can do it efficiently. The job that was never automated is the **outer loop**: deciding whether the approach is even right, verifying the diagnosis and implementation are sound, approving the change, and carrying the consequences of being wrong (*"Where the human actually goes"*).
    
- **Evidence is the boundary between the two loops:** Diffs, tests, logs, and a brief explanation connecting them are what let a human oversee the outer loop without redoing the inner loop's work for every single change—types, test seams, and rubrics make this oversight tractable at scale (*"Where the human actually goes"*).
    
- **The closing image:** "Robots are fine operating in the dark, but humans need to see what they're doing. If everything on the factory floor is dark, and you can't see anything, and you can't even find the light switch, that's where the danger is." (*"Where the human actually goes"*).
    

[Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/)

This article directly covers Addy Osmani's "light vs. dark" framework for software factories—building on Dex Horthy's talk—explaining why generation and testing scale to near-zero cost while verification remains the bottleneck, how comprehension debt accumulates invisibly in fully dark factories, which loops can safely earn full automation, and why engineers' real job relocates to owning the outer loop (deciding, verifying, approving, and carrying consequences) rather than writing every diff themselves.
