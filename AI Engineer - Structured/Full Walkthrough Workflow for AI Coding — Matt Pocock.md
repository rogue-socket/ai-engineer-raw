---
title: "Full Walkthrough: Workflow for AI Coding"
category: Developer Guide
speaker: Matt Pocock
organization: Independent
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-04-24
duration: 1h 36m 30s
tags:
  - ai-engineering
  - coding-workflow
  - context-management
  - agent-harnesses
source_url: "https://www.youtube.com/watch?v=-QFHIoCo-Ko"
---
# Full Walkthrough: Workflow for AI Coding

## Overview

A full AI-coding workflow built around context hygiene, interactive alignment, vertical slices, isolated agent loops, feedback-rich architecture, and human QA.

## Central claim

AI coding does not replace software-engineering fundamentals. It amplifies the value of task sizing, clear design concepts, feedback loops, modularity, and deliberate human review.

## Key concepts and mechanisms

- **Context lifecycle:** remain in the “smart zone”; clear stale context instead of accumulating summary sediment.
- **Alignment before implementation:** use a grilling interview to surface assumptions, then capture a concise PRD.
- **Vertical slices:** create independently executable end-to-end issues instead of horizontal implementation layers.
- **Push vs. pull context:** discover skills on demand for implementation; inject critical standards directly into reviewers.
- **Day shift / night shift:** humans align and assess; agents execute isolated AFK loops with review and merge controls.

## Evidence and examples

- Explorer sub-agents isolate repository discovery and return a distilled summary.
- Sand Castle combines Docker sandboxes, Git worktrees, model routing, fresh-context review, and merge repair.
- Deep modules make interfaces easier to reason about and delegate than a fragmented file structure.

## Practical implications

Validate one run before automation, preserve a human mental model of the design, and structure work as small end-to-end increments with fast test signals.

## Limitations and open questions

The suggested context threshold and preference for clearing over compaction are workflow heuristics. Teams should test them against their models, tools, and continuity requirements.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]

## Source

[Original source](https://www.youtube.com/watch?v=-QFHIoCo-Ko)
