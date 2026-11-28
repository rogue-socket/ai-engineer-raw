---
title: How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason
  Varbedain, Uday Kiran Medisetty, Uber
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/"
---
# How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber

## Overview

Three Uber engineers—**Andrew Mager** (Staff Engineer, Frontier Tech Labs), **Jason Varbedain** (Sr Staff Engineer, Mobility Applied AI), and **Uday Kiran Medisetty** (VP, Distinguished Engineer)—detail how Uber scaled its internal "agent skills" marketplace from 1 skill (October 2025) to more than 5,000 in a year, with agents invoking skills over **1 million times a month**. The post covers how skills are packaged, distributed across every agent surface via a unified CLI (`aifx`), measured for cost and quality, systematically evaluated and ablated, and continuously improved through agents that file their own "papercut" bug reports.

## Evidence and implications

- Uber describes distributing more than 5,000 internal skills across several agent surfaces with a shared CLI and recording invocation cost and quality.
- Run representative evaluations and ablations to see whether the skill improves outcomes. Measure token use and convert routine deterministic work into code where practical.
- Treat agent-reported recurring failures as input to a maintenance loop. Capture the failure, investigate it, and verify whether a skill change resolves it.

## Topics covered

- 1. What a Skill Is & How It Loads
- 2. Engineering Setups: Distribution Across Every Agent
- 3. Prompting & Skills: Spec-First Authoring and a Code-Smell Linter
- 4. Harnesses & Verification: Evals, Ablation, and Cost Control
- 5. Cost Engineering: Measuring and Reducing What a Skill Spends
- 6. Code Mode: Use Code Over LLMs When You Can
- 7. Continuous Improvement: Agents Filing Their Own Bugs
- 8. What's Next

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]

## Source

[Original source](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/)
