---
title: Rethinking Claude Code Best Practices
category: Developer Guide
speaker: Lydia Hallie
organization: Anthropic
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-12
duration: 17m 32s
tags:
  - ai-engineering
  - claude-code
  - agent-safety
  - verification
source_url: "https://www.youtube.com/watch?v=vlfCjWuv4es"
---
# Rethinking Claude Code Best Practices

## Overview

A workflow shift from closely steering short coding sessions to supervising many longer, better-contained sessions that rely on permissions, sandboxes, CI, hooks, and risk-based review.

## Central claim

As models become more capable, move human effort from constant intervention to designing the environment, hard rules, verification checkpoints, and escalation boundaries.

## Key concepts and mechanisms

- **Reversibility-based delegation:** let agents make reversible mistakes; put destructive or sensitive actions behind explicit rules.
- **Layered safety:** use auto-mode classification for routine actions, deny rules for hard boundaries, and OS sandboxing for runtime controls.
- **Verification hooks:** run deterministic checks at lifecycle milestones and use the correct failure signal to require repair.
- **Orchestrated sessions:** an orchestrator decomposes work and uses role-appropriate models for planning/judgment and execution.

## Evidence and examples

- Anthropic’s cited change volume grew from about 2,500/day in May to more than 30,000/day in September.
- The auto-mode study illustrates why classifier approval is useful but insufficient for hard guarantees.
- Cloud sessions isolate long-running work from local secrets and continue after the laptop closes.

## Practical implications

Start with a larger-than-usual but reversible task, ensure CI covers the outcome you care about, then use observed friction to decide what to automate, sandbox, or prohibit.

## Limitations and open questions

Permission systems and sandboxes have scope boundaries; MCP servers and hooks may sit outside a local sandbox. Risk policies must be verified against the actual deployment environment.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

## Source

[Original source](https://www.youtube.com/watch?v=vlfCjWuv4es)
