---
title: Every Company Is Building Agents That Can't Work Together
category: AI Engineering
speaker: Justin Schroeder
organization: Standard Agents
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-10
duration: 34m 49s
tags:
  - ai-engineering
  - agents
  - agent-architecture
  - standards
---
# Every Company Is Building Agents That Can't Work Together

## Overview

A proposal for composable, domain-scoped agents and a standard runtime contract, motivated by the fact that MCP and prompts do not standardize the agent harness itself.

## Central claim

Dedicated agents should be explicit, typed, composable software units with scoped tools, chosen models, and portable runtime semantics—not one broad, unrestricted general agent.

## Key concepts and mechanisms

- **Domain-scoped agents:** narrow authority improves safety, evaluation, repeatability, and model fit.
- **Code-defined specifications:** TypeScript agent definitions package prompts, tools, models, threads, hooks, and effects.
- **Conversation pairs:** Side A and Side B enable agent-to-agent, human-in-the-loop, and deterministic interactions.
- **Runtime contract:** separate execution semantics from storage or hosting implementation.

## Evidence and examples

- A battery-warranty agent is generated from process documentation with scoped business tools.
- The builder exposes agent endpoints and MCP access alongside thread inspection and token/cache metrics.
- Model pinning and fallbacks are used to exploit task-specific model strengths.

## Practical implications

Define an agent’s process boundary, tools, model, lifecycle, and observable outcomes as code. Treat reusable agents as deployable products rather than ad hoc prompt bundles.

## Limitations and open questions

The proposal is a specific ecosystem and specification; adoption and interoperability remain the practical test. Not every small automation warrants its own runtime abstraction.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Domain-Scoped and Composable Agents|Domain-Scoped and Composable Agents]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-standard-agents-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Every Company Is Building Agents That Can't Work Together — Justin Schroeder, Standard Agents** (`[http://www.youtube.com/watch?v=3Krz7Rdd4JI](http://www.youtube.com/watch?v=3Krz7Rdd4JI)`), published on **2026-11-10** by **AI Engineer** (34m 49s), focusing on coding agents, engineering setups, harnesses/scaffolding, and how developers use AI for coding.

  

### High-Level Overview

**Justin Schroeder** introduces **Standard Agents** (`standardagentspec.org`) and the **Standard Agent Specification**, arguing that while conventional wisdom says to expose business tools via MCP plus Markdown skill/`AGENTS.md` files to a single general agent, companies are still building dedicated, scoped agents for core business processes (such as HVAC warranty claims, crew scheduling, permits, financial aid, or billing disputes) [[00:00](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=0)], [[00:25](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=25)], [[01:40](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=100)], [[13:21](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=801)]. He defines agents as _deterministic software that harnesses non-deterministic model outputs_ and announces an open specification and **Standard Agent Builder** runtime so agents can be written in code, composed, packaged, and run across compatible hosts [[13:37](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=817)], [[28:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1736)].

  

### 1. Coding Agents, Domain-Scoped Agents & How to Use AI for Coding

- **Why dedicated agents vs. one giant general agent:** Giving an overly broad agent unrestricted tools creates liability ("if an agent can do anything, it might do anything") [[04:20](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=260)]. Narrowing a multi-turn agent to a specific process (like a warranty claim) improves trust, repeatability, and **efficacy**—and allows targeted evaluation and model pairing (for example, using **DeepSeek V4.1 Flash** for a tightly scoped task like Gmail or warranty handling, or exposing specialized agents as tools/MCP servers to a larger model like **Opus 5.5**) [[05:16](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=316)], [[05:53](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=353)], [[07:20](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=440)], [[08:37](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=517)].
    
- **Using coding agents to author agents:** Rather than hand-writing every agent harness from scratch, Schroeder builds agents in code so coding agents (such as **Claude Code** using **Opus**) can read a process specification—like a PDF for a battery warranty workflow—and generate the agent definition, prompts, and scoped tools automatically [[16:03](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=963)], [[29:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1752)], [[29:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1796)].
    
- **Pair-agent conversations & built-in QA:** Conversations in the spec have two sides (Side A and Side B), allowing AI-to-AI loops (such as an asset worker and asset reviewer catching issues like watermarks) alongside human-in-the-loop or deterministic handlers [[19:31](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1171)], [[21:02](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1262)], [[22:35](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1355)].
    

### 2. Engineering Setups, Runtimes & The Standard Agent Specification

- **Why a harness/runtime standard is missing:** While standards exist around agents (such as MCP, skills, `AGENTS.md`, A2A, ACP, and payments), the agent **harness / runtime** itself often gets rebuilt differently in every codebase—complicating sharing, hosting portability, and composition [[09:48](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=588)], [[11:25](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=685)], [[12:07](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=727)].
    
- **TypeScript as the spec language:** Everything in the spec is defined in TypeScript (alongside **Rust / Rust-like** systems as the other key language class Schroeder highlights) so agents can be strongly typed, bundled/distributed cleanly (e.g., as packages), and executed rapidly without heavy build barriers [[15:36](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=936)], [[16:22](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=982)], [[17:14](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1034)].
    
- **Pinning models & leveraging "jaggedness":** Because models vary in strengths and cost across tasks, the spec lets agents define an explicit primary model (with fallback models) rather than swapping models blindly—taking advantage of model specialization (such as **Tencent Hunyuan3D** / `y3` for 3D zen gardens or **Typesafe AI's Jev** for decision/routing checks) [[18:04](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1084)], [[18:35](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1115)], [[26:21](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1581)].
    
- **Threads, sandboxes, hooks, effects & runtimes:** In the spec, each **thread** acts as an isolated working environment (with messages, tools, sub-agents, KV store, file/storage operations, optional sandboxed code execution/code mode, and optional endpoints), lifecycle **hooks** run deterministic events (and **parent hooks** let child sub-agents integrate), **effects** schedule future actions, and the **runtime contract** defines execution semantics independently of underlying storage (such as Cloudflare Durable Objects backing file reads) [[23:24](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1404)], [[24:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1452)], [[25:04](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1504)], [[27:27](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1647)], [[28:02](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1682)].
    

### 3. Harnesses, Scaffolding & Demo Walkthrough

- **Standard Agent Builder & observability:** Schroeder demos generating a battery warranty agent in **Standard Agent Builder** (~5 minutes 21 seconds in real time), showing scoped tools (`check battery`, `offer trade-in`, `report safety issue`, `ship replacement`, `escalate to lead`), a dedicated model choice, an admin thread view with token/cache metrics (noting a 94% cache hit rate in the example) and full request inspection, plus HTTP/WebSocket endpoints and MCP exposure [[28:56](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1736)], [[30:44](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1844)], [[31:12](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1872)], [[31:42](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1902)], [[32:38](https://www.youtube.com/watch?v=3Krz7Rdd4JI&t=1958)].
    

[Every Company Is Building Agents That Can't Work Together talk](https://www.youtube.com/watch?v=3Krz7Rdd4JI)

  

This video directly covers Justin Schroeder's presentation on standardizing agent harnesses and building composable, code-defined domain agents with the Standard Agent Specification.