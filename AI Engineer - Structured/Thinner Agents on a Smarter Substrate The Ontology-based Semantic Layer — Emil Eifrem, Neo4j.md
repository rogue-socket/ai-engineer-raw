---
title: "Thinner Agents on a Smarter Substrate: The Ontology-Based Semantic Layer"
category: AI Engineering
speaker: Emil Eifrem
organization: Neo4j
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-07-22
duration: 11m 06s
tags:
  - ai-engineering
  - ontologies
  - semantic-layer
  - agent-architecture
source_url: "https://www.youtube.com/watch?v=VGN22pPpb-8"
---
# Thinner Agents on a Smarter Substrate: The Ontology-Based Semantic Layer

## Overview

An enterprise architecture argument for moving business semantics, technical data mapping, permissions, and execution feedback out of individual agents and into a shared ontology-based substrate.

## Central claim

Agents become lighter and more adaptable when they query shared semantic infrastructure instead of each embedding a separate, brittle model of organizational data and domain relationships.

## Key concepts and mechanisms

- **Business ontology:** represents domain concepts and processes in language that people recognize.
- **Technical ontology:** maps those concepts to actual schemas, systems of record, and data locations.
- **Execution traces:** record source selection, context, and success so the substrate can guide future agents.
- **Shared governance:** centralize permissions, trust, semantics, and change handling instead of duplicating them in prompts and agent code.

## Evidence and examples

- A bank example maps business concepts such as customer and compliance checks across heterogeneous data stores.
- Trace-based signals let source selection improve across agents rather than only within one agent.
- The design avoids repeated rediscovery and hard-coded data wiring when schemas change.

## Practical implications

For multi-agent systems over complex, changing data, model domain semantics and data mappings as shared infrastructure. Treat Markdown guidance as complementary to—not a replacement for—live governed data structures.

## Limitations and open questions

The architecture targets enterprise data sprawl and implies significant ontology/governance investment. Smaller systems may not need a separate semantic layer.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Ontology-Based Semantic Layers|Ontology-Based Semantic Layers]]

## Source

[Original source](https://www.youtube.com/watch?v=VGN22pPpb-8)
