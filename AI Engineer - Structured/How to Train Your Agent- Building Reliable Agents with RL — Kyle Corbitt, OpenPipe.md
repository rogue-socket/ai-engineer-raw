---
title: "How to Train Your Agent: Building Reliable Agents with RL"
category: AI Engineering
speaker: Kyle Corbitt
organization: OpenPipe
source_type: YouTube talk
source_channel: AI Engineer
video_published: "2025-07-19"
duration: "19m 48s"
source_url: https://www.youtube.com/watch?v=gEDl9C8s_-4
tags:
  - ai-engineering
  - rl-environments
  - post-training
  - agent-evaluation
---
# How to Train Your Agent: Building Reliable Agents with RL

## Overview

Corbitt uses OpenPipe’s email research agent to show how a prompted prototype can become a post-training environment. The workflow couples a stable search harness with realistic inboxes and an answer judge, then measures the resulting policy against a strong prompted baseline.

## Key concepts and mechanisms

- **Baseline before training.** Test the search harness with prompted models and record accuracy, latency, and inference cost. This gives post-training a target and surfaces tool failures early.
- **Evidence-first task generation.** Start with messages containing relevant facts, then generate plausible questions with reference answers and source messages. A calibrated judge can score answers expressed in different words.
- **Reward design.** Make correctness the primary objective. Use smaller incentives for efficient tool use and distinguish an incorrect answer from an explicit admission that the evidence is insufficient. [13:13](https://youtu.be/gEDl9C8s_-4?t=793)

## Evidence and examples

Corbitt reports 96% accuracy for GRPO-trained Qwen2.5-14B and 90% for prompted o3 on the ART·E email task. He attributes improved response time to the smaller model and fewer search turns. [04:34](https://youtu.be/gEDl9C8s_-4?t=274) · [05:18](https://youtu.be/gEDl9C8s_-4?t=318)

## Practical implications

Inspect trajectories when reward jumps unexpectedly. Check whether the underlying task succeeded, which tool calls the agent used, and whether the answer follows from retrieved evidence before trusting the aggregate score. [18:37](https://youtu.be/gEDl9C8s_-4?t=1117)

## Evidence limits

The figures come from OpenPipe’s evaluation of synthetic questions over historical Enron inboxes. The video description gives a separate 74% versus 94% comparison using o4-mini as the baseline and provides less detail about the setup. [Original video](https://www.youtube.com/watch?v=gEDl9C8s_-4) · [Project repository](https://github.com/OpenPipe/email-deep-research)

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Will Brown on RL environments at scale]] describes another search environment and separates diagnostic measurements from reward.
- [[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Stefano Fiorucci on engineering RL environments]] uses rollout inspection to uncover behavior that a high score can hide.

## Source

[Original video](https://www.youtube.com/watch?v=gEDl9C8s_-4) · [Timestamped transcript](https://lawwu.github.io/transcripts/gEDl9C8s_-4.html) · [ART·E repository](https://github.com/OpenPipe/email-deep-research) · [Model card](https://huggingface.co/OpenPipe/art-e-008)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — AI Engineering

**Source** — [How to Train Your Agent: Building Reliable Agents with RL](https://www.youtube.com/watch?v=gEDl9C8s_-4), presented by Kyle Corbitt (OpenPipe) at AI Engineer World’s Fair 2025. AI Engineer published the recording on 2025-07-19 (19m 48s).

**Extraction basis** — [Timestamped talk transcript](https://lawwu.github.io/transcripts/gEDl9C8s_-4.html), [OpenPipe’s ART·E repository](https://github.com/OpenPipe/email-deep-research), and the [released model card](https://huggingface.co/OpenPipe/art-e-008).

### 1. Establish a prompted baseline

ART·E answers questions by searching an inbox and reading messages. Corbitt starts with prompted general-purpose models to check the harness, catch tool failures, and measure the accuracy and cost that post-training would have to beat. [02:19](https://youtu.be/gEDl9C8s_-4?t=139)

### 2. Generate questions from known evidence

OpenPipe used public Enron inboxes. A model proposed questions, reference answers, and the supporting emails. A filtering pass removed implausible questions. A calibrated model judge compared agent answers with the references after each search attempt. [10:51](https://youtu.be/gEDl9C8s_-4?t=651) · [Project repository](https://github.com/OpenPipe/email-deep-research)

### 3. Reward accuracy, then efficiency and abstention

ART·E used group relative policy optimization (GRPO) to train Qwen2.5-14B. The main reward was answer correctness, with smaller incentives for fewer search turns and for admitting uncertainty instead of giving a wrong answer. Corbitt reports 96% accuracy versus 90% for prompted o3 on this evaluation. He also reports about $80 in GPU time and about a week of experienced engineering work for the project. [04:34](https://youtu.be/gEDl9C8s_-4?t=274) · [07:17](https://youtu.be/gEDl9C8s_-4?t=437) · [13:13](https://youtu.be/gEDl9C8s_-4?t=793)

### 4. Inspect surprising changes in reward

Corbitt illustrates how a rising reward curve can hide behavior that fails the task. Examining the actual rollouts lets the team identify missing constraints and repair the scoring rule. [15:25](https://youtu.be/gEDl9C8s_-4?t=925)
