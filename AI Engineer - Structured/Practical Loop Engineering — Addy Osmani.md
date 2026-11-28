---
title: Practical Loop Engineering — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/practical-loop-engineering/"
---
# Practical Loop Engineering — Addy Osmani

## Overview

Osmani runs 5–10 agents in parallel daily, fully delegating tasks with clear stopping conditions while watching more closely over anything sensitive. He grounds this in **loop engineering**—"an autonomous, self-correcting feedback cycle where an AI agent repeatedly acts, tests its results and adjusts its approach until a specific goal is met"—and walks through Claude Code's two core primitives (`/goal` and `/loop`), how the Claude Code team frames four tiers of loops, and his own daily workflow triaging an 80,000-star open-source repo's PR/issue volume with them.

## Evidence and implications

- The source contrasts completion against a specified outcome with recurring checks on a schedule. In its Claude Code example, `/goal` is used for the former and `/loop` for the latter.
- Delegate tasks with observable stopping conditions and limited effects. Watch sensitive or subjective work more closely.
- An evaluator can check explicit transcript criteria without assessing overall output quality. Use artifacts and human judgment when the task depends on quality beyond those criteria.

## Topics covered

- 1. From Hand-Rolled Bash Loops to Built-In Primitives
- 2. The Claude Code Team's Four Loop Tiers
- 3. Goal vs. Loop in Practice
- 4. What Gets Delegated, and What Gets Watched
- 5. His Daily Workflow: Triaging an 80,000-Star Repo
- 6. Where Loop Engineering Doesn't Fit
- 7. Practical Fine Print

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]

## Source

[Original source](https://addyosmani.com/blog/practical-loop-engineering/)
