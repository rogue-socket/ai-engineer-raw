---
title: How to Build a Software Factory That Improves Itself
category: AI Engineering
speaker: Zach Lloyd
organization: Warp
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-09
duration: 22m 01s
tags:
  - ai-engineering
  - software-factory
  - verification
source_url: "https://www.youtube.com/watch?v=nKjPBAw_N_0"
---
# How to Build a Software Factory That Improves Itself

## Overview

Warp presents a cloud-based software factory as governed infrastructure, with version-controlled workflows, traces, evaluations, and feedback that improves the factory itself.

## Central claim

Treat the factory as code and measure it on real work so recurring failures can inform changes to agents, models, and workflows.

## Key concepts and mechanisms

- Define agents, orchestration, integrations, automations, and benchmarks in version-controlled code.
- Capture traces and score production runs; replay curated tasks to compare model cost and quality.
- Use sandboxed environments and centralized governance; preserve model and infrastructure optionality.
- Separate product engineering from factory engineering as scale warrants.

## Evidence and examples

- Agents can propose factory changes in PRs based on recurring failure patterns.
- Spec adherence and computer-use evidence help reviewers assess real behavior.
- Lloyd suggests substantial factory infrastructure becomes more useful at team scale, while often being excessive for a solo developer.

## Practical implications

Start with representative tasks, observable outcomes, and a reviewable improvement loop. Evaluate gains against operating cost and organizational complexity.

## Limitations and open questions

The source presents a vendor's architecture and an approximate team-size heuristic; outcomes and suitable infrastructure depend on the organization.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]

## Source

[Original source](https://www.youtube.com/watch?v=nKjPBAw_N_0)
