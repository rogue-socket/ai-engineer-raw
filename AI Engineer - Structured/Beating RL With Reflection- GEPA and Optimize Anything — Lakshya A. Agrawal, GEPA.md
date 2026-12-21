---
title: "Beating RL With Reflection: GEPA and Optimize Anything"
category: AI Engineering
speaker: Lakshya A. Agrawal
organization: GEPA
source_type: YouTube talk
source_channel: AI Engineer
video_published: "2026-09-26"
duration: "21m 28s"
source_url: https://www.youtube.com/watch?v=OA-Mc60Rboo
tags:
  - ai-engineering
  - prompt-optimization
  - agent-evaluation
  - agent-skills
  - gepa
---
# Beating RL With Reflection: GEPA and Optimize Anything

## Overview

Agrawal presents GEPA as a way to improve behavior by editing a prompt or other text-defined artifact. An evaluator scores each attempt, and a reflection model uses diagnostic feedback to propose changes. The resulting candidates can be compared with the underlying model held fixed.

## Key concepts and mechanisms

- **Reflection.** Give the proposer enough information to explain a specific failure. Useful inputs include tool results, evaluator feedback, and which stage produced the wrong output. [03:00](https://youtu.be/OA-Mc60Rboo?t=180)
- **Pareto selection.** Preserve candidates that excel on individual examples or objectives. These alternatives give the search ways to improve even when the candidate with the best average stalls. [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)
- **Optimization modes.** Search for one artifact, share information across related optimization tasks, or learn an artifact that will be evaluated on held-out examples. [Optimize Anything paper](https://arxiv.org/abs/2605.19633)
- **Production feedback.** Annotations on real traces can help tune an LLM judge. Compare that judge with independent human judgments before letting its scores drive agent changes. [19:10](https://youtu.be/OA-Mc60Rboo?t=1150)

## Evidence and examples

| Experiment | Reported result |
| --- | --- |
| GEPA versus GRPO across six tasks | GEPA averaged 6 percentage points higher and used up to 35× fewer rollouts. [ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) |
| ARC-AGI v1 public test with Gemini 3 Flash | Evolving the harness raised accuracy from 32.5% to 89.5%, with roughly twice the per-task cost in the authors’ comparison. [ARC-AGI experiment](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/#3-agent-architecture-discovery) |
| Bleve repository tasks with GPT-5 mini | A learned skill raised Mini-SWE-Agent’s resolution rate from 24% to 93% on the test tasks. [Skill-learning study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/) |

## Practical implications

Start with a baseline artifact and an evaluator that returns both a score and useful failure details. Keep the final test set out of candidate selection. Compare task success alongside rollout count, total compute or cost, and any added inference work.

## Evidence limits

The three-example versus 25,000-rollout comparison in the talk is a specific illustration. The paper’s six-task comparison gives the broader reported evidence. Rollout counts and total compute measure different things, and generalization depends on the evaluated task and model. [04:50](https://youtu.be/OA-Mc60Rboo?t=290) · [ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Daniel Han on GRPO]] explains how scalar rewards become group-relative training signals.
- [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Will Brown on modern post-training]] explains how reusable task suites can support evaluation and weight updates.
- [[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Addy Osmani’s agent skills architecture]] separates structural checks from behavioral evaluation of skills.

## Source

[Original video](https://www.youtube.com/watch?v=OA-Mc60Rboo) · [Conference transcript](https://ai.engineer/talks/OA-Mc60Rboo-beating-rl-reflection-gepa-optimize-anything) · [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) · [Optimize Anything paper](https://arxiv.org/abs/2605.19633) · [GEPA repository](https://github.com/gepa-ai/gepa)


## Algorithm details from the paper

Algorithm 1 selects a parent from the scored candidate pool and a prompt module to revise. It runs the parent on a feedback minibatch, records the traces, and uses reflection to propose a child with the revised module. It scores the parent and child on that same minibatch. An improved child enters the pool and receives scores on the Pareto set. The search repeats within an evaluation budget and returns the candidate with the highest average score on the Pareto set. [GEPA paper, Algorithm 1](https://arxiv.org/html/2507.19457#S3)

<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — AI Engineering

**Source** — [Beating RL With Reflection: GEPA and Optimize Anything](https://www.youtube.com/watch?v=OA-Mc60Rboo), presented by Lakshya A. Agrawal at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-09-26 (21m 28s).

**Extraction basis** — [Conference transcript](https://ai.engineer/talks/OA-Mc60Rboo-beating-rl-reflection-gepa-optimize-anything), the [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html), the [Optimize Anything paper](https://arxiv.org/abs/2605.19633), and the [repository-skill study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/).

### 1. Use the trace to revise a prompt

Agrawal argues that a rollout’s intermediate outputs, tool responses, and errors contain clues that a scalar score alone cannot convey. GEPA asks a model to read that diagnostic feedback and propose a targeted prompt edit. In the talk’s comparison, one reflection round using three examples yielded twice the gain shown for GRPO after 25,000 rollouts. [03:00](https://youtu.be/OA-Mc60Rboo?t=180) · [04:50](https://youtu.be/OA-Mc60Rboo?t=290)

### 2. Preserve candidates with different strengths

After evaluating candidate prompts, GEPA keeps alternatives that lead on particular examples. A candidate can contribute an improvement even when its average score trails the leader. Reflection can build on those alternatives instead of repeatedly revising the same prompt. [08:25](https://youtu.be/OA-Mc60Rboo?t=505) · [09:00](https://youtu.be/OA-Mc60Rboo?t=540) · [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

### 3. Apply the loop to text-defined artifacts

Optimize Anything runs an evaluator on an editable artifact, such as a prompt, skill, or program. The evaluator returns a score and can provide diagnostic information such as test failures. The score steers selection and the diagnostics guide edits. Agrawal distinguishes improving one artifact, searching across related tasks, and learning an artifact for new examples. [10:35](https://youtu.be/OA-Mc60Rboo?t=635) · [16:40](https://youtu.be/OA-Mc60Rboo?t=1000) · [Optimize Anything paper](https://arxiv.org/abs/2605.19633)

### 4. Search over harnesses, skills, and evaluators

An evolved Gemini 3 Flash harness reached 89.5% on ARC-AGI v1 public test tasks, up from 32.5%. In a different experiment, a learned repository skill raised Mini-SWE-Agent with GPT-5 mini from 24% to 93% on Bleve tasks. For subjective tasks, Agrawal proposes tuning a judge prompt from human-annotated production traces, then using that judge to compare agent candidates. [13:35](https://youtu.be/OA-Mc60Rboo?t=815) · [15:10](https://youtu.be/OA-Mc60Rboo?t=910) · [19:10](https://youtu.be/OA-Mc60Rboo?t=1150) · [ARC-AGI experiment](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/#3-agent-architecture-discovery) · [Skill-learning study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/)

### 5. Combine prompt changes with weight updates

Agrawal closes by describing a research direction that uses reflective prompt and harness updates alongside slower changes to model weights for continual learning. [19:55](https://youtu.be/OA-Mc60Rboo?t=1195)
