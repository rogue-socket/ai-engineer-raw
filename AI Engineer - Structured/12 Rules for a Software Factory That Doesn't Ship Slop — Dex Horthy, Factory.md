---
title: 12 Rules for a Software Factory That Doesn't Ship Slop
category: AI Engineering
speaker: Dex Horthy
organization: Factory
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-23
duration: 20m 24s
tags:
  - ai-engineering
  - software-factory
  - verification
source_url: "https://www.youtube.com/watch?v=-NFMsM2y0Vk"
---
# 12 Rules for a Software Factory That Doesn't Ship Slop

## Overview

A perspective on maintaining code quality and human understanding as agents increase software production, emphasizing feedback, proportional planning, and accountable review.

## Central claim

Scale the pressure to start work together with fast verification and sufficient human judgment; otherwise generated code and review costs accumulate.

## Key concepts and mechanisms

- **Forward pressure** starts work from requests or incidents; **back pressure** supplies tests, reviews, linters, and other feedback before human review.
- Calibrate planning to expected pain: likelihood of change and difficulty of changing later.
- Use visual artifacts and real application verification to align on behavior.
- Keep experimental work gated and preserve the context behind decisions.

## Evidence and examples

- The talk cites SlopCodeBench to illustrate deterioration on evolving codebases and the tendency to optimize for immediate tests.
- Candidate incident fixes, feature flags, visual mockups, and repository-specific checks illustrate the approach.
- Generated output can be cheaper to produce than to understand and review.

## Practical implications

Match verification and planning to risk; invest in maintainable architecture and reviewer capacity as throughput increases.

## Limitations and open questions

Benchmark results and proposed rules are reported by the source; passing checks alone cannot establish long-term maintainability or user value.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

## Source

[Original source](https://www.youtube.com/watch?v=-NFMsM2y0Vk)
