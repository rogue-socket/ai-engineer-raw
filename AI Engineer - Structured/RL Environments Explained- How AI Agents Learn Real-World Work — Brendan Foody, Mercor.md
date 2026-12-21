---
title: "RL Environments Explained: How AI Agents Learn Real-World Work"
category: AI Engineering
speaker: Brendan Foody
organization: Mercor
source_type: YouTube talk
source_channel: Sequoia Capital
video_published: "2026-08-12"
duration: "about 26m"
source_url: https://www.youtube.com/watch?v=a00xIn5kwhM
tags:
  - ai-engineering
  - rl-environments
  - post-training
  - agent-evaluation
---
# RL Environments Explained: How AI Agents Learn Real-World Work

## Overview

Foody describes how Mercor builds simulated work for agent evaluation and reinforcement learning. The environment supplies realistic context and tools, while expert-authored grading criteria turn the agent’s work into a score usable during post-training.

## Key concepts and mechanisms

- **World, apps, and task.** The world holds the project data, the apps govern the actions available to the agent, and the task couples a request with a verifier.
- **Verifier calibration.** Score several attempts at the same task and compare the rubric’s judgments with expert review. Realistic work context and reliable scoring are separate design checks.
- **Base-model fit.** Foody uses the gap between pass@1 and pass@16 as a heuristic. A model that occasionally succeeds across repeated attempts gives training successful trajectories to learn from. [23:51](https://youtu.be/a00xIn5kwhM?t=1431)

## Evidence and examples

- The legal environment uses an expert-designed data room inside a Google Workspace replica and asks the agent to estimate liability from the case materials. [07:01](https://youtu.be/a00xIn5kwhM?t=421)
- On APEX-Agents corporate law, post-training lifted reported pass@1 from 4.7% to 26.6% for a GLM-4.7 derivative. The post-trained model used about four times as many tokens per run. [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)

## Practical implications

Test realism and verifier quality independently. Sample completed attempts and examine disagreements with expert reviewers before using the same scoring rules as a training reward.

## Evidence limits

The performance figures describe one provider-reported run on a benchmark subset. Foody’s suggestions about very long projects and simulated coworkers are forecasts.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original video](https://www.youtube.com/watch?v=a00xIn5kwhM) · [Sequoia’s transcript](https://sequoiacap.com/podcast/how-rl-environments-are-built-and-why-they-re-your-ai-moat) · [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — AI Engineering

**Source** — [RL Environments Explained: How AI Agents Learn Real-World Work](https://www.youtube.com/watch?v=a00xIn5kwhM), presented by Brendan Foody (Mercor) at Sequoia Capital’s Own Your Intelligence event, published 2026-08-12 (about 26 minutes).

**Extraction basis** — [Sequoia’s transcript](https://sequoiacap.com/podcast/how-rl-environments-are-built-and-why-they-re-your-ai-moat), a [timestamped transcript](https://www.usetranscribe.io/yt/a00xIn5kwhM/rl-environments-explained) for video seek points, and [Mercor’s write-up of Applied Compute’s benchmark run](https://www.mercor.com/blog/scaling-data-apex-agents/).

### 1. What the agent trains on

Foody divides a reinforcement learning environment into three pieces. The world supplies the initial state through project artifacts such as emails, spreadsheets, and documents. The apps expose actions through realistic software replicas. Each task pairs an instruction with a verifier that scores the result. The score can measure performance in an evaluation or serve as a reward during post-training. [03:09](https://youtu.be/a00xIn5kwhM?t=189)

### 2. How Mercor checks the verifier

In the legal example, lawyers design a project scenario and outline its data room. Models help populate it, and the agent works through the resulting files in a Google Workspace replica. Mercor samples runs and reviews whether rubric scores agree with expert judgment across legitimate approaches and common errors. [07:01](https://youtu.be/a00xIn5kwhM?t=421) · [14:33](https://youtu.be/a00xIn5kwhM?t=873)

### 3. What changed in post-training

Foody reports about 1,800 training tasks and roughly $500,000 in compute for the GLM-4.7 example. Its corporate-law pass@1 rose from 4.7% to 26.6%. Mercor’s write-up identifies Applied Compute: Small as the post-trained model and reports about four times the tokens per run versus the base model. [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)

### 4. What Foody expects next

Foody expects training tasks to cover longer projects and to include simulated coworkers, giving agents practice with collaboration and handoffs. [19:42](https://youtu.be/a00xIn5kwhM?t=1182)
