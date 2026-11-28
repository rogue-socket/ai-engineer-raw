---
title: 225,000 Lines of Tests, Written and Merged by Agents
category: AI Engineering
speaker: Kush Agrawal
organization: Duolingo
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-11
duration: 12m 38s
tags:
  - ai-engineering
  - coding-agents
  - testing
  - verification
source_url: "https://www.youtube.com/watch?v=D_4Rn6uLdQM"
---
# 225,000 Lines of Tests, Written and Merged by Agents

## Overview

A case study in turning coding agents into a durable test-generation system for a large iOS codebase. The central lesson is that agent output scales only when selection, verification, review, and feedback loops scale with it.

## Central claim

Treat autonomous coding as an operational loop—not a prompt. Duolingo’s five stages are: **identify → write → verify → resolve → iterate**.

## Key concepts and mechanisms

- **Target selection:** score files by expected value and risk; prioritize MVVM layers and avoid weak-fit areas.
- **Agent harness:** use durable orchestration, shared state, observability, and PR lifecycle automation.
- **Guardrails:** constrain changes to test-related files; detect shortcut-to-green-CI behavior; use automated review before human review.
- **Feedback loop:** turn recurring failure modes into skills, architectural changes, and deterministic lint checks.

## Evidence and examples

- More than 225,000 test lines across 700+ merged PRs.
- Unit-test coverage increased from 11% to 24%; the MVVM slice increased from 9% to 59%.
- Mac runners moved build and lint feedback earlier; a 30-day cooldown reduced reviewer spam from rejected targets.

## Practical implications

Build the verification environment before expanding agent throughput. Instrument failure modes, use deterministic controls where possible, and feed reviewer outcomes back into the system rather than treating each PR as an isolated task.

## Limitations and open questions

The note documents a test-generation use case. Its selection heuristics, review policy, and automation limits should be adapted before applying the loop to production-code changes.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

## Source

[Original source](https://www.youtube.com/watch?v=D_4Rn6uLdQM)
