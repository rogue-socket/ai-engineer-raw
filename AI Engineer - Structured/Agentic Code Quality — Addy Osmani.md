---
title: Agentic Code Quality — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Agentic Code Quality — Addy Osmani

## Overview

Osmani's central claim: traditional code review (a human reading every line) doesn't scale once agents generate hundreds of thousands or millions of changes a day—so **software quality now depends on the constraints you set around your agents**, not on reading their output. He frames quality as a system of **quality gates** (tests, mutation testing, complexity metrics, linting/architecture rules, security scans) that act as **back-pressure** throughout the pipeline, not just a single review gate at the end, and works through the trade-offs involved in scaling that verification as agent throughput grows.

## Topics covered

- 1. Why Constraints Replace Line-by-Line Review
- 2. What the Constraint Model Leaves Out: Autonomy and Trust
- 3. Where Human Attention Should Actually Go
- 4. Back-Pressure Throughout the Loop, Not Just at the End
- 5. Deliberately Choosing Where to Apply Pressure

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Agentic Code Quality** (`[https://addyosmani.com/blog/agentic-code-quality/](https://addyosmani.com/blog/agentic-code-quality/)`), written by **Addy Osmani**, published on **2026-08-08** on addyosmani.com (originally on his Substack), focusing on harnesses/scaffolding, verification/quality gates, and engineering setups for keeping agent-generated code production-ready at volume.

### High-Level Overview

Osmani's central claim: traditional code review (a human reading every line) doesn't scale once agents generate hundreds of thousands or millions of changes a day—so **software quality now depends on the constraints you set around your agents**, not on reading their output. He frames quality as a system of **quality gates** (tests, mutation testing, complexity metrics, linting/architecture rules, security scans) that act as **back-pressure** throughout the pipeline, not just a single review gate at the end, and works through the trade-offs involved in scaling that verification as agent throughput grows.

### 1. Why Constraints Replace Line-by-Line Review

- **Review doesn't scale; constraints do:** With too much agent-generated code for anyone to read, quality checks increasingly have to live in the harness, environment, and operating system around the agent rather than in a human reviewer's eyes (*opening*).
    
- **Guillermo's test for whether you can skip reading:** Osmani references a checklist (attributed to "Guillermo") for when skipping code review is defensible—and notes every "yes" on that list is really a statement about how low the stakes are (no users, throwaway code, a prototype). Once stakes rise, *something* has to read the code: either a human on every diff, or the constraints (*"Guillermo's list"*).
    
- **What a quality gate actually is:** Conventional unit/property/acceptance tests; **mutation testing** (generating code variations and running them against the same tests to catch bugs the suite is missing); code-quality metrics like cyclomatic complexity and line length; and architecture rules enforceable via tools like ESLint, often wired to hooks that pull in agents or humans when something breaks (*"Constraints define what the system is allowed to do"*).
    

### 2. What the Constraint Model Leaves Out: Autonomy and Trust

- **Autonomy failures aren't unique to agents:** Agents can apply their intentions well and still fail when information is missing or a task/its parameterization is ambiguous—often for the same underlying reasons humans fail to ship good code: brittle environments, nondeterministic builds, missing permissions, weak tests. The fix is the same for both: an environment that gives trustworthy feedback, allows low-damage failure, and supports progressively building up success (*"This model offers a lot, but also leaves out many pieces"*).
    
- **Trust has to be earned, not assumed:** You can't credulously hand off intent to even a very capable agent without checking correctness—trust starts at a baseline and is earned through demonstrated verification, not granted upfront (*"The other important issue is trust"*).
    
- **Constraints act at different pipeline stages:** Some shape work before it starts, some give live feedback mid-task, and some gate whether output can cross the production boundary at all (*"The other important issue is trust"*).
    

### 3. Where Human Attention Should Actually Go

- **Direct scarce human attention deliberately:** As volume rises, it gets harder for humans to review every change, so attention should go to the most nuanced problems requiring judgment—downstream humans should be pulled in only when automated guardrails break, not as a default step (*"AI gives us high volume code generation"*).
    
- **A human check inside a machine-speed system has a cost:** If you insert a manual review step into an otherwise automated loop, expect it to visibly slow throughput—this is a deliberate trade-off to make consciously, not an accident to be surprised by (*"AI gives us high volume code generation"*).
    
- **Quality is multi-dimensional, not one metric:** Beyond correctness, quality includes maintainability, performance, security, efficiency, and comprehensibility—what matters isn't just how many constraints exist, but whether they're actually rigorous enough to meet your production-readiness bar (*"Human 'code review' in the future is going to look very different"*).
    

### 4. Back-Pressure Throughout the Loop, Not Just at the End

- **Back-pressure as the unifying mechanism:** Compilers rejecting invalid code, failing tests, security policies blocking bad practices, and CI declining to deploy are all forms of back-pressure—ideally distributed throughout the loop rather than concentrated in one review at the very end (*"Constraints and back-pressure let agents catch bad work before it's a problem"*).
    
- **What happens when verification volume exceeds capacity:** If change volume outpaces what your verification tooling can consume, you get a queue bottlenecked at human speed. The options, in order Osmani lays them out: (1) scale the verification system itself to create more checking capacity; (2) slow the rate of agent-generated changes so verification can catch up; (3) lower the quality bar so verification pushes back less. All three need to be available levers—alongside the option to deliberately *un-constrain* in some areas (e.g., using agent swarms/software factories to generate more changes without waiting for per-change review) while tightening constraints elsewhere, maximizing throughput without sacrificing quality where it matters most (*"What happens if we can't apply the constraint"*).
    
- **Explicit quality trade-offs are unavoidable:** There's a real spectrum from innovation-focused to quality-focused, and teams have to consciously choose where on that spectrum they sit for a given system or moment (e.g., security rigor vs. shipping on time) (*"What happens if we can't apply the constraint"*).
    

### 5. Deliberately Choosing Where to Apply Pressure

- **Apply strong constraints only where they earn their keep:** Strengthen or add constraints where they serve both correctness and the broader quality dimensions (maintainability, security, performance, etc.); relax or remove ones that aren't serving either purpose. Be ready to raise or lower the bar as circumstances change—constraints at different points in the system are what give quality enforceability "teeth" (*"We need to make deliberate decisions"*).
    
- **Push signals earlier, not later:** Don't wait until CI is the first thing to tell you a change can't deploy—push verification signals as early and as often into the pipeline as possible, through every available pathway (*"We need to make deliberate decisions"*).
    
- **The final, irreducible constraint is human judgment:** Even with constraints throughout the system, someone still has to stand behind the decisions to build and operate it—and has to make a thoughtful trade-off about how much that final judgment itself acts as a back-pressure check (*"We need to make deliberate decisions"*).
    

[Agentic Code Quality](https://addyosmani.com/blog/agentic-code-quality/)

This article directly covers Addy Osmani's case for treating software quality as a property of the constraints and back-pressure built into an agentic pipeline—quality gates (tests, mutation testing, complexity metrics, architecture lint rules), where to apply or relax them as throughput scales, and why scarce human attention should concentrate only where automated guardrails break down.
