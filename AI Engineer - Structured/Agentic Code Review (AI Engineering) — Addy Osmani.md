---
title: Agentic Code Review (AI Engineering) — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/agentic-code-review/"
---
# Agentic Code Review (AI Engineering) — Addy Osmani

## Overview

Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the most leveraged skill in software right now. This half backs that with four independent 2026 datasets showing output up sharply while quality and reviewability fall, reframes what review is structurally *for* once an agent's reasoning is discarded before it reaches a human, and covers what this means for anyone running a team.

## Evidence and implications

- The source reviews observational datasets that associate more AI-assisted output with more churn, defects, and time spent reviewing. The samples motivate questions about capacity and quality without isolating a universal causal effect.
- Treat review as a system for preserving intent and reconstructing the reasoning behind a change. Keep behavior, decisions, and verification evidence available to an independent reviewer.
- Allocate human review to decisions that carry material trade-offs or large downstream effects. Evaluate AI reviewers for the failure types they catch and the noise they add.

## Topics covered

- 1. What the 2026 Data Actually Shows
- 2. What Review Is Actually For Now
- 3. Should We Just Let AI Review More of It? (The System-Design Question)
- 4. What This Means if You Run a Team
- 5. Closing Thesis

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

See the companion edition from the same source, [[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Developer Guide]].

## Source

[Original source](https://addyosmani.com/blog/agentic-code-review/)
