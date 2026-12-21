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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley** (`[http://www.youtube.com/watch?v=Sir59K8ZDPU](http://www.youtube.com/watch?v=Sir59K8ZDPU)`), published on **2026-07-23** by **AI Engineer** (21m 18s), focusing on coding agents, engineering setups, harnesses/scaffolding, and how developers use AI for coding.

  

### High-Level Overview

**Frank Coyle**, an educator at UC Berkeley with 30–35 years in computer science and an early background in neuroscience, argues that combining probabilistic LLMs/agents with formal **ontologies** (**neurosymbolic AI**) gives agentic systems necessary guardrails [[00:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=12)], [[00:20](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=20)], [[01:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=104)], [[04:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=252)], [[04:54](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=294)]. Rather than treating model "hallucinations" purely as an accident, he views probabilistic generation alongside structured domain rules—via graphs, **RDFS**, and **OWL**—as a way to keep loops grounded, catch invalid states or side effects, and build reliable domain software [[04:54](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=294)], [[09:24](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=564)], [[13:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=825)], [[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].

  

### 1. Coding Agents, Loops & How to Use AI for Coding

- **Agentic loops and their risks:** Coyle connects agent loops back to Böhm–Jacopini structured programming (sequence, conditionals, iteration/loops), noting that while loops unlock general computation, unconstrained loops can hit infinite cycles, drift off course, and burn tokens/money [[12:33](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=753)], [[13:01](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=781)], [[13:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=825)].
    
- **Reading and manipulating generated code:** Coyle remarks that fewer people hand-write Python from scratch the old way, yet developers still need to inspect what agents/models produce, step in, and manipulate the code rather than blindly accepting outputs [[14:28](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=868)].
    
- **Making by doing (and handwriting to learn):** Drawing on Sister Corita Kent and John Cage ("nothing is a mistake—there is no win, no fail, there's only make") as well as neuroscience/cognitive science, he urges builders to make things hands-on and use pen-and-paper note-taking/diagramming rather than only typing to deepen learning and retention [[01:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=62)], [[01:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=82)], [[01:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=104)], [[01:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=113)].
    

### 2. Engineering Setups, Harnesses & Scaffolding

- **LLMs propose tool calls; harnesses execute and validate:** Coyle walks through a `while True` agent loop (using a Claude-style tool-use flow) where the LLM cannot directly execute external actions itself—it predicts next tokens and emits tool parameters with a `stop_reason` indicating tool use, while the surrounding harness/client executes the tool and checks whether the result is reasonable before continuing or escalating to a human in the loop [[14:40](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=880)], [[15:16](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=916)], [[16:08](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=968)], [[17:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1043)].
    
- **Pydantic + Ontologies + Pure/Controlled Side Effects:** Coyle summarizes a practical scaffolding pattern:
    
    - **Pydantic at the door:** Enforce type validation on inputs/parameters in Python rather than relying on dynamic/unstructured types alone [[17:46](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1066)], [[18:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1094)].
        
    - **Ontologies at the ledger:** Validate domain constraints and inferences against structured entity-relationship models [[18:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1094)], [[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].
        
    - **Pure/guarded side effects:** Keep agent reasoning/steps as free of premature side effects as possible so changes only commit after checks pass [[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].
        

### 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies)

- **Top-down, bottom-up, and reusing existing schemas:** Coyle traces ontologies from Aristotle and Gruber's formal shared conceptualization to graph representations built top-down with domain experts or bottom-up from observed events/interactions—and advises reusing established vocabularies/taxonomies (such as `schema.org`, FOAF, Dublin Core, or DBpedia) instead of starting from scratch [[03:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=192)], [[03:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=222)], [[06:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=381)], [[08:01](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=481)], [[08:16](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=496)].
    
- **Concrete errors ontologies catch:** Using RDFS/OWL constructs (such as domain/range inferences, transitive properties, functional/cardinality constraints, disjoint classes, and allowed value sets), systems can catch errors that are easy to miss in free text—such as issuing a second refund on the same order, sending a payout to a support rep instead of a buyer (disjoint classes), or inventing a non-existent status like `"probably shipped"` instead of allowed values (`paid`, `shipped`, `refunded`) [[09:59](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=599)], [[10:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=649)], [[18:57](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1137)], [[19:11](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1151)], [[19:34](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1174)].
    

[Why Agentic Systems Need Ontologies talk](https://www.youtube.com/watch?v=Sir59K8ZDPU)

  

This video directly covers Frank Coyle's perspective on combining agent loops and harnesses with ontologies and type/domain validation to constrain probabilistic model behavior.
