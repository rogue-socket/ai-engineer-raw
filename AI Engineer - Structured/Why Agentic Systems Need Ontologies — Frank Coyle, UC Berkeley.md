---
title: Why Agentic Systems Need Ontologies
category: AI Engineering
speaker: Frank Coyle
organization: UC Berkeley
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-07-23
duration: 21m 18s
tags:
  - ai-engineering
  - ontologies
  - neurosymbolic-ai
  - agent-safety
source_url: "https://www.youtube.com/watch?v=Sir59K8ZDPU"
---
# Why Agentic Systems Need Ontologies

## Overview

A neurosymbolic framing of agent reliability: let probabilistic models propose actions, but validate inputs, domain states, inferences, and side effects through types, ontologies, and controlled harnesses.

## Central claim

Ontologies provide domain-level guardrails that language models cannot guarantee alone, making agent loops safer by ruling out invalid entities, states, relationships, and effects.

## Key concepts and mechanisms

- **Harness separation:** the model proposes tool calls; the surrounding client executes, validates, and decides whether to continue or escalate.
- **Pydantic at the door:** validate structured inputs and parameters.
- **Ontology at the ledger:** check domain relations, allowed values, cardinality, and inferences.
- **Guarded effects:** defer or restrict side effects until required checks pass.
- **Reusable schemas:** extend established vocabularies before inventing a new ontology.

## Evidence and examples

- Domain/range, disjoint-class, and allowed-value rules catch incorrect recipients, duplicate refunds, and invented statuses.
- A while-loop agent pattern makes the harness—not the model—the executor of real-world actions.
- Ontologies can be designed top-down with experts or bottom-up from observed events.

## Practical implications

Use formal domain constraints wherever invalid actions carry real cost. Combine type validation, semantic checks, and effect controls rather than relying on free-text prompts.

## Limitations and open questions

Ontology design can be expensive and requires domain stewardship. It does not remove the need for operational safeguards, evidence, and human accountability.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Ontology-Based Semantic Layers|Ontology-Based Semantic Layers]]

## Source

[Original source](https://www.youtube.com/watch?v=Sir59K8ZDPU)
