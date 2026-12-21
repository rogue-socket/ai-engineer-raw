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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/eifrem-ontology-semantic-layer|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Thinner Agents on a Smarter Substrate: The Ontology-based Semantic Layer — Emil Eifrem, Neo4j** (`[http://www.youtube.com/watch?v=VGN22pPpb-8](http://www.youtube.com/watch?v=VGN22pPpb-8)`), published on **2026-07-22** by **AI Engineer** (11m 06s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, and how developers build and scale AI agents.

  

### High-Level Overview

**Emil Eifrem** (CEO of **Neo4j**) addresses a scaling bottleneck in enterprise AI agents: when every team builds "thick" agents that manually discover, wire up, and reason over underlying data sources from scratch, organizations hit high duplication, brittle updates, and zero shared learning across agents [[00:12](https://www.youtube.com/watch?v=VGN22pPpb-8&t=12)], [[02:07](https://www.youtube.com/watch?v=VGN22pPpb-8&t=127)], [[02:51](https://www.youtube.com/watch?v=VGN22pPpb-8&t=171)], [[08:55](https://www.youtube.com/watch?v=VGN22pPpb-8&t=535)]. Drawing on real-world deployments (such as a Fortune 20 global bank, a major Bay Area tech platform, and a leading fintech), he proposes shifting to **thin agents on a smarter shared substrate** powered by an **ontology-based semantic layer** [[04:06](https://www.youtube.com/watch?v=VGN22pPpb-8&t=246)], [[04:21](https://www.youtube.com/watch?v=VGN22pPpb-8&t=261)], [[08:55](https://www.youtube.com/watch?v=VGN22pPpb-8&t=535)].

  

### 1. Why "Thick" Agents & Markdown-Only Approaches Fall Short

- **The two-bucket agent view & enterprise data sprawl:** Eifrem simplifies an agent into **business logic** (interpreting intent, planning, acting, looping) and **data sources** (finding and wiring the right data at the right time) [[00:58](https://www.youtube.com/watch?v=VGN22pPpb-8&t=58)], [[01:22](https://www.youtube.com/watch?v=VGN22pPpb-8&t=82)]. In a single-app startup backed by one Postgres database, finding data is easy; across an enterprise with dozens/hundreds of databases, warehouses (Snowflake, Databricks), and object stores (S3), every agent team repeats discovery and trust/permission checks [[02:18](https://www.youtube.com/watch?v=VGN22pPpb-8&t=138)], [[02:36](https://www.youtube.com/watch?v=VGN22pPpb-8&t=156)].
    
- **DRY violations & lack of cross-agent learning:** Hard-wiring business intent to data sources inside per-agent code and prompts violates **DRY (Don't Repeat Yourself)** whenever schemas or sources change, and leaves agents without shared operational memory or cross-agent learning [[02:51](https://www.youtube.com/watch?v=VGN22pPpb-8&t=171)], [[03:12](https://www.youtube.com/watch?v=VGN22pPpb-8&t=192)], [[03:17](https://www.youtube.com/watch?v=VGN22pPpb-8&t=197)].
    
- **Limits of Markdown files / skills alone:** While Markdown files and skills help express human-readable conventions, Eifrem notes—quoting **swyx** on Latent Space—that you cannot rely solely on Markdown files ("you got to learn your databases. You cannot vibe code with just markdown files") when dealing with live schemas, governance, and runtime execution feedback [[03:33](https://www.youtube.com/watch?v=VGN22pPpb-8&t=213)], [[03:49](https://www.youtube.com/watch?v=VGN22pPpb-8&t=229)].
    

### 2. The Three Pillars of the Ontology-Based Semantic Layer

Instead of burying data wiring and domain logic inside every agent, Eifrem structures the shared substrate around three pillars [[04:21](https://www.youtube.com/watch?v=VGN22pPpb-8&t=261)], [[04:32](https://www.youtube.com/watch?v=VGN22pPpb-8&t=272)]:

  

1. **Business-facing ontology:** Models core organizational concepts and relationships in plain domain language familiar to humans (e.g., for banking: `Customer`, `Account`, `Debit Card`, `Check`, `Transaction`, plus business processes)—using `Customer` and `first name` rather than raw column names like `F_name` [[04:59](https://www.youtube.com/watch?v=VGN22pPpb-8&t=299)], [[05:22](https://www.youtube.com/watch?v=VGN22pPpb-8&t=322)], [[06:34](https://www.youtube.com/watch?v=VGN22pPpb-8&t=394)].
    
2. **Technical ontology & semantic mapping:** Captures metadata, locations, and schemas across data sources (such as Oracle, Neo4j, Snowflake, Databricks, S3) and maps business concepts to physical systems of record—for example, linking a compliance check's need for a government-issued ID to candidate sources like DMV/motor vehicle records or passport verification [[05:28](https://www.youtube.com/watch?v=VGN22pPpb-8&t=328)], [[05:59](https://www.youtube.com/watch?v=VGN22pPpb-8&t=359)], [[07:02](https://www.youtube.com/watch?v=VGN22pPpb-8&t=422)], [[07:14](https://www.youtube.com/watch?v=VGN22pPpb-8&t=434)].
    
3. **Runtime execution traces:** Records what an agent tried, in what context, and whether it succeeded as it traverses the graph—producing signals/scores that guide future source selection and enable both single-agent and **cross-agent learning** [[06:13](https://www.youtube.com/watch?v=VGN22pPpb-8&t=373)], [[07:32](https://www.youtube.com/watch?v=VGN22pPpb-8&t=452)], [[07:46](https://www.youtube.com/watch?v=VGN22pPpb-8&t=466)], [[08:47](https://www.youtube.com/watch?v=VGN22pPpb-8&t=527)].
    

### 3. Engineering Implications for Agent Builders & Developers

- **Thinner agents, centralized governance:** Moving discovery, trust/permission context, business-to-data mappings, and execution feedback into a shared graph layer lets individual agents stay lighter and adapt automatically when underlying data sources change [[08:07](https://www.youtube.com/watch?v=VGN22pPpb-8&t=487)], [[08:33](https://www.youtube.com/watch?v=VGN22pPpb-8&t=513)], [[08:55](https://www.youtube.com/watch?v=VGN22pPpb-8&t=535)].
    
- **Practical developer takeaway:** Rather than encoding every database path and heuristic into scattered prompts and agent loops, treat domain semantics, source mappings, and execution traces as shared infrastructure that agents query and learn from over time [[03:17](https://www.youtube.com/watch?v=VGN22pPpb-8&t=197)], [[08:13](https://www.youtube.com/watch?v=VGN22pPpb-8&t=493)], [[08:40](https://www.youtube.com/watch?v=VGN22pPpb-8&t=520)].
    

[Thinner Agents on a Smarter Substrate talk](https://www.youtube.com/watch?v=VGN22pPpb-8)

  

This video directly explains Emil Eifrem's architecture for scaling AI agents using a shared ontology-based semantic layer and runtime execution traces instead of manually wiring data sources into every agent.