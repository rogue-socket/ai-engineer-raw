---
title: New Ways of Working with Codex
category: Developer Guide
speakers:
  - Dominik Kundel
  - Charlie Guo
organization: OpenAI
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-17
duration: 58m 03s
tags:
  - ai-engineering
  - codex
  - coding-agents
  - agent-harnesses
source_url: "https://www.youtube.com/watch?v=IPh9YsWvDQk"
---
# New Ways of Working with Codex

## Overview

A broad tour of Codex as a multi-surface agent harness spanning local work, cloud environments, Slack, ChatGPT, external context, shipping, review, and multi-agent delegation.

## Central claim

The useful unit is not a single CLI prompt: it is a context-rich harness that lets people delegate longer-running work, choose the right surface, and retain a fast human feedback loop.

## Key concepts and mechanisms

- **Shared harness, multiple surfaces:** local CLI, cloud, Slack, ChatGPT, remote control, and APIs use a common agent model.
- **Context as infrastructure:** repos, tools, plugins, app context, computer history, and team artifacts reduce repeated prompting.
- **Cloud execution:** multi-repo environments, snapshots, background updates, private-network access, and remote control support long tasks.
- **Delegation:** separate independent threads, tier models by task, and coordinate paired specialists.

## Evidence and examples

- A launch workflow can prepare a documentation PR, monitor Slack for changes, and deploy after a check-in.
- Appshots combine screenshot and accessibility context; computer use and a Chrome extension contribute testable application context.
- ChatGPT Spaces serve as shared, living plans and runbooks rather than static handoffs.

## Practical implications

Choose the fastest feedback surface for the task, keep repository-specific rules close to code, and use plugins for external context. Optimize the end-to-end loop instead of model speed alone.

## Limitations and open questions

Product names, models, and feature availability evolve quickly. Validate current behavior and security posture before adopting any cited capability.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Domain-Scoped and Composable Agents|Domain-Scoped and Composable Agents]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]

## Source

[Original source](https://www.youtube.com/watch?v=IPh9YsWvDQk)
