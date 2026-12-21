---
title: How to Build a Software Factory That Improves Itself
category: AI Engineering
speaker: Zach Lloyd
organization: Warp
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-09
duration: 22m 01s
tags:
  - ai-engineering
  - software-factory
  - verification
---
# How to Build a Software Factory That Improves Itself

## Overview

Warp presents a cloud-based software factory as governed infrastructure, with version-controlled workflows, traces, evaluations, and feedback that improves the factory itself.

## Central claim

Treat the factory as code and measure it on real work so recurring failures can inform changes to agents, models, and workflows.

## Key concepts and mechanisms

- Define agents, orchestration, integrations, automations, and benchmarks in version-controlled code.
- Capture traces and score production runs; replay curated tasks to compare model cost and quality.
- Use sandboxed environments and centralized governance; preserve model and infrastructure optionality.
- Separate product engineering from factory engineering as scale warrants.

## Evidence and examples

- Agents can propose factory changes in PRs based on recurring failure patterns.
- Spec adherence and computer-use evidence help reviewers assess real behavior.
- Lloyd suggests substantial factory infrastructure becomes more useful at team scale, while often being excessive for a solo developer.

## Practical implications

Start with representative tasks, observable outcomes, and a reviewable improvement loop. Evaluate gains against operating cost and organizational complexity.

## Limitations and open questions

The source presents a vendor's architecture and an approximate team-size heuristic; outcomes and suitable infrastructure depend on the organization.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp** (`[http://www.youtube.com/watch?v=nKjPBAw_N_0](http://www.youtube.com/watch?v=nKjPBAw_N_0)`), published on **2026-11-09** by **AI Engineer** (22m 01s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

**Zach Lloyd** (founder and CEO of **Warp**, formerly principal engineer leading Google Docs engineering) explains how organizations move beyond ad-hoc, interactive laptop prompting toward **cloud-based, governed software factories** treated as **infrastructure** rather than just standalone tools or "AI teammates" [[00:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=28)], [[01:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=84)], [[02:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=178)], [[04:06](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=246)]. Using **Warp Factories** examples, he walks through defining workflows/agents in code, capturing traces and online evaluations ("scores"), running custom benchmarks on real tasks, and closing the loop so agents can propose improvements to the factory itself [[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [[06:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=387)], [[12:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=734)], [[13:23](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=803)].

  

### 1. Why Move From Local Prompting to Cloud Software Factories?

- **Limits of interactive local agents:** Many teams rely on engineers interactively prompting coding agents (such as Claude Code or Codex) on their laptops—which bottlenecks throughput on human-in-the-loop prompting, makes costs harder to control, and creates governance/audit gaps when everyone configures different MCPs, skills, and tools locally [[01:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=84)], [[02:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=128)], [[02:41](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=161)].
    
- **Security & sandboxing:** A compromised or misbehaving local agent can access everything under the signed-in user's local permissions; moving agents into **sandboxes in the cloud** improves security, auditability, and centralized control [[02:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=148)], [[02:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=178)].
    
- **AI sovereignty & optionality:** Enterprises increasingly care about owning input/output data, running on their own compute/inference infrastructure, and keeping workflows **open** to different models (open-weight or frontier) and harnesses as the landscape shifts [[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [[05:21](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=321)], [[05:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=348)].
    

### 2. Factory-as-Code, Entry Points & Verification

- **Defining the factory in version-controlled code:** Orchestrator logic, agent definitions (prompts, models, secrets, MCPs), skills, automations, webhooks, and benchmarks should live in a version-controlled repository so changes can be tested, audited, and even updated by agents via PRs [[04:25](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=265)], [[10:53](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=653)], [[11:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=664)], [[11:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=687)], [[14:09](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=849)].
    
- **Meeting engineers in existing tools:** Product engineers kick off work through familiar surfaces—such as **Slack**, task trackers (**Linear** or **Jira**), or **GitHub PR comments**—while all runs, artifacts, and traces flow into a centralized system [[09:49](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=589)], [[10:13](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=613)].
    
- **Spec adherence & computer-use verification:** To prevent PR piles from overwhelming reviewers, Lloyd recommends **spec-driven development** (verifying adherence to a spec) and **computer-use verification** where agents generate concrete evidence that a change works from a user perspective [[18:15](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1095)], [[18:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1106)], [[18:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1112)].
    

### 3. Measurement, Self-Improvement Loops & Developer Roles

- **Online evals ("scores") over generic benchmarks:** Public benchmarks don't reflect your specific codebase or workflows. Recording agent traces enables automated scoring (e.g., LLM-as-a-judge scorers detecting failure modes like writing redundant tests) alongside team/DORA/spend metrics [[06:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=364)], [[06:27](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=387)], [[08:39](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=519)], [[12:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=734)], [[12:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=768)].
    
- **Closing the self-improvement loop & task-replay benchmarks:** Aggregating recurring failure patterns lets agents propose PRs to improve the factory definition (such as enforcing reading matching repo skills before implementation), while replaying curated past tasks across models produces cost-vs.-quality curves (e.g., comparing speed/cost vs. accuracy across models on your own tasks) to guide model routing and budget planning [[13:23](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=803)], [[13:56](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=836)], [[16:09](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=969)], [[16:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=992)], [[19:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1144)].
    
- **Product engineers vs. factory engineers:** Engineering splits into **product engineering** (shipping features/fixes through the factory) and **factory engineering** (refining skills, context, model mix, scorers, and harnesses)—with Lloyd noting that heavy factory infrastructure is often overkill for a solo developer on a basic subscription, but becomes high-leverage once a team reaches roughly 10+ engineers [[07:05](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=425)], [[07:22](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=442)], [[21:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1302)].
    

[How to Build a Software Factory That Improves Itself talk](https://www.youtube.com/watch?v=nKjPBAw_N_0)

  

This video directly covers Zach Lloyd's infrastructure approach to software factories, including sandboxed cloud execution, factory-as-code definitions, trace-driven scoring and benchmarking, and self-improving agent loops.