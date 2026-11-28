---
title: Build Your Own AI Software Factory with Claude Code
category: AI Engineering
speaker: ZazenCodes
organization: ZazenCodes
source_type: YouTube talk
source_channel: ZazenCodes
video_published: 2026-10-07
duration: 28m 02s
tags:
  - ai-engineering
  - software-factory
  - claude-code
  - multi-agent-systems
source_url: "https://www.youtube.com/watch?v=ctoaIC4LHmI"
---
# Build Your Own AI Software Factory with Claude Code

## Overview

A repo-local implementation of an agentic software factory that coordinates specialized sub-agents through Markdown state, review loops, approval gates, dashboards, and Git worktrees.

## Central claim

A simple, owned factory harness is more useful than a large opaque skill pack: it makes routing, state, escalation, and trade-offs visible enough to adapt to a team’s needs.

## Key concepts and mechanisms

- **Orchestrated roles:** spec writer, builder, reviewers, and approver have explicit responsibilities and bounded rework.
- **Markdown-backed state:** a local factory directory, backlog, artifacts, and dashboard make jobs inspectable.
- **Worktree isolation:** parallel jobs need separate working copies and branch state.
- **Risk gates:** high-risk or sensitive changes stop for human approval before merge.
- **Closed-loop expansion:** issue, Slack, error, and runtime-metric triggers can become future intake signals.

## Evidence and examples

- The factory caps review/rework loops and exposes items that require a human.
- Git worktrees and separate sessions enable concurrent backlog processing.
- Model and effort choices are routed differently for orchestration and cheaper execution.

## Practical implications

Start with one observable pipeline in the repository, run a single job first, and only then add parallelism, external intake, and production feedback. Keep orchestration state easy to inspect.

## Limitations and open questions

Markdown state and local dashboards are lightweight rather than a durable workflow engine. Parallel work and multi-agent context passing also raise operational and token costs.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]

## Source

[Original source](https://www.youtube.com/watch?v=ctoaIC4LHmI)
