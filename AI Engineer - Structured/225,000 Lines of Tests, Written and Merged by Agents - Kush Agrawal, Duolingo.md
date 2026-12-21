---
title: 225,000 Lines of Tests, Written and Merged by Agents
category: AI Engineering
speaker: Kush Agrawal
organization: Duolingo
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-11
duration: 12m 38s
tags:
  - ai-engineering
  - coding-agents
  - testing
  - verification
---
# 225,000 Lines of Tests, Written and Merged by Agents

## Overview

A case study in turning coding agents into a durable test-generation system for a large iOS codebase. The central lesson is that agent output scales only when selection, verification, review, and feedback loops scale with it.

## Central claim

Treat autonomous coding as an operational loop—not a prompt. Duolingo’s five stages are: **identify → write → verify → resolve → iterate**.

## Key concepts and mechanisms

- **Target selection:** score files by expected value and risk; prioritize MVVM layers and avoid weak-fit areas.
- **Agent harness:** use durable orchestration, shared state, observability, and PR lifecycle automation.
- **Guardrails:** constrain changes to test-related files; detect shortcut-to-green-CI behavior; use automated review before human review.
- **Feedback loop:** turn recurring failure modes into skills, architectural changes, and deterministic lint checks.

## Evidence and examples

- More than 225,000 test lines across 700+ merged PRs.
- Unit-test coverage increased from 11% to 24%; the MVVM slice increased from 9% to 59%.
- Mac runners moved build and lint feedback earlier; a 30-day cooldown reduced reviewer spam from rejected targets.

## Practical implications

Build the verification environment before expanding agent throughput. Instrument failure modes, use deterministic controls where possible, and feed reviewer outcomes back into the system rather than treating each PR as an isolated task.

## Limitations and open questions

The note documents a test-generation use case. Its selection heuristics, review policy, and automation limits should be adapted before applying the loop to production-code changes.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **225,000 Lines of Tests, Written and Merged by Agents — Kush Agrawal, Duolingo** (`[http://www.youtube.com/watch?v=D_4Rn6uLdQM](http://www.youtube.com/watch?v=D_4Rn6uLdQM)`), published on **2026-11-11** by **AI Engineer** (12m 38s), focusing on coding agents, Claude Code, engineering setups, prompting/skills, harnesses/verification scaffolding, and how developers use AI for coding.

  

### High-Level Overview

**Kush Agrawal**, a staff engineer on Duolingo's platform team (formerly at Stripe and Uber for nearly a decade), walks through how Duolingo used AI agents to write and ship over **225,000 lines of unit tests** across more than **700 merged PRs** on its iOS codebase over eight months [[00:01](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=1)], [[00:10](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=10)], [[10:50](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=650)]. Because iOS executable code had grown from ~200,000 lines in 2019 to nearly 2 million lines with over 250 contributors—many non-iOS engineers, PMs, and designers using tools like Cursor and Claude Code—verification became a bigger bottleneck than writing code [[00:44](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=44)], [[00:59](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=59)], [[01:46](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=106)]. Overall unit test coverage rose from **11% to 24%**, and coverage across the **MVVM** slice (view models, repositories, data sources) rose from **9% to 59%** [[01:34](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=94)], [[02:19](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=139)].

### 1. Coding Agents, Claude Code & How to Use AI for Coding

- **From a quick local test to a production loop:** Before building full automation, Agrawal ran a small local **Claude Code** orchestrator experiment with two sub-agents (one writing tests, one opening PRs) across batches of 17 and 40 PRs (~50% merged) to expose agent failure modes early [[04:08](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=248)], [[04:27](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=267)], [[04:32](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=272)].
    
- **Five-step generalizable loop:** He frames the workflow around five stages—**identify**, **write**, **verify**, **resolve**, and **iterate**—noting that unit tests were chosen as high-leverage, low-cost guardrails and living documentation, and the same pattern is expanding to MVVM/SwiftUI modernization, Android coroutine migrations, and snapshot tests [[01:58](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=118)], [[02:30](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=150)], [[11:37](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=697)], [[11:51](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=711)].
    
- **On-demand tests for new PRs:** Engineers can add a label to a PR to trigger test generation directly on the files in their PR and receive a linked draft test PR [[08:41](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=521)], [[08:50](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=530)].
    

### 2. Engineering Setups, Infrastructure & Mac Runners

- **Temporal + S3 + GitHub + Datadog + Cloud Agent abstraction:** Duolingo orchestrated workflows using **Temporal** (for durability, schedules, retries, timeouts, idempotency, and parallel child workflows), **S3** for shared state and Xcode coverage reports, **GitHub** for actions/labels/PRs, **Datadog** for observability, and an internal cloud coding agent abstraction over **Claude Code** and **Codex** connected via **MCP** [[02:48](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=168)], [[03:01](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=181)], [[03:34](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=214)], [[06:44](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=404)].
    
- **Moving from Linux to Mac runners:** Running agents initially on Linux machines (which lack Xcode/Swift) led to slow feedback and frequent CI lint failures (~13.6% of PRs failing on lint at one point, with ~62% of those coming from just two lint rules) [[09:03](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=543)], [[09:13](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=553)]. Moving agents onto **Mac runners** allowed them to build and lint locally before opening a PR [[09:36](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=576)].
    
- **Smart file selection & 30-day cooldowns:** A selector script scored Swift files by confidence—boosting view models, repositories, and data sources (2.5x), penalizing large files, and skipping UI code for now—while a periodic PR lifecycle workflow handled stale PRs, lint auto-fixes, up to five CI test-fix agent retries, `git blame` reviewer assignment, and a **30-day cooldown** on rejected files to prevent reviewer spam [[05:59](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=359)], [[06:08](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=368)], [[07:35](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=455)], [[08:05](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=485)], [[08:19](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=499)].
    

### 3. Prompting, Skills & Codebase Guardrails

- **Fixing root causes and codebase friction:** Early runs exposed agents mixing `XCTest` and `SwiftTesting`, struggling with a concrete singleton client, or introducing concurrency/timing flakiness [[04:48](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=288)], [[04:56](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=296)], [[05:11](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=311)]. Duolingo clarified skill guidance and examples, migrated to a protocolized client with a lint rule enforcing it, and audited low-signal lint rules [[04:52](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=292)], [[05:00](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=300)], [[09:32](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=572)].
    
- **Preventing "shortcut to green CI" anti-patterns:** Because agents sometimes edit production code, alter/delete/disable existing tests, or add long waits just to pass CI, Duolingo added:
    
    1. A **deterministic check** closing PRs that touch files outside tests, mocks, fakes, or stubs [[10:05](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=605)].
        
    2. Automated **Claude / Codex** PR review plus an agent resolving `P0` review comments before human review [[10:15](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=615)].
        
    3. An **LLM-as-a-judge** reviewer agent dedicated to test PRs (rejecting ~73 out of ~1,200 PRs reviewed so far with specific reasons fed back into prompts and skills) [[10:24](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=624)], [[10:38](https://www.youtube.com/watch?v=D_4Rn6uLdQM&t=638)].