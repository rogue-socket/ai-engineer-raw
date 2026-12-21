---
title: Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher,
  Earendil
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil

## Overview

Ronacher backs a specific claim with a year of his own Pi session data: **the harness didn't change—the models did.** Pi's core toolset has been essentially frozen since the prior December, yet it does dramatically more today purely because underlying models improved. He closes with concrete harness directions for where scaffolding still needs to catch up: durable, suspendable agents for long-running work, and "code mode" paired with cheap classifier/decision models for large-scale workflow orchestration.

## Topics covered

- 1. The Harness Didn't Change—the Models Did
- 2. Harness Directions: Durable Agents, Code Mode & Classifier Models

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Infrastructure and Safe Environments|Agent Infrastructure and Safe Environments]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]

See the companion edition from the same source, [[AI Engineer - Structured/Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil|Developer Guide]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of the harness/infrastructure half of **Build the Workshop Before the Software Factory — Armin Ronacher, Earendil** (`[https://youtu.be/JNexz3Tbiu8](https://youtu.be/JNexz3Tbiu8)`), published on **2026-11-23** by **AI Engineer** (19m 55s). This half covers Ronacher's analysis of why his Pi coding agent's harness hasn't changed while its capability has, plus his proposed harness directions (durable agents, code mode, classifier models); the personal day-to-day practice half of this same talk (human attention as the bottleneck, knowing when to push back) is covered in the companion **Developer Guide** copy of this note.

### High-Level Overview

Ronacher backs a specific claim with a year of his own Pi session data: **the harness didn't change—the models did.** Pi's core toolset has been essentially frozen since the prior December, yet it does dramatically more today purely because underlying models improved. He closes with concrete harness directions for where scaffolding still needs to catch up: durable, suspendable agents for long-running work, and "code mode" paired with cheap classifier/decision models for large-scale workflow orchestration.

### 1. The Harness Didn't Change—the Models Did

- **Same tools, far more capability:** Pi's core toolset has been essentially unchanged since December of the prior year, yet it does dramatically more today purely because underlying models improved—to the point that previously essential scaffolding (e.g., a "Pi Auto Research" plugin for driving toward a goal like a performance improvement) is no longer necessary with current frontier models [[01:26](https://youtu.be/JNexz3Tbiu8?t=86)], [[01:44](https://youtu.be/JNexz3Tbiu8?t=104)], [[02:16](https://youtu.be/JNexz3Tbiu8?t=136)], [[02:32](https://youtu.be/JNexz3Tbiu8?t=152)].
    
- **Session data: fewer corrections, much longer unattended runs:** Analyzing his own Pi sessions (using Jev to classify them), Ronacher shows the number of corrections/interruptions he had to make dropping steadily as models improved, and the P90 task duration growing from ~2.5 minutes (Opus 4.6, December) to 14+ minutes with the newest models—without any harness change [[02:40](https://youtu.be/JNexz3Tbiu8?t=160)], [[02:49](https://youtu.be/JNexz3Tbiu8?t=169)], [[03:16](https://youtu.be/JNexz3Tbiu8?t=196)], [[03:25](https://youtu.be/JNexz3Tbiu8?t=205)].
    
- **Emergent tool preference:** Present-day agents lean on `bash` far more than other available tools purely as emergent model behavior, not configuration change, with "code mode" usage also creeping up over the same period [[03:50](https://youtu.be/JNexz3Tbiu8?t=230)], [[04:05](https://youtu.be/JNexz3Tbiu8?t=245)], [[04:14](https://youtu.be/JNexz3Tbiu8?t=254)].
    
- **Unprepared external systems:** Scaling agent usage is also quietly overloading infrastructure not built for the new volume—old personal websites, shared repos, and similar systems are "totally not ready" for the traffic agents now generate [[05:39](https://youtu.be/JNexz3Tbiu8?t=339)], [[05:47](https://youtu.be/JNexz3Tbiu8?t=347)], [[05:54](https://youtu.be/JNexz3Tbiu8?t=354)].
    

### 2. Harness Directions: Durable Agents, Code Mode & Classifier Models

- **Durable, suspendable/resumable agents:** As tasks grow from minutes to hours or run unattended overnight across thousands of issues, harnesses need agents that can checkpoint, suspend, and resume themselves rather than requiring a manual restart—partly for reliability, and partly for cost efficiency (e.g., flex/discounted token-cost scheduling where inference may pause for minutes, during which the agent and its sandbox should also suspend rather than idle expensively) [[15:20](https://youtu.be/JNexz3Tbiu8?t=920)], [[15:43](https://youtu.be/JNexz3Tbiu8?t=943)], [[15:51](https://youtu.be/JNexz3Tbiu8?t=951)], [[16:15](https://youtu.be/JNexz3Tbiu8?t=975)], [[16:23](https://youtu.be/JNexz3Tbiu8?t=983)].
    
- **Code mode + classifier/decision models for cheap orchestration:** Originating from an idea at Cloudflare, "code mode" gives the agent JavaScript (alongside bash) to natively orchestrate tool calls itself instead of stuffing thousands of tool definitions into context—now implemented in harnesses like Codex and Pi. Paired with cheap, fast decision models (like **Jev**), this lets a harness build an on-demand workflow with per-step decision points (e.g., triaging 3,000 incoming customer-support requests, deciding per item whether it needs more customer feedback) and resolve it in a fraction of the time and cost a full LLM-per-decision approach would take [[16:57](https://youtu.be/JNexz3Tbiu8?t=1017)], [[17:15](https://youtu.be/JNexz3Tbiu8?t=1035)], [[17:30](https://youtu.be/JNexz3Tbiu8?t=1050)], [[18:19](https://youtu.be/JNexz3Tbiu8?t=1099)], [[18:44](https://youtu.be/JNexz3Tbiu8?t=1124)], [[18:53](https://youtu.be/JNexz3Tbiu8?t=1133)].
    

[Build the Workshop Before the Software Factory talk](https://youtu.be/JNexz3Tbiu8)

This half of the talk directly covers Armin Ronacher's case—backed by a year of his own Pi coding-agent session data—that model improvement, not harness changes, is driving most recent gains, plus his two concrete proposed harness directions: durable/suspendable agents and code mode paired with classifier models for cheap, large-scale workflow orchestration.
