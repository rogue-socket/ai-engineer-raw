---
title: Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya
  Ahuja, Sebastian Zuba, DoorDash
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/"
---
# Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash

## Overview

DoorDash compares **Self-Distillation** (an on-policy distillation method, OPSD and variants) against **GRPO** (reward-based reinforcement learning) as two ways to teach a production model (Nemotron Nano 9B) new skills sequentially—tool-use, then science, then logic puzzles (Knights & Knaves)—while measuring how much each method degrades the model's existing capabilities across 20 benchmarks spanning five themes (instruction following, code, math, logic, knowledge). The headline finding: GRPO learns comparably or better on new tasks and barely forgets anything, while Self-Distillation learns the new skills but suffers severe, compounding forgetting and shows concrete signs of "reasoning collapse."

## Evidence and implications

- DoorDash compares sequential self-distillation and reward-based GRPO on a production-size model while measuring both new-task learning and retention.
- In its experiment, GRPO retained more previous capability while performing comparably or better on the new tasks. Self-distillation accumulated forgetting over successive phases.
- Evaluate the skills the production model already needs after each post-training stage. The experiment covers specific models, tasks, and recipes.

## Topics covered

- 1. Why This Matters for Production Agents
- 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't
- 3. Mechanism: Why Self-Distillation Forgets
- 4. Conclusions for Post-Training Strategy

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]

## Source

[Original source](https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/)
