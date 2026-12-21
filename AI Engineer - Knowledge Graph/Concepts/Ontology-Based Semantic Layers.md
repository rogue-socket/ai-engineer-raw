---
type: concept
status: active
aliases:
  - ontologies
  - semantic layer
  - neurosymbolic AI
tags: ["kg/topic", "topic/ontologies"]
---
# Ontology-Based Semantic Layers

## Definition

A shared, machine-readable representation of domain concepts, relationships, constraints, data-source mappings, and execution evidence that agents query instead of reconstructing the domain independently.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/ontology-semantic-layer|Ontology-based semantic layer]] expands into the business ontology, technical mappings, shared governance, and execution evidence.
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-source-selection|Source-selection feedback]] shows how a business data need becomes a source lookup and how recording the outcome informs later runs.
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] connects the model's proposal to type validation, domain checks, guarded execution, and human escalation.

## Why it matters

Prompts and Markdown guidance express useful conventions, but they do not provide live schema mappings, formal domain constraints, or shared runtime learning. A semantic layer can make agents thinner, more governable, and more consistent across changing systems.

## Design principles

- Represent business concepts in the language users and domain experts use.
- Map those concepts to physical data sources, schemas, permissions, and systems of record.
- Validate domain relationships, allowed states, cardinality, and effects before committing an action.
- Record execution traces so successful retrieval and action paths improve future agents.
- Reuse established vocabularies where possible rather than starting from scratch.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/AI Search and Recommendation Systems|AI Search and Recommendation Systems]]
- [[Agent Harnesses and Runtime]]
- [[Agent Autonomy and Safety]]
- [[Multi-Agent Reliability]]
- [[Context, Skills, and Prompting]]
- [[Agent Evaluation and Observability]]

## Evidence

- [[AI Engineer - Structured/Thinner Agents on a Smarter Substrate The Ontology-based Semantic Layer — Emil Eifrem, Neo4j|Neo4j]] proposes business ontology, technical ontology, and execution traces as a shared substrate.
- [[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|UC Berkeley]] explains type checks, ontological validation, and controlled side effects as a neurosymbolic guardrail stack.
