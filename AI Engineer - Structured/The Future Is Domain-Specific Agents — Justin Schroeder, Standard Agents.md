---
title: "The Future Is Domain-Specific Agents"
category: AI Engineering
speaker: Justin Schroeder
organization: Standard Agents
source_type: YouTube talk
source_channel: AI Engineer
video_published: "2026-06-29"
duration: "30m 38s"
source_url: https://www.youtube.com/watch?v=spNAUEgq_A8
tags:
  - ai-engineering
  - domain-scoped-agents
  - agent-harnesses
  - agent-composition
---
# The Future Is Domain-Specific Agents

## Overview

Schroeder proposes composing business workflows from agents that each own a bounded operation. The coordinator retains the overall objective. A specialist handles one part with its own tools, state, model, and rules, then returns a result for the next decision.

## Key concepts and mechanisms

- **Local context and model choice.** A Gmail specialist can answer a focused request using the relevant inbox evidence and its own instructions. The smaller context makes it possible to test whether a lower-cost model meets that operation’s quality bar. [16:37](https://youtu.be/spNAUEgq_A8?t=997)
- **Enforced boundaries.** Tools define the actions a specialist can take. Runtime rules set validation, stop conditions, and execution limits. Hooks can add context or run required operations at predictable points. [Standard Agent Specification](https://standardagentspec.org/) · [Hooks documentation](https://standardagents.ai/docs/core-concepts/hooks)
- **Composition and portability.** An agent can expose a bounded operation as a tool for its caller, including a coordinator or another specialist. Packaging the behavior and runtime requirements makes the specialist easier to reuse. [28:02](https://youtu.be/spNAUEgq_A8?t=1682) · [Standard Agent Specification](https://standardagentspec.org/)

## Evidence and examples

Schroeder illustrates delegation with a Salesforce specialist that retrieves sales results and a Google Workspace specialist that prepares the spreadsheet. He also reports more than 80% token efficiency on some internally scoped tasks and cites a 137× model-cost comparison. [16:37](https://youtu.be/spNAUEgq_A8?t=997) · [28:02](https://youtu.be/spNAUEgq_A8?t=1682)

## Practical implications

Define the inputs, expected result, and permitted actions for each handoff. Measure the full workflow’s success rate, retries, and cost per completed task so a cheap specialist can be evaluated alongside coordination costs.

## Evidence limits

The Salesforce flow is illustrative. The token-efficiency figure has an unspecified baseline, and the model-cost comparison omits workload and matched success rates. Treat the numbers as speaker-reported observations. [AI Engineer’s transcript](https://ai.engineer/talks/spNAUEgq_A8-future-is-domain-specific-agents)

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Domain-Scoped and Composable Agents|Domain-Scoped and Composable Agents]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Schroeder’s Standard Agent Specification talk]] sets out the portable runtime contract behind shareable agents.
- [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Will Brown on post-training]] describes how to hold the task fixed while testing different agent harnesses and runtimes.

## Source

[Original video](https://www.youtube.com/watch?v=spNAUEgq_A8) · [AI Engineer’s transcript](https://ai.engineer/talks/spNAUEgq_A8-future-is-domain-specific-agents) · [Standard Agent Specification](https://standardagentspec.org/)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — AI Engineering

**Source** — [The Future Is Domain-Specific Agents](https://www.youtube.com/watch?v=spNAUEgq_A8), presented by Justin Schroeder (Standard Agents) at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-06-29 UTC (30m 38s).

**Extraction basis** — [AI Engineer’s talk page and transcript](https://ai.engineer/talks/spNAUEgq_A8-future-is-domain-specific-agents) and the related [Standard Agent Specification](https://standardagentspec.org/).

### 1. Design around the business operation

Integrating a model into a real workflow involves recovery, validation, stopping rules, and inspection of each turn. Tools and skills add capabilities to an existing agent. Schroeder proposes moving distinct responsibilities into agents with their own model, system prompt, tools, and task history. [05:16](https://youtu.be/spNAUEgq_A8?t=316) · [13:27](https://youtu.be/spNAUEgq_A8?t=807)

### 2. Keep the request and authority narrow

A coordinator sends a specific question to a Gmail specialist. The specialist searches with its local context and returns the relevant facts. Schroeder argues that the smaller information and action surface can reduce token use, make permissions easier to review, and let cheaper models handle some operations. [16:37](https://youtu.be/spNAUEgq_A8?t=997) · [19:30](https://youtu.be/spNAUEgq_A8?t=1170)

### 3. Package the machinery with the agent

The proposed bundle includes callable tools, hooks that run at defined points, rules for limits and validation, and a filesystem and sandbox for artifacts and code. A tool can also delegate to another agent. In the Salesforce example, one specialist retrieves sales data and delegates spreadsheet creation to a Google Workspace specialist. [24:16](https://youtu.be/spNAUEgq_A8?t=1456) · [26:54](https://youtu.be/spNAUEgq_A8?t=1614) · [28:02](https://youtu.be/spNAUEgq_A8?t=1682)
