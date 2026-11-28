---
title: "Pstack Architecture — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/cursor/plugins/tree/main/pstack
organization: "Lauren Tan / Cursor"
tags:
  - ai-engineering
  - agent-skills
  - verification
---
# Pstack Architecture — A Bottom-Up Analysis

## Overview

A source-level reading of Lauren Tan’s Pstack. The pack composes small, retrievable principles into investigation and verification skills, then uses playbooks to coordinate larger jobs.

## Central claim

Pstack makes trustworthy output a product of how work is routed, how state is isolated, and what evidence tools can produce.

## Key concepts and mechanisms

- The snapshot identifies 24 individually addressable principles that workflow skills can load when relevant. Its design guidance favors prototyping before fixing an implementation plan.
- `poteto-mode` selects a playbook. A worker contract and a separate model policy govern delegated tasks and model selection.
- The `statechart` compiler draws Mermaid charts from TLA+ model-checker traces and checks that the resulting chart preserves modeled transitions and counterexample loops.
- The `watch-pr` tool and `benny` automation illustrate the same design across different scales. They use observable state and narrow worker permissions to constrain what work can proceed.

## Evidence and examples

- The statechart example follows a small counter through model checking, rendering, and consistency validation.
- The analysis traces the user-facing feature map, recorded reproduction evidence, ownership checks, and compensation for incomplete automation steps.

## Practical implications

Keep durable principles discoverable, encode repeatable behavior in tools, and make evidence a prerequisite for consequential steps. The daily workflow walkthrough gives a complementary developer view.

## Limitations and open questions

This source is a repository snapshot. The formal tooling verifies modeled behavior and the accuracy of its representation under the modeled conditions.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the [[AI Engineer - Structured/Pstack- How a Cursor Engineer Ships Code With AI — Eric Tech|Developer Guide companion on Pstack]].

## Source

[Original source](https://github.com/cursor/plugins/tree/main/pstack)
