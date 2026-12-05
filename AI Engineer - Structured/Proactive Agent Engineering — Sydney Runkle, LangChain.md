---
title: "Proactive Agent Engineering"
category: AI Engineering
speaker: Sydney Runkle
organization: LangChain
source_type: YouTube talk
source_channel: AI Engineer
video_published: "2026-11-30"
duration: "29m 31s"
source_url: https://www.youtube.com/watch?v=cjiIvQqN5eI
tags:
  - ai-engineering
  - proactive-agents
  - agent-memory
---
# Proactive Agent Engineering

## Overview

Runkle describes agents that wake independently and pursue an ongoing goal across runs. As their ability to act increases, the quality of their interruptions and the speed of human review become constraints on useful autonomy.

## Key concepts and mechanisms

- Separate the event that wakes an agent from the decision to act or notify. Incoming events, operator schedules, and follow-ups scheduled by the agent can all trigger a run.
- Seed memory from existing context, update it from feedback, and observe what happens after an action. A scheduled consolidation job can merge repeats, revisit importance, and expire stale context.
- Design review requests that put a decision next to the evidence. Increase autonomy for individual actions as the agent demonstrates that it applies preferences reliably.

## Evidence and examples

- LangChain describes Robin starting PR reviews on new PRs and giving reviewers a compact Slack handoff with a summary and a way to take ownership.
- Its GTM agent illustrates user-requested recurring briefs and a review surface that distinguishes conversations needing attention from those that can wait.

## Practical implications

Track useful interruptions and missed opportunities alongside task outcomes. A run can finish successfully without creating a notification. Permission and approval checks belong in the execution layer.

## Evidence limits

The publisher’s chapter markers locate the topics. The named product examples come from Runkle’s companion article. The full captions were unavailable.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Memory and Knowledge Consolidation|Agent Memory and Knowledge Consolidation]]

## Source

[Original source](https://www.youtube.com/watch?v=cjiIvQqN5eI) · [Runkle’s companion article](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents) · [Event triggers, 4:04](https://youtu.be/cjiIvQqN5eI?t=244) · [Memory, 8:04](https://youtu.be/cjiIvQqN5eI?t=484) · [Review, 15:03](https://youtu.be/cjiIvQqN5eI?t=903)
