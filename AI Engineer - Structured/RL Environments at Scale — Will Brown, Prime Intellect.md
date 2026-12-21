---
title: "RL Environments at Scale"
category: AI Engineering
speaker: Will Brown
organization: Prime Intellect
source_type: YouTube talk
source_channel: AI Engineer
video_published: "2025-12-09"
duration: "18m 30s"
source_url: https://www.youtube.com/watch?v=_IzZWeuTx7I
tags:
  - ai-engineering
  - rl-environments
  - post-training
  - agent-evaluation
---
# RL Environments at Scale

## Overview

Brown presents the environment as a reusable interface between an agent and an experiment. Packaging the interaction and scoring together lets product engineers start with evaluation and carry the same task into model post-training.

## Key concepts and mechanisms

- **Harness, tasks, and rubric.** The harness defines tools and interactions, tasks define the work, and the rubric evaluates each attempt. Verifiers packages these pieces so an environment can be shared and run again.
- **Diagnostics and reward.** A rubric can log measurements with zero reward weight. In WikiSearch, this lets engineers measure how often the agent calls search tools without rewarding it for making more calls.
- **Training configuration.** Prime RL runs the environment with independently configured inference, rollout orchestration, and model updates. [WikiSearch example](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/examples/basic/wiki-search/README.md)

## Evidence and examples

Brown reports a rise from about 55% to 89% on WikiSearch after post-training Qwen3-4B. He compares the resulting score to GPT-4.1 and GPT-5 mini on that task. The larger INTELLECT-3 project exercised the same training stack. [12:43](https://youtu.be/_IzZWeuTx7I?t=763) · [INTELLECT-3 release](https://www.primeintellect.ai/blog/intellect-3)

## Practical implications

Version the tasks, tools, and rubric together so a prompt or model change can be measured against the same setup. Choose which observations should affect the reward and keep diagnostic measures available when inspecting rollouts.

## Evidence limits

The WikiSearch comparison is task-specific. The talk leaves the evaluation split, judge, and inference-budget controls unspecified. [AI Engineer transcript](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale)

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Stefano Fiorucci on engineering RL environments]] shows how to implement and test a Verifiers environment end to end.
- [[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Brendan Foody on RL environments]] shows how domain experts build realistic task worlds and calibrate verifiers.

## Source

[Original video](https://www.youtube.com/watch?v=_IzZWeuTx7I) · [AI Engineer transcript](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale) · [Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments) · [WikiSearch example](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/examples/basic/wiki-search/README.md)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/brown-rl-environments-scale-2025|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category** — AI Engineering

**Source** — [RL Environments at Scale](https://www.youtube.com/watch?v=_IzZWeuTx7I), presented by Will Brown (Prime Intellect) at AI Engineer Code 2025. AI Engineer published the recording on 2025-12-09 (18m 30s).

**Extraction basis** — [AI Engineer’s talk page and transcript](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale), [Prime Intellect’s Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments), and the [companion WikiSearch example](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/examples/basic/wiki-search/README.md).

### 1. Reuse the environment across evaluation and training

Brown defines an environment by what the agent can do through its harness, the tasks it receives, and how its attempts are scored. Run it to compare models or prompts, collect successful attempts for supervised fine-tuning or distillation, or use scores as reinforcement learning rewards. [04:23](https://youtu.be/_IzZWeuTx7I?t=263)

### 2. Package experiments so others can run them

Brown’s main scaling question is how more engineers can participate in model research. Verifiers supplies reusable environment classes, and the Environments Hub lets contributors publish installable tasks. A team can start with a narrow evaluation and reuse the package when it is ready to train. [08:04](https://youtu.be/_IzZWeuTx7I?t=484) · [Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments)

### 3. WikiSearch provides a concrete example

WikiSearch asks an agent to answer questions with Wikipedia tools. Its rubric can record tool-call counts without weighting them in the training reward. Brown reports Qwen3-4B moving from about 55% to 89% after reinforcement learning on this task. Prime RL keeps training configuration separate from the environment definition. [11:14](https://youtu.be/_IzZWeuTx7I?t=674) · [12:43](https://youtu.be/_IzZWeuTx7I?t=763)

### 4. Test the same stack at larger scale

Brown describes INTELLECT-3 as a larger test of Prime RL across supervised fine-tuning and reinforcement learning. Prime Intellect later published the training details. [14:14](https://youtu.be/_IzZWeuTx7I?t=854) · [INTELLECT-3 release](https://www.primeintellect.ai/blog/intellect-3)
