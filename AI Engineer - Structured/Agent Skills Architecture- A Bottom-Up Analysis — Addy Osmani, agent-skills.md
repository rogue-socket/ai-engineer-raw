---
title: "Agent Skills Architecture — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/addyosmani/agent-skills
organization: "addyosmani/agent-skills"
tags:
  - ai-engineering
  - agent-skills
  - agent-evaluation
---
# Agent Skills Architecture — A Bottom-Up Analysis

## Overview

A source-level reading of Addy Osmani’s agent-skills repository. The pack organizes complete workflows by software delivery phase and backs them with shared review checklists, command adapters, and a layered evaluation harness.

## Central claim

The distinguishing infrastructure is how the pack measures skill discovery and behavior, translates constraints into checks, and maintains equivalent command surfaces across supported clients.

## Key concepts and mechanisms

- The snapshot contains 26 skills grouped by delivery phase. Most are complete workflows. Shared reference checklists let reviewer personas apply a consistent bar.
- The `ship` command dispatches specialist reviewers through the orchestrator. The architecture limits nested persona calls and keeps reviewers focused on their own evidence.
- Evaluation separates linting, deterministic routing tests, and optional behavioral runs in disposable repositories. The routing ranker is a proxy for discovery, while the behavioral tier examines actual agent traces.
- `constraint-driven-development` produces a structured requirements artifact for downstream checks and distinguishes externally verifiable constraints from checks the agent can satisfy without delivering working behavior.

## Evidence and examples

- `simplify-ignore.sh` temporarily hides marked regions of a working file behind content-addressed placeholders and restores them using a cached copy. The hook’s recovery paths and live-file mutations are part of its operating trade-off.
- The source records changes in routing behavior between host versions and uses CI to align its parallel command surfaces. The recorded findings show why both the host and the packaging path belong in the test matrix.

## Practical implications

Evaluate the skill file, the conditions that load it, and the agent behavior it produces as separate layers. Tie consequential requirements to checks that inspect the artifact or its actual behavior.

## Limitations and open questions

This is an analysis of a repository snapshot. Routing results depend on the tested client version, and a deterministic ranking proxy cannot establish how a live host will route every request.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

## Source

[Original source](https://github.com/addyosmani/agent-skills)
