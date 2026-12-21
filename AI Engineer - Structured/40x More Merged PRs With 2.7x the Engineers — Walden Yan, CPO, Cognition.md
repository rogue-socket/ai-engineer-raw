---
title: 40x More Merged PRs With 2.7x the Engineers
category: AI Engineering
speaker: Walden Yan
organization: Cognition
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-18
duration: 14m 08s
tags:
  - ai-engineering
  - coding-agents
  - software-factory
  - agent-operations
---
# 40x More Merged PRs With 2.7x the Engineers

## Overview

A case study in treating agentic engineering as a software factory: autonomous agents work in isolated, continuously repaired environments and optimize measurable, long-running jobs rather than isolated tickets.

## Central claim

The throughput gain comes from redesigning ownership, environments, and feedback loops around agents—not from adding an agent to the existing ticket workflow.

## Key concepts and mechanisms

- **Jobs over tasks:** define an ongoing outcome, metric, and reporting cadence instead of a one-off prompt.
- **Isolated execution:** give each agent a reproducible VM with local services and mocked dependencies.
- **Self-improving factory:** collect execution data so agents can improve CI, linting, tests, and their own skills.
- **Vertical ownership:** small pods own the customer signal, QA, product judgment, and agent delegation.

## Evidence and examples

- Merged PR throughput rose 40× while engineering headcount grew 2.7×.
- A fresh VM is rebuilt hourly; agents can repair broken snapshots.
- An iOS-to-Android parity loop reportedly merged 40–50 PRs/day during active periods.

## Practical implications

Make an agent’s environment safe, reproducible, and observable before expanding its scope. Convert measurable product or operational outcomes into recurring agent jobs.

## Limitations and open questions

The examples are highly resourced and organization-specific. A smaller team should start with a narrow metric and a bounded environment before adopting a full software-factory model.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Domain-Scoped and Composable Agents|Domain-Scoped and Composable Agents]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/yan-cognition-pr-throughput-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition** (`[http://www.youtube.com/watch?v=U92J5mCDLMc](http://www.youtube.com/watch?v=U92J5mCDLMc)`), published on **2026-11-18** by **AI Engineer** (14m 08s), with focus on coding agents, engineering setups, prompting/goal-setting, harnesses/scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

