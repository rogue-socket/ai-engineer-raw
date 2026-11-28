---
title: "Andrej Karpathy: 99% Use AI & LLMs Wrong"
category: Developer Guide
speaker: Andrej Karpathy
organization: Independent
source_type: YouTube talk
source_channel: hyperfixation on AI | beamnxw
video_published: 2026-10-15
duration: 2h 05m 01s
tags:
  - ai-engineering
  - llms
  - context-management
  - coding-agents
source_url: "https://www.youtube.com/watch?v=7YEHs2SMaVQ"
---
# Andrej Karpathy: 99% Use AI & LLMs Wrong

## Overview

A practical mental model for using LLMs and coding agents: manage context deliberately, choose models by task difficulty, and treat tool-assisted outputs as material to verify rather than authority to trust.

## Central claim

LLM performance depends as much on the active context, chosen model, and available tools as on prompting. Good users reset context, route hard problems to stronger reasoning, and keep humans in the verification loop.

## Key concepts and mechanisms

- **Context as working memory:** irrelevant or aging context consumes compute and degrades attention; start a fresh chat when the task changes.
- **Model routing:** use fast models for straightforward work and reasoning models for difficult debugging or mathematical tasks.
- **LLM council:** compare outputs across models or providers when accuracy matters.
- **Tool-augmented work:** search, code execution, research, voice, and visual inputs make a model useful but do not remove the need to verify sources and assumptions.

## Evidence and examples

- A reasoning model found a parameter-packing bug after a faster model produced generic debugging suggestions.
- Editor agents can make multi-file changes and run commands, but silent defaults and misread variables still require inspection.
- Few-shot examples and reusable instructions support repeated structured tasks.

## Practical implications

Choose the shortest relevant context, reset it at phase boundaries, and tier model effort to task difficulty. Use tools to obtain evidence, not to bypass judgment.

## Limitations and open questions

The talk is a broad practitioner workflow rather than a controlled comparison. Context thresholds and model-routing choices should be measured in the relevant environment.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]

## Source

[Original source](https://www.youtube.com/watch?v=7YEHs2SMaVQ)
