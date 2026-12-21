---
title: Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya
  Ahuja, Sebastian Zuba, DoorDash
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash

## Overview

DoorDash compares **Self-Distillation** (an on-policy distillation method, OPSD and variants) against **GRPO** (reward-based reinforcement learning) as two ways to teach a production model (Nemotron Nano 9B) new skills sequentially—tool-use, then science, then logic puzzles (Knights & Knaves)—while measuring how much each method degrades the model's existing capabilities across 20 benchmarks spanning five themes (instruction following, code, math, logic, knowledge). The headline finding: GRPO learns comparably or better on new tasks and barely forgets anything, while Self-Distillation learns the new skills but suffers severe, compounding forgetting and shows concrete signs of "reasoning collapse."

## Topics covered

- 1. Why This Matters for Production Agents
- 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't
- 3. Mechanism: Why Self-Distillation Forgets
- 4. Conclusions for Post-Training Strategy

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/doordash-self-distillation-grpo-2026|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Learning new skills without forgetting: Self-Distillation vs GRPO** (`[https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/](https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/)`), written by **Chaitanya Ahuja** and **Sebastian Zuba** (DoorDash AI Research), published on **2026-11-02** on the DoorDash Engineering blog, focusing on post-training methodology, model/harness evaluation, and avoiding catastrophic forgetting in production agents.

### High-Level Overview

DoorDash compares **Self-Distillation** (an on-policy distillation method, OPSD and variants) against **GRPO** (reward-based reinforcement learning) as two ways to teach a production model (Nemotron Nano 9B) new skills sequentially—tool-use, then science, then logic puzzles (Knights & Knaves)—while measuring how much each method degrades the model's existing capabilities across 20 benchmarks spanning five themes (instruction following, code, math, logic, knowledge). The headline finding: GRPO learns comparably or better on new tasks and barely forgets anything, while Self-Distillation learns the new skills but suffers severe, compounding forgetting and shows concrete signs of "reasoning collapse."

### 1. Why This Matters for Production Agents

- **Deployed models keep expanding scope, and each round can't cost existing capability:** New tools, domains, and tasks keep expanding what DoorDash's agents need to cover, and each post-training round has to add capability without degrading what's already live. Supervised/continual fine-tuning (SFT/CPT) tends to come at this cost, while on-policy RL is believed to reduce catastrophic forgetting by making less aggressive changes to the model's output distribution—at the cost of requiring a usable reward signal and 5x+ the compute/training time of SFT (*"Why look at this"*).
    
- **What Self-Distillation is trying to buy:** It aims to combine learning-from-demonstrations with the retention benefits of on-policy training—the student samples its own response to a question while a teacher copy (which also sees a worked demonstration) guides it via token-level KL divergence minimization, letting the student learn from the demonstration while training on its own outputs (*"Why look at this"*).
    

### 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't

- **Both learn tool-use and science comparably; GRPO wins decisively on logic:** Tool-use rose 8 points (Self-Distillation) vs. 20 (GRPO); science rose 33 vs. 29. On Knights & Knaves, GRPO reached **95.9%** vs. Self-Distillation's **31.6%**, which actually ended *below* the base model's 47.7% (*TL;DR, "Results"*).
    
- **Self-Distillation's forgetting compounds across sequential stages:** After training on all three tasks in sequence, self-distilled Nemotron lost 30 points on logic, 21 on instruction following, and 15 on math. GRPO never lost more than a fifth of a point on any theme at any stage, and ended **7 points up** on math (*TL;DR, "Results"*).
    
- **Knowledge is the outlier that barely moves either way:** Neither method shifted the knowledge theme by more than 4 points; the largest single drop was MMLU-Pro under Self-Distillation (62.9%→54.0%), likely from an expected reasoning chain before the answer (*"Results"*).
    

### 3. Mechanism: Why Self-Distillation Forgets

- **The student learns to cite a demonstration it never actually saw:** Self-Distillation's answers explicitly reference "the example response" that only the teacher was shown. A concrete example: solving a cube-sum problem correctly step by step, then abandoning its own correct math to match a fabricated "example" answer of 270 instead of the correct 3159—getting 2/8 samples right versus the base model and GRPO's 8/8 (*TL;DR, "Example Traces"*).
    
- **Reasoning collapse, measured directly:** Self-Distillation's math answers shrank by a third on average (896→606 tokens across MATH-500/AIME 2024/AIME 2025/AMC 2023), while GRPO's answers grew to 1,522 tokens on average. GRPO also learns to self-check: the share of AIME 2025 answers containing an explicit self-check rose from 1% to 22%, versus only 4% under Self-Distillation (*TL;DR, "Impact on length of answers and self-checks"*).
    
- **Format drift is part of the loss, but not all of it:** A third of Self-Distillation's lost BBH logic questions were actually correct, just in the wrong format—ignoring formatting cuts the loss from 57 points to 37, but it still ends 37 points below base on BBH logic and 12 below on IFBench, while GRPO ends *above* base on both (*"Impact of Formatting and Grading"*).
    
- **Training skills together instead of sequentially softens (but doesn't eliminate) the damage:** Shuffling all three datasets into one Self-Distillation run cut logic loss from 30 points to 4, instruction-following from 21 to 6, and math from 15 to 8 — but it doesn't restore the long, self-checking answers (AIME 2025 median stayed at 495 tokens, only 2% self-checked), suggesting sequential training specifically is what drives the worst degradation, not Self-Distillation per se (*"What if the skills are learned together?"*).
    
- **Thinking mode doesn't rescue Self-Distillation:** With thinking enabled, the three-stage chain still learns new skills (tool-use 53.6%→62.9%, science 21.9%→72.2%) but median AIME 2025 reasoning length collapses from 10,092 to 4,768 tokens, Knights & Knaves accuracy falls from 89.3% to 66.4% across stages, and shorter answers correlate with the model hallucinating that it already knows the answer from the teacher's demonstration and prematurely stopping its own search (*"Impact of Thinking Mode"*).
    

### 4. Conclusions for Post-Training Strategy

- **GRPO stays close to the base model while gaining capability:** It never dropped more than 0.2 points on any theme and gained on math and logic—consistent with on-policy RL making smaller, closer-to-original-distribution updates (*"Conclusions"*).
    
- **Self-Distillation indexes too strongly on the teacher's demonstration:** It learns to defer to answers it never derived and to copy the most recent dataset's answer format onto unrelated tasks—facts survive (knowledge barely moves), but procedures and output formats do not (*"Conclusions"*).
    
- **Sequencing matters as much as the method:** Mixing the training data instead of running stages sequentially meaningfully reduced Self-Distillation's forgetting, pointing to curriculum design as a lever independent of the learning algorithm itself (*"Conclusions"*).
    

[Learning new skills without forgetting: Self-Distillation vs GRPO](https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/)

This article directly covers DoorDash AI Research's controlled benchmark comparing Self-Distillation and GRPO as post-training methods for teaching a production model (Nemotron Nano 9B) new skills sequentially, with concrete evidence (token-length collapse, fabricated-citation failures, format drift) showing GRPO avoids catastrophic forgetting where Self-Distillation suffers it.
