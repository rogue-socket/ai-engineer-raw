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
