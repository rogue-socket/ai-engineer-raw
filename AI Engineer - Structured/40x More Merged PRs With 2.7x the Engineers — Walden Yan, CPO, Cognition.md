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
source_url: "https://www.youtube.com/watch?v=U92J5mCDLMc"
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

## Source

[Original source](https://www.youtube.com/watch?v=U92J5mCDLMc)
