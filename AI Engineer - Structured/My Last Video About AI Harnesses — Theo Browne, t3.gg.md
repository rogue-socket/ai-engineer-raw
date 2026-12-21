---
title: "My Last Video About AI Harnesses"
category: AI Engineering
speaker: Theo Browne
organization: t3.gg
source_type: YouTube talk
source_channel: Theo - t3.gg
video_published: "2026-10-30"
duration: "49m 29s"
source_url: https://www.youtube.com/watch?v=ebILGCoN4UU
tags:
  - ai-engineering
  - agent-harnesses
  - mcp
  - portability
---
# My Last Video About AI Harnesses

## Overview

Browne separates the interface a person uses, the model that requests actions, and the harness that executes them. He uses T3 Code to illustrate why a shared front end can make different runtimes feel similar while their underlying behavior differs.

## Key concepts and mechanisms

- The harness advertises capabilities, interprets structured tool requests, executes tools, and returns results. One product can package both the interface and the runtime.
- Built-in tools and MCP integrations differ in ownership. An MCP server can expose a shared capability to several runtimes, whether it runs as a local subprocess or is reached over HTTP.
- Switching the model inside a shared interface may switch the runtime and its skills, tools, settings, and permissions. Portability across those boundaries takes explicit integration.

## Evidence and examples

- Browne describes users expecting Claude Code skills to carry over after selecting Codex in T3 Code. The interface stayed familiar while the runtime configuration changed.
- T3 Code describes itself as an agentic development environment. Browne’s companion article gives cross-runtime subagent tools as an example of functionality the application can expose through MCP.

## Practical implications

Record the interface, model, and runtime separately in comparisons. Check whether the same tools, permissions, skills, and handoffs work on a representative task.

## Evidence limits

The architecture is grounded in Browne’s companion article. Runtime invisibility and tighter model–harness coupling are his predictions. The complete captions were unavailable and the video seek points are approximate.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]

## Source

[Original source](https://www.youtube.com/watch?v=ebILGCoN4UU) · [Browne’s companion article](https://t3.gg/blog/post/what-is-a-harness) · [Tool dispatch, around 14:00](https://youtu.be/ebILGCoN4UU?t=840) · [Runtime switching, around 39:34](https://youtu.be/ebILGCoN4UU?t=2374) · [MCP transports](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

**Source:** [My last video about ai harnesses](https://www.youtube.com/watch?v=ebILGCoN4UU), published by Theo - t3.gg on 2026-10-30 (49m 29s).

**Extraction basis:** [Theo’s companion article](https://t3.gg/blog/post/what-is-a-harness) covers the architecture. A [published talk recap](https://homus.dev/talks/my-last-video-about-ai-harnesses) covers the later argument about portability. The full captions were unavailable. Approximate seek points come from the [mirror’s chapter index](https://www.bilibili.com/video/BV1xLxx6EEGj/).

### High-Level Overview

Browne separates the application a person uses from the runtime a model uses to act. His product argument is that users should eventually choose based on what a model and its runtime can do together, how well the workflow fits, and what it costs. Hiding the runtime choice from users requires real integration work. [Companion article](https://t3.gg/blog/post/what-is-a-harness) · [42:54](https://youtu.be/ebILGCoN4UU?t=2574)

### 1. Interface, model, and harness

- The interface presents the workflow to the human. The model emits responses, including structured requests for actions. The harness exposes tools, interprets those requests, executes the tools, and returns results to the model. In this framing, an agent combines a model with a harness. [14:00](https://youtu.be/ebILGCoN4UU?t=840) · [Companion article](https://t3.gg/blog/post/what-is-a-harness)
- A single product can ship both interface and runtime. Browne uses Claude Code and Codex to illustrate why the layers get conflated, and describes T3 Code as an agentic development environment that connects to existing runtimes. [16:59](https://youtu.be/ebILGCoN4UU?t=1019) · [T3 Code repository](https://github.com/pingdotgg/t3code)

### 2. Built-in tools and MCP integrations

- The harness has its own tools, such as file operations. It can also reach capabilities exposed by another component. Browne describes putting T3 Code’s cross-runtime functionality behind one MCP server so supported runtimes can call it without separate implementations for each. [Companion article](https://t3.gg/blog/post/what-is-a-harness)
- The boundary is about which component owns the capability. MCP can connect to a local subprocess over stdio or to an HTTP endpoint. [MCP transport specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)

### 3. What switching runtimes actually changes

- A model picker can hide a runtime switch. Browne describes users expecting skills configured in Claude Code to appear when switching to Codex within T3 Code. The shared interface stayed familiar, but the provider-specific configuration did not transfer. [39:34](https://youtu.be/ebILGCoN4UU?t=2374) · [Talk recap](https://homus.dev/talks/my-last-video-about-ai-harnesses)
- His prediction is that models and their vendor runtimes will increasingly be optimized together. A front end still has to reconcile different capabilities and behaviors to make switching feel seamless. This is Browne’s product thesis, without a controlled benchmark establishing that runtime differences are negligible. [42:54](https://youtu.be/ebILGCoN4UU?t=2574) · [46:02](https://youtu.be/ebILGCoN4UU?t=2762)

### Practical implication

When comparing coding-agent setups, record the interface, model, and harness version separately. Run the same representative task and check which skills, tools, permissions, and handoffs actually carry over. This is an implication drawn from the talk’s distinction between the layers.