Cognition co-founder and CPO **Walden Yan** shares how his internal engineering team scaled **merged PR throughput by 40x** over roughly 12 months alongside **2.7x engineering headcount growth** (over 10x output per engineer) without lowering quality [[00:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=12)], [[00:38](https://www.youtube.com/watch?v=U92J5mCDLMc&t=38)], [[01:04](https://www.youtube.com/watch?v=U92J5mCDLMc&t=64)]. Rather than just buying an agent, the shift came from restructuring team ownership, building isolated VM/testing infrastructure and self-improving harnesses, and moving from one-off tasks to long-running, metric-driven **jobs** [[01:30](https://www.youtube.com/watch?v=U92J5mCDLMc&t=90)], [[04:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=274)], [[08:01](https://www.youtube.com/watch?v=U92J5mCDLMc&t=481)].

### 1. Coding Agents & How Cognition Uses Them

- **End-to-end "software factory" defaults:** Cognition aims for a self-driving flow where PRs can go from initial bug report to merge, monitoring, and maintenance with **Devin** running the default end-to-end loop and escalating to humans when judgment is needed [[01:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=109)].
    
- **Slack-first, evidence-video workflows:** Customer bug reports (such as a video on Slack) get forwarded into an internal channel where Devin is tagged [[03:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=214)]. Devin opens a PR and posts back a **video showing the fix and proof**, letting engineers review/respond in Slack without constantly opening an IDE or GitHub [[03:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=226)].
    
- **Real-world multi-agent & long-horizon examples:**
    
    - **Vera Rubin GPU inference stack:** Allocated dedicated GPUs and given a throughput/TPM goal over ~1 week, an agent explored and tested strategies, surfacing ~8–9 changes (submitted for human approval) that lifted throughput past GB300 performance [[09:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=589)].
        
    - **iOS-to-Android parity loop:** An engineer named Sam set up Devin with a high-level goal and permanent hooks to track iOS changes and Slack feedback, run live pixel-for-pixel QA against iOS, and merge upward of ~40–50 PRs/day on active stretches over 44 days with minimal human messages [[11:08](https://www.youtube.com/watch?v=U92J5mCDLMc&t=668)], [[12:20](https://www.youtube.com/watch?v=U92J5mCDLMc&t=740)].
        

### 2. Engineering Setups & Infrastructure

- **Docker Compose + mocked third-party services in VMs:** Previously, engineers tested against cloud staging environments and live servers/databases with manual clicks [[04:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=282)]. Cognition migrated services to run locally via **Docker Compose** with mocked third-party services inside a single **VM** per agent—isolating agents from live services [[04:53](https://www.youtube.com/watch?v=U92J5mCDLMc&t=293)].
    
- **Hourly fresh VM rebuilds + auto-repair:** VMs rebuild every hour from scratch with the latest codebase; if a build breaks amid fast changes, Devin acts as first responder to fix the VM snapshot so new agents start on a fresh environment [[05:18](https://www.youtube.com/watch?v=U92J5mCDLMc&t=318)].
    
- **Advanced in-VM testing:** For features like joining voice on Zoom calls, an agent spun up multiple accounts inside its VM, joined the same call, and exchanged voice memos to test end-to-end behavior [[06:38](https://www.youtube.com/watch?v=U92J5mCDLMc&t=398)].
    
- **iPads & stronger security:** Because testing runs in controlled cloud VMs rather than relying on local machine setups/secrets, engineers don't need laptops to test changes—some use **iPads**, reducing local key/DevOps exposure risks [[06:10](https://www.youtube.com/watch?v=U92J5mCDLMc&t=370)].
    

### 3. Harnesses, Scaffolding & Recursive Self-Improvement

- **Agents maintaining their own test skills:** Agents need to learn how to test the codebase, and cloud agents can maintain their own testing **skills** as the codebase and test procedures evolve [[05:47](https://www.youtube.com/watch?v=U92J5mCDLMc&t=347)].
    
- **Agents optimizing the software factory itself:** Because PRs, code changes, decisions, and execution data are tracked across the codebase, agents can analyze where time or tokens are wasted, propose scripts or tests, and post daily suggestions in a channel—such as shaving ~1 minute off CI via Node setup tweaks or catching ~20% more bugs earlier via lint scripts before AI code review [[07:06](https://www.youtube.com/watch?v=U92J5mCDLMc&t=426)], [[07:39](https://www.youtube.com/watch?v=U92J5mCDLMc&t=459)].
    

### 4. Prompting vs. Giving "Jobs" & Measurable Goals

- **Shift from tasks to ongoing jobs:** Yan argues the next step is moving from giving agents isolated _tasks_ to giving them _jobs_ like co-workers [[08:01](https://www.youtube.com/watch?v=U92J5mCDLMc&t=481)].
    
- **Don't just prompt—set metrics and long-horizon goals:** Instead of micromanaging step-by-step instructions for something like **P99 latency**, give the goal and let the agent add telemetry, set up alerts (such as Datadog alerts), break down tasks, post weekly Slack updates, and send daily phone progress reports [[08:27](https://www.youtube.com/watch?v=U92J5mCDLMc&t=507)].
    
- **Turn anything measurable into a 24/7 loop:** If a target can be boiled down to a metric—latency, click latency, UI layout shifts (bounding boxes), or onboarding retention—set up an agent to optimize it continuously [[09:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=552)].
    

### 5. New-Age Developers & Team Structure

- **Stop just picking off tickets for an agent:** Around March of that year, Cognition told engineers that simply grabbing a Linear ticket and handing it to an agent to implement isn't enough when routine describable implementation can go to Devin [[02:17](https://www.youtube.com/watch?v=U92J5mCDLMc&t=137)].
    
- **Small full-stack/vertical pods:** Large teams were split into small pods (e.g., 2–3 engineers) equipped with agent swarms and broader ownership—handling customer bug listening, QA, and product management, while each engineer runs their own Linear board and delegates implementation to agents [[02:45](https://www.youtube.com/watch?v=U92J5mCDLMc&t=165)].
    
- **Ambition as the bottleneck:** When agent loops are set up well, team ambition—not raw coding throughput—becomes the main constraint [[13:31](https://www.youtube.com/watch?v=U92J5mCDLMc&t=811)].