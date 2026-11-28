---
title: All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g"
---
# All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI

## Overview

Lauren Tan ("Potato"), an engineer on **Grokbot** at **SpaceXSI**, explains how her team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)]. This half covers the specific codebase architecture and verification infrastructure that makes that possible.

## Evidence and implications

- Tan describes deterministic codebase boundaries, static checks, and fast runtime feedback as the foundation for scaling output. Keep the codebase legible because later agent work will copy its prevailing patterns.
- Use evidence appropriate to the failure mode, including UI artifacts, property-based checks, or formal models for difficult state transitions.
- The talk reports high PR volume and a low revert rate in one team. Treat the figures as context for its engineering practices rather than a general productivity benchmark.

## Topics covered

- 1. Engineering Setups & Codebase Architecture ("Gardening")
- 2. Harnesses, Scaffolding & Verification Loops

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the companion edition from the same source, [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Developer Guide]].

See also the earlier [[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|combined summary]].

## Source

[Original source](https://www.youtube.com/watch?v=O_zcc6Xl12g)
