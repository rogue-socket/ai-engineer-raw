---
title: "Pstack: How a Cursor Engineer Ships Code With AI"
category: Developer Guide
source_type: YouTube walkthrough
source_url: https://youtu.be/4wBVuj2an8E
organization: "Eric Tech"
speaker: Eric Tech
video_published: "2026-10-15"
duration: "~14m 49s"
tags:
  - developer-guide
  - coding-agents
  - verification
---
# Pstack: How a Cursor Engineer Ships Code With AI

## Overview

Eric Tech walks through Pstack as a developer workflow, from learning an existing codebase to trying designs, building and testing a change, and getting the PR reviewed.

## Central claim

Pstack’s daily value comes from choosing a skill that fits the problem and bringing verifiable evidence to the next stage.

## Key concepts and mechanisms

- On a brownfield change, use investigation and ticketing skills to understand how code works, why it is shaped that way, and what decisions the next developer needs.
- For uncertain design, generate competing proposals and combine them after review. During implementation, use focused tests and a scoped cleanup of the branch diff.
- Use `create-verification` for checks that exercise real user behavior through the running system. Specialized reviewers or parallel workers can supply additional perspectives and evidence.
- Load principles as needed. `attack-the-premise` prompts a check of the underlying assumption when repeated fixes fail, and type constraints can encode states the system must reject.

## Evidence and examples

- The walkthrough distinguishes code-level tests during development from end-to-end verification with realistic infrastructure and observable results.
- It demonstrates skill use across the PR lifecycle, including preparation, review feedback, and failing checks. Eric offers separate opinions about when other packs fit greenfield work or maintenance intake.

## Practical implications

Start with codebase investigation and one verification skill on an existing change. Add design comparison or parallel review when the uncertainty or review workload warrants it.

## Limitations and open questions

These are one practitioner’s comparisons and preferences. The companion architecture analysis covers the implementation of the pack separately.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|AI Engineering companion on Pstack]].

## Source

[Original source](https://youtu.be/4wBVuj2an8E)
