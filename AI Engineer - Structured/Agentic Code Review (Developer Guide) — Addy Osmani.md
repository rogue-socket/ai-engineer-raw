---
title: Agentic Code Review (Developer Guide) — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/agentic-code-review/"
---
# Agentic Code Review (Developer Guide) — Addy Osmani

## Overview

Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the single most leveraged skill in software today. This half distills that into what to actually do day to day: matching review depth to blast radius, picking and combining AI review tools, and a concrete tactical checklist for keeping review sustainable as agent PR volume grows.

## Evidence and implications

- Scale review depth to blast radius. A small reversible change can use narrow checks, while fragile interfaces or user-impacting behavior warrant independent scrutiny.
- Ask different reviewers to look for different failure types and demand corroboration for high-cost findings. Preserve design intent, tests, and behavior evidence in the handoff.
- Review a change as an owner who may need to maintain it. Keep the diff small enough to understand and treat suggested fixes as candidates to verify.

## Topics covered

- 1. Everyone Is Solving a Different Problem
- 2. The Tools Are Good, But Heterogeneity Is the Point
- 3. Should You Let AI Review More of It?
- 4. What to Actually Do (the Tactical Checklist)

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

See the companion edition from the same source, [[AI Engineer - Structured/Agentic Code Review (AI Engineering) — Addy Osmani|AI Engineering]].

## Source

[Original source](https://addyosmani.com/blog/agentic-code-review/)
