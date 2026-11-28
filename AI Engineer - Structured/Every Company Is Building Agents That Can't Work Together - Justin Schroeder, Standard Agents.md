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
source_url: "https://www.youtube.com/watch?v=3Krz7Rdd4JI"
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

## Source

[Original source](https://www.youtube.com/watch?v=3Krz7Rdd4JI)
