---
title: "7 Agent Orchestration Patterns Backed by Research"
category: Developer Guide
speaker: YK Sugi
organization: CS Dojo
source_type: YouTube talk
source_channel: CS Dojo
video_published: "2026-11-30"
duration: "14m 26s"
source_url: https://www.youtube.com/watch?v=IA6tr2Vq-3s
tags:
  - developer-guide
  - multi-agent-orchestration
  - agent-evaluation
  - code-review
---
# 7 Agent Orchestration Patterns Backed by Research

## Overview

Sugi offers seven practical patterns for agent-assisted coding. The choice depends on whether work can be split safely, whether outputs can be scored automatically, and how costly coordination is for the task.

## Pattern selection

| Situation | Pattern |
| --- | --- |
| A change needs an independent check against requirements | Builder and verifier |
| Several changes have separate dependencies and file ownership | Parallel lanes |
| Multiple solutions can be compared with the same tests or score | Best of N |
| Architecture or design calls for qualitative judgment | Council of models |
| Reviewers need to inspect different failure modes in the same artifact | Specialist reviewers |
| A coordinator may lose constraints during a handoff | Pass the original instruction verbatim |
| A substantial change needs design, implementation, and review | Combine the council, builder and verifier, and specialist reviewers |

## Evidence and limits

- In a controlled study across 180 configurations, multi-agent coordination helped some decomposable tasks and hurt performance on the sequential planning benchmark. [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)
- Repeated sampling increased coverage on SWE-bench Lite. An actual best-of-N workflow needs a selector that can identify a passing candidate and a budget for running the attempts. [Large Language Monkeys](https://arxiv.org/abs/2407.21787)
- The C++ simulation illustrates the combined workflow. Sugi describes it as an engineering experiment and cites studies of individual components. The verbatim handoff is a practical technique from his own setup. [10:15](https://youtu.be/IA6tr2Vq-3s?t=615) · [11:03](https://youtu.be/IA6tr2Vq-3s?t=663) · [12:13](https://youtu.be/IA6tr2Vq-3s?t=733)

## Practical implications

Use one agent as a baseline. When adding parallelism, assign disjoint work or isolate competing attempts, and reserve an integration check. Compare the result with the baseline on task success, elapsed time, and total cost including review and retries.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Girish Konda on subagents as a distributed system]] examines handoffs, fan-out, and explicit outcomes.
- [[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Addy Osmani on agentic code review]] covers verification and human review of agent-generated code.

## Source

[Original video](https://www.youtube.com/watch?v=IA6tr2Vq-3s) · [Timestamped transcript](https://www.usetranscribe.io/yt/IA6tr2Vq-3s/agent-orchestration) · [Google codelab](https://codelabs.developers.google.com/agent-orchestration-patterns-antigravity)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — Developer Guide

**Source** — [7 Agent Orchestration Patterns Backed by Research](https://www.youtube.com/watch?v=IA6tr2Vq-3s), presented by YK Sugi and published by CS Dojo on 2026-11-30 (14m 26s).

**Extraction basis** — [Timestamped video transcript](https://www.usetranscribe.io/yt/IA6tr2Vq-3s/agent-orchestration), [Google’s companion codelab](https://codelabs.developers.google.com/agent-orchestration-patterns-antigravity), and the cited [agent-scaling study](https://arxiv.org/abs/2512.08296) and [repeated-sampling study](https://arxiv.org/abs/2407.21787).

### Seven orchestration patterns

1. **Builder and verifier.** Have one agent implement the change and a fresh, read-only agent check it against the requirements. [01:44](https://youtu.be/IA6tr2Vq-3s?t=104)
2. **Parallel lanes.** Give agents independent changes with separate file ownership. Bring the changes together and verify integration once the lanes finish. [02:32](https://youtu.be/IA6tr2Vq-3s?t=152)
3. **Best of N.** Generate independent implementations of the same task. Use tests or a repeatable score to choose among them. [03:45](https://youtu.be/IA6tr2Vq-3s?t=225)
4. **Council of models.** For design decisions with subjective trade-offs, collect independent proposals, compare them with the model labels hidden, and synthesize promising ideas. [05:06](https://youtu.be/IA6tr2Vq-3s?t=306)
5. **Specialist reviewers.** Assign independent read-only reviews of distinct concerns, then consolidate their findings. [06:57](https://youtu.be/IA6tr2Vq-3s?t=417)
6. **Pass instructions verbatim.** Include the original request when the coordinator hands off a task so the worker can see the user’s precise constraints. [10:15](https://youtu.be/IA6tr2Vq-3s?t=615)
7. **Super team loop.** Use a council for the design, a builder and verifier for implementation, and specialist reviewers for the result. Repeat the relevant stages to address findings. [11:03](https://youtu.be/IA6tr2Vq-3s?t=663)

### Coordination cost

Start with one thread for simple or tightly sequenced work. Every handoff can add delay, repeated context, and opportunities to lose intent. Sugi demonstrates the combined loop with a C++ physics, light, and sound project. The demo illustrates the workflow and has no reported control run. [08:42](https://youtu.be/IA6tr2Vq-3s?t=522) · [09:20](https://youtu.be/IA6tr2Vq-3s?t=560) · [12:13](https://youtu.be/IA6tr2Vq-3s?t=733)
