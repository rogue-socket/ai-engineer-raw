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
