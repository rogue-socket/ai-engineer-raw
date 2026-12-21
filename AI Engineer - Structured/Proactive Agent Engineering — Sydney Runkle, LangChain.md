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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

**Source:** [Proactive Agent Engineering — Sydney Runkle, LangChain](https://www.youtube.com/watch?v=cjiIvQqN5eI), published by AI Engineer on 2026-11-30 (29m 31s).

**Extraction basis:** The publisher’s description and chapter timestamps, supplemented by Runkle’s [companion article](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents). Timestamps point to chapter starts. The examples below come from the companion article.

### High-Level Overview

Proactive agents work asynchronously toward ongoing goals. They can start when something changes or when a scheduled check is due. Runkle’s thesis is that human attention becomes the limiting resource as agents take on longer-running work. Memory helps the agent decide what matters, and the review interface helps the human respond quickly when judgment is needed. [1:18](https://youtu.be/cjiIvQqN5eI?t=78) · [6:18](https://youtu.be/cjiIvQqN5eI?t=378)

### 1. Trigger design and useful silence

- Triggers can come from an external event, a schedule set by the developer, or a follow-up the agent schedules. LangChain’s Robin reviews newly opened PRs, while its GTM agent can set up a daily brief after a user asks for one. [4:04](https://youtu.be/cjiIvQqN5eI?t=244) · [Companion article](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents)
- A trigger creates an opportunity to act. The decision to interrupt is separate. Runkle’s framework distinguishes useful action, useful silence, noise, and missed opportunities. Robin uses a decision model to judge when it can contribute to a Slack conversation. [13:53](https://youtu.be/cjiIvQqN5eI?t=833)

### 2. Memory inputs and maintenance

- Start with precedent, learn from edits and rejections, then observe what happened after an action. For an email assistant, sent messages can establish style, draft revisions can refine it, and replies can show which approaches work. [8:04](https://youtu.be/cjiIvQqN5eI?t=484)
- A scheduled consolidation job, or “dreaming,” reviews recent traces and updates memory. The maintenance questions are what matters, what has expired, and whether the new information should update an existing memory. Track whether people act on check-ins or approve drafts faster. [12:09](https://youtu.be/cjiIvQqN5eI?t=729) · [26:57](https://youtu.be/cjiIvQqN5eI?t=1617)

### 3. Review and earned autonomy

- Put the decision and relevant evidence together in a review surface people already use. Robin’s PR review request in Slack includes a short summary, the change size, and a way to claim the review. The GTM agent’s interface distinguishes conversations that need a response from those that can wait or need no response. [15:03](https://youtu.be/cjiIvQqN5eI?t=903) · [18:29](https://youtu.be/cjiIvQqN5eI?t=1109)
- Expand autonomy for specific actions as corrections become less frequent. Runkle’s example is moving from proposed meeting times to direct booking once the suggested times consistently match the user’s preferences. [16:58](https://youtu.be/cjiIvQqN5eI?t=1018)

### 4. Q&A pointers

- [19:59](https://youtu.be/cjiIvQqN5eI?t=1199) — how memory relates to skills and tools.
- [22:12](https://youtu.be/cjiIvQqN5eI?t=1332) — permissions and shared organizational memory.
- [24:43](https://youtu.be/cjiIvQqN5eI?t=1483) — updating stored memories.
- [26:57](https://youtu.be/cjiIvQqN5eI?t=1617) — salience, expiry, and memory representations.

### Practical implications

Start with one event and three possible outcomes: act, ask, or stay silent. Track useful interruptions and missed events alongside task outcomes. Keep the approval decision close to the evidence so reviewers can correct the agent efficiently. Treat memory as a changing record of preferences and outcomes, while keeping permission checks in the execution layer. These are design implications drawn from the sources rather than measured results from the talk.
