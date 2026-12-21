---
title: 12 Rules for a Software Factory That Doesn't Ship Slop
category: AI Engineering
speaker: Dex Horthy
organization: Factory
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-23
duration: 20m 24s
tags:
  - ai-engineering
  - software-factory
  - verification
---
# 12 Rules for a Software Factory That Doesn't Ship Slop

## Overview

A perspective on maintaining code quality and human understanding as agents increase software production, emphasizing feedback, proportional planning, and accountable review.

## Central claim

Scale the pressure to start work together with fast verification and sufficient human judgment; otherwise generated code and review costs accumulate.

## Key concepts and mechanisms

- **Forward pressure** starts work from requests or incidents; **back pressure** supplies tests, reviews, linters, and other feedback before human review.
- Calibrate planning to expected pain: likelihood of change and difficulty of changing later.
- Use visual artifacts and real application verification to align on behavior.
- Keep experimental work gated and preserve the context behind decisions.

## Evidence and examples

- The talk cites SlopCodeBench to illustrate deterioration on evolving codebases and the tendency to optimize for immediate tests.
- Candidate incident fixes, feature flags, visual mockups, and repository-specific checks illustrate the approach.
- Generated output can be cheaper to produce than to understand and review.

## Practical implications

Match verification and planning to risk; invest in maintainable architecture and reviewer capacity as throughput increases.

## Limitations and open questions

Benchmark results and proposed rules are reported by the source; passing checks alone cannot establish long-term maintainability or user value.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory** (`[http://www.youtube.com/watch?v=-NFMsM2y0Vk](http://www.youtube.com/watch?v=-NFMsM2y0Vk)`), published on **2026-11-23** by **AI Engineer** (20m 24s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

**Dex Horthy** (formerly CEO/co-founder of **Human Layer**, now part of **Factory**) clarifies that he is not anti-software-factory—he argues that **software factories are fundamentally good engineering**, and that many factory practices have existed for decades [[00:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=30)], [[00:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=46)], [[01:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=105)], [[02:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=135)], [[02:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=175)]. Drawing on data (such as the **SlopCodeBench** benchmark from the University of Wisconsin and **Gabe Waransky**'s lab, and findings from **Faros**) and co-introducing the **Anti-Slop Manifesto** (`slopmanifesto.com`) alongside collaborators like **swyx** and **Philip**, he breaks down how to scale coding agents without degrading codebases or burning out human reviewers [[01:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=75)], [[01:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=96)], [[05:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=345)], [[08:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=486)], [[14:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=883)], [[14:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=894)].

  

### 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop

- **Pre-AI SDLC to agentic factories:** Traditional software delivery already has issue trackers, coding, tests, PRs, CI/linters, canary rollouts/feature flags, user feedback, and alerting [[02:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=164)], [[03:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=208)], [[03:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=227)]. Making it agentic means replacing manual execution where appropriate while controlling two forces:
    
    - **Forward pressure:** Automatically starting work from feature requests or production incidents (e.g., arriving at a 3 a.m. page with a candidate PR alongside the stack trace) [[04:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=251)], [[04:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=256)].
        
    - **Back pressure:** Fast verification loops—agentic reviews/tests, strong CI, linters, or formal/lean checks—so agents can hill-climb autonomously before a human steps in [[04:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=271)], [[04:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=280)], [[04:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=292)], [[05:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=304)].
        
- **Why "know your enemy" matters:** Horthy points to **SlopCodeBench** (where models like GPT-5.5 and Astra scored around ~15–16% on evolving codebases over time) to show that models often optimize for passing immediate tests rather than maintaining long-term architecture—exhibiting high cyclomatic complexity/lines per symbol, preferring exceptions over tuples in Python, reverting to older `%s` string formatting over f-strings, and compounding slop as future agents read slop-heavy code [[01:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=75)], [[01:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=85)], [[06:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=387)], [[07:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=453)], [[07:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=470)], [[08:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=506)], [[08:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=524)], [[16:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1005)].
    

### 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding

- **Calibrate planning to "expected pain":** Over-specifying trivial tasks wastes time, while under-specifying high-change or hard-to-reverse components (like database schemas) creates costly rework [[10:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=607)], [[10:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=639)], [[10:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=650)]. Horthy weighs _how likely something is to change_ against _how hard it is to change later_ [[10:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=639)].
    
- **Visual alignment & concrete test environments:** He mentions his `show-me` skill to communicate via HTML mockups, tables, and charts rather than walls of text, and stresses giving agents real verification tools (browsers, screenshots, video, `curl`, app builds/simulators) [[11:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=664)], [[11:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=688)], [[11:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=695)].
    
- **Anti-slop rules, feature flags & unified forge:** He highlights linters/rule sets (such as **Dylan Moy**'s Cloudflare anti-slop rules, Factory's ESLint plugin, and forking SlopCodeBench rules), using **feature flags** (e.g., PostHog, Statsig, LaunchDarkly) to safely test risky/experimental changes, keeping design/decision context unified rather than copy-pasting agent chats across Slack/docs, and recognizing what can vs. cannot be bought off-the-shelf (VMs/dev environments, harnesses like OpenCode or Pi, control planes vs. repo-specific verification) [[11:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=708)], [[11:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=718)], [[12:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=748)], [[12:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=764)], [[13:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=808)], [[13:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=818)], [[14:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=840)].
    

### 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility

- **Review cost is asymmetric:** Agent swarms can generate thousands of lines of code or long docs almost for free, while human attention and review effort remain finite—slop happens when the effort to produce something is much lower than the effort required to understand or verify it [[15:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=935)], [[15:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=942)], [[16:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=972)].
    
- **Slop is a tool in the right place, a liability in the wrong one:** Rapid prototyping or gated experiments behind feature flags can be great, but shipping unverified output into durable systems without taking ownership undermines maintainability and user outcomes [[12:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=732)], [[15:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=952)], [[19:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1140)].
    
- **Core ethos for developers:** AI amplifies human judgment—good or bad—and automated checks/linters aren't a full substitute for human care, taste, and accountability ("outcomes over outputs," "understanding over speed," and "give a shit") [[15:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=910)], [[16:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=962)], [[18:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1116)], [[19:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1190)].
    

[12 Rules for a Software Factory That Doesn't Ship Slop talk](https://www.youtube.com/watch?v=-NFMsM2y0Vk)

  

This video directly covers Dex Horthy's 12 practices for software factories, forward/back pressure loops, SlopCodeBench findings on AI-generated code quality, and the anti-slop principles for building with coding agents.