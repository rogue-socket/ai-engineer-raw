---
title: "Skills for Real Engineers — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/mattpocock/skills
organization: "Matt Pocock"
tags:
  - ai-engineering
  - agent-skills
  - specification
---
# Skills for Real Engineers — A Bottom-Up Analysis

## Overview

A source-level reading of Matt Pocock’s skill pack. Its core is a small set of composable skills that make decisions explicit and carry those decisions through specs, tickets, tests, and handoffs.

## Central claim

The reusable unit is often an unresolved decision. The pack makes decisions easier to discuss, store, and hand off before more execution is delegated.

## Key concepts and mechanisms

- `grilling` works through the dependencies between open questions. `grill-with-docs` combines that investigation with shared vocabulary and durable design decisions.
- `ask-matt` maps workflow steps without executing them. Its phase-boundary guide helps choose whether to continue, clear context, hand off, delegate, or compact.
- `wayfinder` indexes sharp decisions as linked tracker tickets. Explicit dependencies identify the next open decisions, claims support coordination across sessions, and less-defined questions stay out of the ticket queue.
- Release allowlists and staged skill promotion control what ships. The project’s triage rules and scope records apply the same decision discipline to changes to the pack itself.

## Evidence and examples

- The source traces the build chain from shared understanding through tracer-bullet tickets, implementation, tests, and review.
- The generated wizard templates encode safety behavior in reusable helpers. The changelog shows how specific failures led to changes in those helpers and in the pack’s routing and issue-tracking guidance.

## Practical implications

Record decisions and behavioral contracts in durable artifacts that fresh sessions can use. Add a skill when its behavior cannot already be composed from existing skills.

## Limitations and open questions

This is an architecture snapshot. Its workflow presumes that people and agents can use shared documents or a tracker as the project’s source of decisions.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]

## Source

[Original source](https://github.com/mattpocock/skills)
