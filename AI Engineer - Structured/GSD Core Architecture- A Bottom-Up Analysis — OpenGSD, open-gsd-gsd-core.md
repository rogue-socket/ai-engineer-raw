---
title: "GSD Core Architecture — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/open-gsd/gsd-core
organization: "OpenGSD"
tags:
  - ai-engineering
  - agent-harnesses
  - orchestration
---
# GSD Core Architecture — A Bottom-Up Analysis

## Overview

A source-level study of GSD Core as a stateful workflow system. Its five phases run on a combination of thin coordinators, fresh worker contexts, file-backed handoffs, and explicit hook and state contracts.

## Central claim

The architecture makes agent work auditable by defining what a workflow consumes, what it produces, and how state changes across separate sessions.

## Key concepts and mechanisms

- Discuss, plan, execute, verify, and ship are encoded as phase workflows. An execution phase declares its agents, artifacts, and hook points.
- Independent plans can execute in waves. Workers start in fresh contexts, use file-backed artifacts to hand off work, and get additional context only under the configured policy.
- A shared CLI resolves model roles and dispatches tools. Runtime capabilities affect the available execution strategy, including whether a host can coordinate parallel workers reliably.
- `STATE.md` transactions derive frontmatter from the authoritative body and apply field-specific preservation policies. The reported changed fields come from the state actually persisted.

## Evidence and examples

- The note follows dependency waves through `execute-phase.md` and traces the state write path through named architecture decisions and transaction code.
- Runtime hook crash policy and explicit unreadable or degraded outcomes illustrate defense in depth at the harness boundary.

## Practical implications

For work that spans sessions, define observable transitions and give workers the smallest context needed for their phase. Preserve important handoffs in artifacts a fresh session can inspect.

## Limitations and open questions

The note describes a large project and includes transition work in progress. Features and guarantees depend on the runtime and project version.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]

## Source

[Original source](https://github.com/open-gsd/gsd-core)
