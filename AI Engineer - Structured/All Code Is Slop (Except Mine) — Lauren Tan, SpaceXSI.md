---
title: All Code Is Slop (Except Mine)
speaker: Lauren Tan
organization: SpaceXSI
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-14
duration: 17m 32s
tags:
  - ai-engineering
  - coding-agents
  - architecture
  - verification
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g"
---
# All Code Is Slop (Except Mine)

## Overview

A thesis on high-velocity AI coding: quality comes from architecture and deterministic verification that make bad paths hard or impossible, not from asking agents to be careful.

## Central claim

Scale agent output only after building a codebase “garden” with enforceable boundaries and strong verification. Prose rules are the weakest layer of control.

## Key concepts and mechanisms

- **Inverse pyramid:** deterministic architecture and verification first; rules, skills, and markdown guidance above them.
- **Codebase gardening:** remove legacy patterns and workarounds that agents would otherwise copy.
- **Architectural constraints:** use directories, dependency checks, type rules, and linting to remove nuance traps.
- **Artifact-based review:** review screenshots, videos, diagrams, and state machines—not only generated diffs.

## Evidence and examples

- The Grokbot team reportedly shipped 11,000 PRs/month across 227 contributors with a roughly 0.5% revert rate.
- A ban on general-product-code useEffect use removes a repeated misuse path.
- Runtime inspection, formal methods, and property-based UI testing broaden what agents can verify.

## Practical implications

When an agent repeatedly fails in the same way, make the correct path executable or enforced. Invest verification tokens where human review cannot scale.

## Limitations and open questions

Strong constraints can make a codebase less flexible if designed poorly. The approach assumes enough engineering investment to build and maintain high-signal checks.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

This is the original combined summary. The categorized editions cover separate aspects of the same talk.

- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Developer Guide]]
- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|AI Engineering]]

## Source

[Original source](https://www.youtube.com/watch?v=O_zcc6Xl12g)
