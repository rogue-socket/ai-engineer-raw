---
type: knowledge-graph
status: active
scope: AI engineering
---
# AI Engineering Knowledge Graph

## Purpose

Use the entity and relationship graph to trace mechanisms, compare methods, and find the source passages behind claims.

## Entity and relationship graph

- [[Graph/Source Extractions]] tracks the source editions and links to their claims, evidence, and entity notes.
- [[Graph/Extraction Rules]] describes how concepts expand into steps and how to verify the resulting graph.
- [[Graph/Relation Vocabulary]] defines the predicates used to connect entities.
- [[Graph/Books/Sutton and Barto — Reinforcement Learning]] links the textbook's claims, all 548 original PDF pages, and its page-by-page coverage audit.
- [[Graph/Books/Raschka — Build a Reasoning Model]] links all 440 PDF pages, chapter and appendix extractions, reasoning workflows, and the page-by-page coverage audit.

Start with [[Graph/Entities/gepa|GEPA]] to see one method used across studies and expanded into candidate evaluation, reflection, and selection. Open an assertion’s source link to reach its supporting passages.

## Browse by tag

Open [[Graph/Source Extractions#Browse by topic tag|the topic list]] or enter a filter in Obsidian's graph view. Use `tag:#topic/agent-memory` to browse a subject or combine it with `tag:#kg/method` to show methods in that subject.

## Categories

- [[Developer Guide - Article Index]] — practical guidance for developers using coding agents.
- [[AI Engineering - Article Index]] — building and operating AI systems, models, harnesses, and evaluations.

The category indexes follow the source classifications. The ingestion register also includes the original combined Lauren Tan summary.

## Concept map

- [[Concepts/Agentic Software Factory]] — turning agent work into a repeatable production system
  - [[Concepts/Agent Environments and Isolation]]
  - [[Concepts/Agent Harnesses and Runtime]]
  - [[Concepts/Verification and Guardrails]]
- [[Concepts/Agent Autonomy and Safety]] — deciding what agents may do and how to contain risk
  - [[Concepts/Multi-Agent Reliability]]
  - [[Concepts/Verification and Guardrails]]
- [[Concepts/Context, Skills, and Prompting]] — what belongs in context and what belongs in code
- [[Concepts/Human Role and Specification Layers]] — preserving human judgment and legibility
- [[Concepts/Agent Evaluation and Observability]] — measuring quality, outcomes, and context value
- [[Concepts/Domain-Scoped and Composable Agents]] — building bounded agents that cooperate
- [[Concepts/Ontology-Based Semantic Layers]] — shared domain semantics, data mappings, and governed execution

## New cross-cutting concepts

- [[Concepts/Agent Loops and Factory Operations]]
- [[Concepts/Code Review and Comprehension Debt]]
- [[Concepts/Agent Memory and Knowledge Consolidation]]
- [[Concepts/Agent Configuration and Skill Lifecycle]]
- [[Concepts/Skill Pack Architecture and Orchestration]] — how skill packs route work, coordinate agents, and verify outcomes
- [[Concepts/Agent Infrastructure and Safe Environments]]
- [[Concepts/AI Search and Recommendation Systems]]
- [[Concepts/Model Training Routing and Inference]]
- [[Concepts/Human Expertise and AI Adoption]]

## High-level tensions

- **Prompting vs. enforcement:** prose provides guidance; code, architecture, and checks provide guarantees.
- **Autonomy vs. safety:** grant agents reversible work and protect destructive or sensitive actions.
- **Throughput vs. verification:** higher output requires stronger evidence, review, and feedback loops.
- **General agents vs. scoped agents:** breadth is flexible; scope improves trust, evaluation, and control.
- **Agent-owned implementation vs. human-readable intent:** delegate complexity without losing product understanding.

## Source corpus

See [[Ingestion Register]] for the links between raw notes, structured articles, and topic concepts. [[Graph/Source Extractions]] records the status of entity and relationship extraction. Open [[Questions and Syntheses]] to browse or record questions about the collection.
