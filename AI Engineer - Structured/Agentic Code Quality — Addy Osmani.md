---
title: Agentic Code Quality — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/agentic-code-quality/"
---
# Agentic Code Quality — Addy Osmani

## Overview

Osmani's central claim: traditional code review (a human reading every line) doesn't scale once agents generate hundreds of thousands or millions of changes a day—so **software quality now depends on the constraints you set around your agents**, not on reading their output. He frames quality as a system of **quality gates** (tests, mutation testing, complexity metrics, linting/architecture rules, security scans) that act as **back-pressure** throughout the pipeline, not just a single review gate at the end, and works through the trade-offs involved in scaling that verification as agent throughput grows.

## Evidence and implications

- Spread quality gates across the workflow. Fast tests and lint give agents immediate feedback, acceptance checks verify behavior, and deployment gates cover higher-impact changes.
- Measure quality along several axes, including maintainability, security, performance, and comprehensibility. Mutation tests can expose gaps in a suite that passes.
- When generation exceeds verification capacity, increase checking capacity or reduce the arrival rate. Changes to the quality bar should be explicit and matched to the consequences of failure.

## Topics covered

- 1. Why Constraints Replace Line-by-Line Review
- 2. What the Constraint Model Leaves Out: Autonomy and Trust
- 3. Where Human Attention Should Actually Go
- 4. Back-Pressure Throughout the Loop, Not Just at the End
- 5. Deliberately Choosing Where to Apply Pressure

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

## Source

[Original source](https://addyosmani.com/blog/agentic-code-quality/)
