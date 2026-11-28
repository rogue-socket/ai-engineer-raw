---
title: "Pocock vs Pstack vs Osmani: Which Skill Pack Wins?"
category: Developer Guide
speaker: Rob Shocks
organization: Switch Dimension
source_type: YouTube talk
source_channel: Rob Shocks - Switch Dimension
video_published: 2026-10-07
duration: 12m 54s
tags:
  - ai-engineering
  - skills
  - verification
  - risk-management
source_url: "https://www.youtube.com/watch?v=sU9MW8Ycq2M"
---
# Pocock vs Pstack vs Osmani: Which Skill Pack Wins?

## Overview

A comparison of three agent-skill philosophies: alignment-first design, verification-first investigation, and full-lifecycle process guardrails.

## Central claim

There is no universally best skill pack. The right level of ceremony depends on task risk, ambiguity, reversibility, and the evidence required before shipping.

## Key concepts and mechanisms

- **Alignment-first:** interrogate assumptions, form a shared design concept, then build thin vertical slices.
- **Proof-first:** investigate and verify in multiple modalities; a passing build is not sufficient evidence.
- **Lifecycle-first:** define, plan, build, verify, review, and ship with specialized reviewer roles.
- **Doubt-driven development:** use fresh context to challenge non-trivial claims and resist rationalized shortcuts.
- **Risk-scaled rigor:** avoid loading every skill or review stage for trivial work.

## Evidence and examples

- Osmani’s approach includes anti-rationalization tables and distinct review personas.
- Multi-agent isolation must cover infrastructure and data dependencies, not only Git branches.
- Each pack encodes established engineering principles such as vertical slices, tests, and understanding before deletion.

## Practical implications

Borrow mechanisms rather than adopting a pack wholesale. Match prompts, skills, reviews, and isolation to the consequence of being wrong.

## Limitations and open questions

The comparison is interpretive and the packs evolve rapidly. Local task outcomes and context costs should decide what remains in a team’s harness.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]

## Source

[Original source](https://www.youtube.com/watch?v=sU9MW8Ycq2M)
