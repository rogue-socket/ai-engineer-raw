---
type: kg-entity
kg_id: pocock-main-build-chain
entity_kind: process
aliases: ["Pocock skills build chain"]
tags: ["kg/process", "topic/agent-skills"]
---
# Pocock skills build chain

Resolve design, record scope and tickets, deliver bounded work, verify, and record environment lessons.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-263b8052ce43|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-a8d1702bf109|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-prototype|Prototype uncertain design and hand off]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-ce8f87407a68|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-pr|Prepare PR evidence]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-0fea6d94c961|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-retro|Review the working environment]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-42ee23119bd0|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-23a41970edce|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-eab3c470d1bf|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ask-matt-router|Pocock ask-matt]] **uses** this entity · description · constraint = Recommends routing, checks actual skill instructions, and does not invoke directly. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-1b2681608440|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **supports** this entity · description · onramp = External issue triage or a hard bug whose postmortem feeds retro. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-25070bcb9ade|Skills for Real Engineers: A Bottom-Up Analysis]]
