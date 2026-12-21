---
type: kg-source
kg_id: coyle-agentic-ontologies
document_key: "youtube:Sir59K8ZDPU"
raw_sha256: a2013ff3d3079dfcb5e4074cf02ce4a4f710868ad1cf9f52ff330a3f9ab7897c
summary_sha256: 99f0f339953f4577f37f0370d05b541329de14c93258fd854350f578a9231fc0
source_kind: talk
tags: ["kg/source", "source/talk", "topic/ontologies", "topic/agent-safety", "topic/verification"]
source_url: "https://www.youtube.com/watch?v=Sir59K8ZDPU"
published: "2026-07-23"
---
# Why Agentic Systems Need Ontologies

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Raw note]] · [[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Structured note]]

[Published source](https://www.youtube.com/watch?v=Sir59K8ZDPU)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/frank-coyle|Frank Coyle]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] · reported · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-f488de5f77a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] · proposal · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] [[#Evidence s01|s01]] ^a-f4d20eb66552
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/formal-domain-ontology|Formal domain ontology]] · definition · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence s02|s02]] [[#Evidence s05|s05]] ^a-a5b044e96168
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · description · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s03|s03]] [[#Evidence s09|s09]] ^a-902a2944783d
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/tool-input-type-validation|Tool input type validation]] · recommendation · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence s04|s04]] [[#Evidence s11|s11]] ^a-e4321f7419b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] · recommendation · [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r12|r12]] [[#Evidence s05|s05]] [[#Evidence s11|s11]] ^a-dd130f6ab5f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/guarded-external-effect|Guarded external effect]] · recommendation · [[#Evidence r07|r07]] [[#Evidence r10|r10]] [[#Evidence s06|s06]] [[#Evidence s11|s11]] ^a-0149adcc23d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/neurosymbolic-agent-scaffolding|Neurosymbolic agent scaffolding]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/ontology-stewardship-cost|Ontology stewardship cost]] · uncertain · [[#Evidence s12|s12]] ^a-f500bb4b0cf4
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/structured-program-control|Structured control flow]] · description · components = ['sequence', 'conditional branching', 'iteration'] · attribution = Coyle connects the loop to Böhm–Jacopini structured programming. · [[#Evidence r03|r03]] ^a-096b62679499
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/unbounded-agent-loop|Unbounded agent loop]] · description · failure modes = ['unending cycles', 'drift', 'excess token or financial cost'] · [[#Evidence r03|r03]] ^a-6e91146a3680
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · recommendation · scope = Understand and modify generated Python code when needed. · [[#Evidence r04|r04]] ^a-0874a62de90f
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-diagram-learning|Learning by modeling and handwriting]] · recommendation · [[#Evidence r05|r05]] ^a-849e1d7795d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pydantic|Pydantic]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/tool-input-type-validation|Tool input type validation]] · illustration · [[#Evidence r08|r08]] [[#Evidence s04|s04]] ^a-f67de56b024f
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/tool-input-type-validation|Tool input type validation]] · recommendation · [[#Evidence r08|r08]] ^a-dc514c4ace3a
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] · recommendation · [[#Evidence r09|r09]] ^a-d57fc6542a2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/guarded-external-effect|Guarded external effect]] · recommendation · [[#Evidence r10|r10]] ^a-295896770f5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-4b1cab4410f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · description · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-04b70334ad95
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-domain-ontology|Formal domain ontology]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rdfs|RDFS]] · description · features = Domain and range axioms can support type inference. · [[#Evidence r02|r02]] [[#Evidence r12|r12]] ^a-6f436ee1c29e
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-domain-ontology|Formal domain ontology]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/owl|OWL]] · description · features = Properties, disjointness, cardinality, and enumerations can express semantic rules. Operational rejection depends on applying the constraints in the harness. · [[#Evidence r02|r02]] [[#Evidence r12|r12]] ^a-15aa24b54750
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-ontology-top-down|Top-down ontology design]] · description · [[#Evidence r11|r11]] [[#Evidence s10|s10]] ^a-4ad2ed2db517
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-ontology-bottom-up|Bottom-up ontology design]] · description · [[#Evidence r11|r11]] [[#Evidence s10|s10]] ^a-b8fe3aca411e
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-ontologies-talk|Why Agentic Systems Need Ontologies]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/ontology-vocabulary-reuse|Ontology vocabulary reuse]] · recommendation · examples = ['schema.org', 'FOAF', 'Dublin Core', 'DBpedia'] · [[#Evidence r11|r11]] [[#Evidence s07|s07]] ^a-7a3304035ffe
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/duplicate-refund-rule|Duplicate refund rule]] · illustration · [[#Evidence r12|r12]] [[#Evidence s08|s08]] ^a-91262e954044
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/payout-recipient-rule|Authorized payout recipient rule]] · illustration · [[#Evidence r12|r12]] [[#Evidence s08|s08]] ^a-44b95443e8a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-domain-validation|Semantic domain validation]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/order-status-value-rule|Allowed order status rule]] · illustration · allowed in example = ['paid', 'shipped', 'refunded'] · invalid example = probably shipped · [[#Evidence r12|r12]] [[#Evidence s08|s08]] ^a-5d750739690e
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] · description · [[#Evidence r06|r06]] ^a-9ef8ed26d9fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] · description · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-5203eda7e4a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] · description · [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-75359f15f827
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] · description · [[#Evidence r06|r06]] [[#Evidence r10|r10]] ^a-5f9d1638b586
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] · description · [[#Evidence r06|r06]] ^a-9790433b7752
- [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] · description · [[#Evidence r06|r06]] ^a-09ebbff4aa07
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[#Evidence r06|r06]] [[#Evidence r08|r08]] ^a-536acdce9c6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · [[#Evidence r06|r06]] ^a-b4920ec63f6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-tool-input|Validate tool input types]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The input has the required types. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-7d8a9ec1f093
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-validate-domain-state|Validate domain state and proposed effect]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-execute-tool|Execute allowed external action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Applicable constraints pass and authorize the effect. · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-a8204dc99060
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = The result is unreasonable or needs a human decision. · [[#Evidence r06|r06]] ^a-61c4ebcee301
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-check-tool-result|Check tool result]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-tool-proposal|Propose a structured tool action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/harness-mediated-tool-loop|Harness-mediated tool use]] · condition = Tool result is suitable as further model context and the task continues. · [[#Evidence r06|r06]] ^a-661e06229d99

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-f488de5f77a5|a-f488de5f77a5]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-f488de5f77a5|a-f488de5f77a5]] [[#^a-f4d20eb66552|a-f4d20eb66552]] [[#^a-a5b044e96168|a-a5b044e96168]] [[#^a-6f436ee1c29e|a-6f436ee1c29e]] [[#^a-15aa24b54750|a-15aa24b54750]]
- r03 · Raw 13–13 · 1. Coding Agents, Loops & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-096b62679499|a-096b62679499]] [[#^a-6e91146a3680|a-6e91146a3680]]
- r04 · Raw 15–15 · 1. Coding Agents, Loops & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-0874a62de90f|a-0874a62de90f]]
- r05 · Raw 17–17 · 1. Coding Agents, Loops & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-849e1d7795d1|a-849e1d7795d1]]
- r06 · Raw 22–22 · 2. Engineering Setups, Harnesses & Scaffolding · [[#Evidence r06|evidence]] for [[#^a-902a2944783d|a-902a2944783d]] [[#^a-4b1cab4410f1|a-4b1cab4410f1]] [[#^a-04b70334ad95|a-04b70334ad95]] [[#^a-9ef8ed26d9fd|a-9ef8ed26d9fd]] [[#^a-5f9d1638b586|a-5f9d1638b586]] [[#^a-9790433b7752|a-9790433b7752]] [[#^a-09ebbff4aa07|a-09ebbff4aa07]] [[#^a-536acdce9c6b|a-536acdce9c6b]] [[#^a-b4920ec63f6a|a-b4920ec63f6a]] [[#^a-61c4ebcee301|a-61c4ebcee301]] [[#^a-661e06229d99|a-661e06229d99]]
- r07 · Raw 24–24 · 2. Engineering Setups, Harnesses & Scaffolding · [[#Evidence r07|evidence]] for [[#^a-f4d20eb66552|a-f4d20eb66552]] [[#^a-a5b044e96168|a-a5b044e96168]] [[#^a-902a2944783d|a-902a2944783d]] [[#^a-e4321f7419b5|a-e4321f7419b5]] [[#^a-dd130f6ab5f1|a-dd130f6ab5f1]] [[#^a-0149adcc23d2|a-0149adcc23d2]] [[#^a-5203eda7e4a0|a-5203eda7e4a0]] [[#^a-75359f15f827|a-75359f15f827]] [[#^a-7d8a9ec1f093|a-7d8a9ec1f093]]
- r08 · Raw 26–26 · 2. Engineering Setups, Harnesses & Scaffolding · [[#Evidence r08|evidence]] for [[#^a-e4321f7419b5|a-e4321f7419b5]] [[#^a-f67de56b024f|a-f67de56b024f]] [[#^a-dc514c4ace3a|a-dc514c4ace3a]] [[#^a-5203eda7e4a0|a-5203eda7e4a0]] [[#^a-536acdce9c6b|a-536acdce9c6b]] [[#^a-7d8a9ec1f093|a-7d8a9ec1f093]]
- r09 · Raw 28–28 · 2. Engineering Setups, Harnesses & Scaffolding · [[#Evidence r09|evidence]] for [[#^a-a5b044e96168|a-a5b044e96168]] [[#^a-dd130f6ab5f1|a-dd130f6ab5f1]] [[#^a-d57fc6542a2f|a-d57fc6542a2f]] [[#^a-75359f15f827|a-75359f15f827]] [[#^a-7d8a9ec1f093|a-7d8a9ec1f093]] [[#^a-a8204dc99060|a-a8204dc99060]]
- r10 · Raw 30–30 · 2. Engineering Setups, Harnesses & Scaffolding · [[#Evidence r10|evidence]] for [[#^a-0149adcc23d2|a-0149adcc23d2]] [[#^a-295896770f5e|a-295896770f5e]] [[#^a-75359f15f827|a-75359f15f827]] [[#^a-5f9d1638b586|a-5f9d1638b586]] [[#^a-a8204dc99060|a-a8204dc99060]]
- r11 · Raw 35–35 · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · [[#Evidence r11|evidence]] for [[#^a-4ad2ed2db517|a-4ad2ed2db517]] [[#^a-b8fe3aca411e|a-b8fe3aca411e]] [[#^a-7a3304035ffe|a-7a3304035ffe]]
- r12 · Raw 37–37 · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · [[#Evidence r12|evidence]] for [[#^a-dd130f6ab5f1|a-dd130f6ab5f1]] [[#^a-6f436ee1c29e|a-6f436ee1c29e]] [[#^a-15aa24b54750|a-15aa24b54750]] [[#^a-91262e954044|a-91262e954044]] [[#^a-44b95443e8a5|a-44b95443e8a5]] [[#^a-5d750739690e|a-5d750739690e]]
- r13 · Raw 40–40 · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · metadata · Direct link to the talk.
- r14 · Raw 44–44 · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · [[#Evidence r14|evidence]] for [[#^a-f4d20eb66552|a-f4d20eb66552]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-f4d20eb66552|a-f4d20eb66552]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-a5b044e96168|a-a5b044e96168]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-902a2944783d|a-902a2944783d]] [[#^a-4b1cab4410f1|a-4b1cab4410f1]] [[#^a-04b70334ad95|a-04b70334ad95]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-e4321f7419b5|a-e4321f7419b5]] [[#^a-f67de56b024f|a-f67de56b024f]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-a5b044e96168|a-a5b044e96168]] [[#^a-dd130f6ab5f1|a-dd130f6ab5f1]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-0149adcc23d2|a-0149adcc23d2]]
- s07 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s07|evidence]] for [[#^a-7a3304035ffe|a-7a3304035ffe]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-91262e954044|a-91262e954044]] [[#^a-44b95443e8a5|a-44b95443e8a5]] [[#^a-5d750739690e|a-5d750739690e]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-902a2944783d|a-902a2944783d]]
- s10 · Structured 38–38 · Evidence and examples · [[#Evidence s10|evidence]] for [[#^a-4ad2ed2db517|a-4ad2ed2db517]] [[#^a-b8fe3aca411e|a-b8fe3aca411e]]
- s11 · Structured 42–42 · Practical implications · [[#Evidence s11|evidence]] for [[#^a-e4321f7419b5|a-e4321f7419b5]] [[#^a-dd130f6ab5f1|a-dd130f6ab5f1]] [[#^a-0149adcc23d2|a-0149adcc23d2]]
- s12 · Structured 46–46 · Limitations and open questions · [[#Evidence s12|evidence]] for [[#^a-f500bb4b0cf4|a-f500bb4b0cf4]]
- s13 · Structured 50–50 · Knowledge graph · navigation · Topic-index links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Topic-index links.
- s15 · Structured 52–52 · Knowledge graph · navigation · Topic-index links.

### Evidence r01

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley** (`[http://www.youtube.com/watch?v=Sir59K8ZDPU](http://www.youtube.com/watch?v=Sir59K8ZDPU)`), published on **2026-07-23** by **AI Engineer** (21m 18s), focusing on coding agents, engineering setups, harnesses/scaffolding, and how developers use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · High-Level Overview · lines 7–7

> **Frank Coyle**, an educator at UC Berkeley with 30–35 years in computer science and an early background in neuroscience, argues that combining probabilistic LLMs/agents with formal **ontologies** (**neurosymbolic AI**) gives agentic systems necessary guardrails [​[00:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=12)], [​[00:20](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=20)], [​[01:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=104)], [​[04:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=252)], [​[04:54](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=294)]. Rather than treating model "hallucinations" purely as an accident, he views probabilistic generation alongside structured domain rules—via graphs, **RDFS**, and **OWL**—as a way to keep loops grounded, catch invalid states or side effects, and build reliable domain software [​[04:54](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=294)], [​[09:24](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=564)], [​[13:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=825)], [​[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].

### Evidence r03

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 1. Coding Agents, Loops & How to Use AI for Coding · lines 13–13

> - **Agentic loops and their risks:** Coyle connects agent loops back to Böhm–Jacopini structured programming (sequence, conditionals, iteration/loops), noting that while loops unlock general computation, unconstrained loops can hit infinite cycles, drift off course, and burn tokens/money [​[12:33](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=753)], [​[13:01](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=781)], [​[13:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=825)].

### Evidence r04

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 1. Coding Agents, Loops & How to Use AI for Coding · lines 15–15

> - **Reading and manipulating generated code:** Coyle remarks that fewer people hand-write Python from scratch the old way, yet developers still need to inspect what agents/models produce, step in, and manipulate the code rather than blindly accepting outputs [​[14:28](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=868)].

### Evidence r05

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 1. Coding Agents, Loops & How to Use AI for Coding · lines 17–17

> - **Making by doing (and handwriting to learn):** Drawing on Sister Corita Kent and John Cage ("nothing is a mistake—there is no win, no fail, there's only make") as well as neuroscience/cognitive science, he urges builders to make things hands-on and use pen-and-paper note-taking/diagramming rather than only typing to deepen learning and retention [​[01:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=62)], [​[01:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=82)], [​[01:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=104)], [​[01:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=113)].

### Evidence r06

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding · lines 22–22

> - **LLMs propose tool calls; harnesses execute and validate:** Coyle walks through a `while True` agent loop (using a Claude-style tool-use flow) where the LLM cannot directly execute external actions itself—it predicts next tokens and emits tool parameters with a `stop_reason` indicating tool use, while the surrounding harness/client executes the tool and checks whether the result is reasonable before continuing or escalating to a human in the loop [​[14:40](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=880)], [​[15:16](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=916)], [​[16:08](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=968)], [​[17:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1043)].

### Evidence r07

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding · lines 24–24

> - **Pydantic + Ontologies + Pure/Controlled Side Effects:** Coyle summarizes a practical scaffolding pattern:

### Evidence r08

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding · lines 26–26

>     - **Pydantic at the door:** Enforce type validation on inputs/parameters in Python rather than relying on dynamic/unstructured types alone [​[17:46](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1066)], [​[18:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1094)].

### Evidence r09

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding · lines 28–28

>     - **Ontologies at the ledger:** Validate domain constraints and inferences against structured entity-relationship models [​[18:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1094)], [​[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].

### Evidence r10

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding · lines 30–30

>     - **Pure/guarded side effects:** Keep agent reasoning/steps as free of premature side effects as possible so changes only commit after checks pass [​[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103)].

### Evidence r11

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · lines 35–35

> - **Top-down, bottom-up, and reusing existing schemas:** Coyle traces ontologies from Aristotle and Gruber's formal shared conceptualization to graph representations built top-down with domain experts or bottom-up from observed events/interactions—and advises reusing established vocabularies/taxonomies (such as `schema.org`, FOAF, Dublin Core, or DBpedia) instead of starting from scratch [​[03:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=192)], [​[03:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=222)], [​[06:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=381)], [​[08:01](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=481)], [​[08:16](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=496)].

### Evidence r12

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · lines 37–37

> - **Concrete errors ontologies catch:** Using RDFS/OWL constructs (such as domain/range inferences, transitive properties, functional/cardinality constraints, disjoint classes, and allowed value sets), systems can catch errors that are easy to miss in free text—such as issuing a second refund on the same order, sending a payout to a support rep instead of a buyer (disjoint classes), or inventing a non-existent status like `"probably shipped"` instead of allowed values (`paid`, `shipped`, `refunded`) [​[09:59](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=599)], [​[10:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=649)], [​[18:57](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1137)], [​[19:11](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1151)], [​[19:34](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1174)].

### Evidence r14

[[AI Engineer - Raw/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · 3. Domain Modeling & Ontologies (RDFS, OWL & Existing Taxonomies) · lines 44–44

> This video directly covers Frank Coyle's perspective on combining agent loops and harnesses with ontologies and type/domain validation to constrain probabilistic model behavior.

### Evidence s01

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Overview · lines 20–20

> A neurosymbolic framing of agent reliability: let probabilistic models propose actions, but validate inputs, domain states, inferences, and side effects through types, ontologies, and controlled harnesses.

### Evidence s02

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Central claim · lines 24–24

> Ontologies provide domain-level guardrails that language models cannot guarantee alone, making agent loops safer by ruling out invalid entities, states, relationships, and effects.

### Evidence s03

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Harness separation:** the model proposes tool calls; the surrounding client executes, validates, and decides whether to continue or escalate.

### Evidence s04

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Pydantic at the door:** validate structured inputs and parameters.

### Evidence s05

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Ontology at the ledger:** check domain relations, allowed values, cardinality, and inferences.

### Evidence s06

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Guarded effects:** defer or restrict side effects until required checks pass.

### Evidence s07

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Reusable schemas:** extend established vocabularies before inventing a new ontology.

### Evidence s08

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Evidence and examples · lines 36–36

> - Domain/range, disjoint-class, and allowed-value rules catch incorrect recipients, duplicate refunds, and invented statuses.

### Evidence s09

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Evidence and examples · lines 37–37

> - A while-loop agent pattern makes the harness—not the model—the executor of real-world actions.

### Evidence s10

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Evidence and examples · lines 38–38

> - Ontologies can be designed top-down with experts or bottom-up from observed events.

### Evidence s11

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Practical implications · lines 42–42

> Use formal domain constraints wherever invalid actions carry real cost. Combine type validation, semantic checks, and effect controls rather than relying on free-text prompts.

### Evidence s12

[[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|Source note]] · Limitations and open questions · lines 46–46

> Ontology design can be expensive and requires domain stewardship. It does not remove the need for operational safeguards, evidence, and human accountability.

<!-- kg-data
{
  "id": "coyle-agentic-ontologies",
  "raw": "Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley.md",
  "title": "Why Agentic Systems Need Ontologies",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=Sir59K8ZDPU",
  "published": "2026-07-23",
  "entities": {
    "frank-coyle": [
      "Frank Coyle",
      "person",
      "UC Berkeley educator and speaker on formal guardrails for agentic systems."
    ],
    "coyle-ontologies-talk": [
      "Why Agentic Systems Need Ontologies",
      "artifact",
      "Talk describing formal domain rules and effect controls around probabilistic agents."
    ],
    "neurosymbolic-agent-scaffolding": [
      "Neurosymbolic agent scaffolding",
      "method",
      "Use probabilistic proposals together with symbolic data types and domain constraints."
    ],
    "structured-program-control": [
      "Structured control flow",
      "concept",
      "Sequence, branching, and iteration used to express process behavior."
    ],
    "unbounded-agent-loop": [
      "Unbounded agent loop",
      "problem",
      "A loop has inadequate stopping rules and can run excessively or drift from the task."
    ],
    "harness-mediated-tool-loop": [
      "Harness-mediated tool use",
      "process",
      "Model proposes an external tool call and the client checks, executes, and evaluates it before continuing."
    ],
    "coyle-tool-proposal": [
      "Propose a structured tool action",
      "step",
      "Model emits tool parameters and a tool-use indicator."
    ],
    "coyle-validate-tool-input": [
      "Validate tool input types",
      "step",
      "Check structured parameters before the operation proceeds."
    ],
    "coyle-validate-domain-state": [
      "Validate domain state and proposed effect",
      "step",
      "Check allowed states, entities, relations, and effects before committing a protected change."
    ],
    "coyle-execute-tool": [
      "Execute allowed external action",
      "step",
      "Harness calls the tool within the permitted side-effect boundary."
    ],
    "coyle-check-tool-result": [
      "Check tool result",
      "step",
      "Judge whether the result is reasonable and suitable as subsequent model context."
    ],
    "coyle-escalate-tool-result": [
      "Escalate unsafe or uncertain tool use",
      "step",
      "Route blocked or uncertain decisions for human involvement."
    ],
    "tool-input-type-validation": [
      "Tool input type validation",
      "method",
      "Check required fields and parameter types at the tool boundary."
    ],
    "pydantic": [
      "Pydantic",
      "implementation",
      "Python validation library mentioned for checking structured data."
    ],
    "semantic-domain-validation": [
      "Semantic domain validation",
      "method",
      "Check a proposed assertion or action against modeled domain constraints and inferences."
    ],
    "guarded-external-effect": [
      "Guarded external effect",
      "rule",
      "Delay or restrict irreversible writes or other side effects until required conditions pass."
    ],
    "rdfs": [
      "RDFS",
      "technology",
      "RDF Schema vocabulary for describing classes, properties, domains, and ranges."
    ],
    "owl": [
      "OWL",
      "technology",
      "Web Ontology Language used to express formal domain axioms and constraints."
    ],
    "domain-ontology-top-down": [
      "Top-down ontology design",
      "method",
      "Build a domain model with experts and an explicit domain vocabulary."
    ],
    "domain-ontology-bottom-up": [
      "Bottom-up ontology design",
      "method",
      "Induce categories and relationships from observed events and interactions."
    ],
    "ontology-vocabulary-reuse": [
      "Ontology vocabulary reuse",
      "method",
      "Extend a suitable shared vocabulary rather than creating all names and structures from scratch."
    ],
    "duplicate-refund-rule": [
      "Duplicate refund rule",
      "rule",
      "A business constraint that prevents issuing another refund on an already refunded order."
    ],
    "order-status-value-rule": [
      "Allowed order status rule",
      "rule",
      "Restrict status to the stated set of business values."
    ],
    "payout-recipient-rule": [
      "Authorized payout recipient rule",
      "rule",
      "Require a recipient to have the allowed buyer role rather than a disallowed support role."
    ],
    "manual-diagram-learning": [
      "Learning by modeling and handwriting",
      "method",
      "Build, sketch, and write to reinforce learning and retention."
    ]
  },
  "claims": [
    [
      "frank-coyle",
      "author_of",
      "coyle-ontologies-talk",
      "reported",
      [
        "r01",
        "r02"
      ]
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "neurosymbolic-agent-scaffolding",
      "proposal",
      [
        "r02",
        "r07",
        "r14",
        "s01"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "uses",
      "formal-domain-ontology",
      "definition",
      [
        "r02",
        "r07",
        "r09",
        "s02",
        "s05"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "implements",
      "harness-mediated-tool-loop",
      "description",
      [
        "r06",
        "r07",
        "s03",
        "s09"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "applies",
      "tool-input-type-validation",
      "recommendation",
      [
        "r07",
        "r08",
        "s04",
        "s11"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "applies",
      "semantic-domain-validation",
      "recommendation",
      [
        "r07",
        "r09",
        "r12",
        "s05",
        "s11"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "applies",
      "guarded-external-effect",
      "recommendation",
      [
        "r07",
        "r10",
        "s06",
        "s11"
      ]
    ],
    [
      "neurosymbolic-agent-scaffolding",
      "has_constraint",
      "ontology-stewardship-cost",
      "uncertain",
      [
        "s12"
      ]
    ],
    [
      "agent-execution-loop",
      "uses",
      "structured-program-control",
      "description",
      [
        "r03"
      ],
      {
        "components": [
          "sequence",
          "conditional branching",
          "iteration"
        ],
        "attribution": "Coyle connects the loop to Böhm–Jacopini structured programming."
      }
    ],
    [
      "coyle-ontologies-talk",
      "warns_about",
      "unbounded-agent-loop",
      "description",
      [
        "r03"
      ],
      {
        "failure_modes": [
          "unending cycles",
          "drift",
          "excess token or financial cost"
        ]
      }
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "human-code-review",
      "recommendation",
      [
        "r04"
      ],
      {
        "scope": "Understand and modify generated Python code when needed."
      }
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "manual-diagram-learning",
      "recommendation",
      [
        "r05"
      ]
    ],
    [
      "pydantic",
      "implements",
      "tool-input-type-validation",
      "illustration",
      [
        "r08",
        "s04"
      ]
    ],
    [
      "coyle-validate-tool-input",
      "applies",
      "tool-input-type-validation",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "coyle-validate-domain-state",
      "applies",
      "semantic-domain-validation",
      "recommendation",
      [
        "r09"
      ]
    ],
    [
      "coyle-execute-tool",
      "has_constraint",
      "guarded-external-effect",
      "recommendation",
      [
        "r10"
      ]
    ],
    [
      "coyle-check-tool-result",
      "produces",
      "agent-verification-feedback",
      "description",
      [
        "r06",
        "s03"
      ]
    ],
    [
      "coyle-escalate-tool-result",
      "triggers",
      "review-escalation",
      "description",
      [
        "r06",
        "s03"
      ]
    ],
    [
      "formal-domain-ontology",
      "uses",
      "rdfs",
      "description",
      [
        "r02",
        "r12"
      ],
      {
        "features": "Domain and range axioms can support type inference."
      }
    ],
    [
      "formal-domain-ontology",
      "uses",
      "owl",
      "description",
      [
        "r02",
        "r12"
      ],
      {
        "features": "Properties, disjointness, cardinality, and enumerations can express semantic rules. Operational rejection depends on applying the constraints in the harness."
      }
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "domain-ontology-top-down",
      "description",
      [
        "r11",
        "s10"
      ]
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "domain-ontology-bottom-up",
      "description",
      [
        "r11",
        "s10"
      ]
    ],
    [
      "coyle-ontologies-talk",
      "proposes",
      "ontology-vocabulary-reuse",
      "recommendation",
      [
        "r11",
        "s07"
      ],
      {
        "examples": [
          "schema.org",
          "FOAF",
          "Dublin Core",
          "DBpedia"
        ]
      }
    ],
    [
      "semantic-domain-validation",
      "enforces",
      "duplicate-refund-rule",
      "illustration",
      [
        "r12",
        "s08"
      ]
    ],
    [
      "semantic-domain-validation",
      "enforces",
      "payout-recipient-rule",
      "illustration",
      [
        "r12",
        "s08"
      ]
    ],
    [
      "semantic-domain-validation",
      "enforces",
      "order-status-value-rule",
      "illustration",
      [
        "r12",
        "s08"
      ],
      {
        "allowed_in_example": [
          "paid",
          "shipped",
          "refunded"
        ],
        "invalid_example": "probably shipped"
      }
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-tool-proposal",
      "description",
      [
        "r06"
      ]
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-validate-tool-input",
      "description",
      [
        "r07",
        "r08"
      ]
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-validate-domain-state",
      "description",
      [
        "r07",
        "r09",
        "r10"
      ]
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-execute-tool",
      "description",
      [
        "r06",
        "r10"
      ]
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-check-tool-result",
      "description",
      [
        "r06"
      ]
    ],
    [
      "harness-mediated-tool-loop",
      "has_step",
      "coyle-escalate-tool-result",
      "description",
      [
        "r06"
      ]
    ],
    [
      "coyle-tool-proposal",
      "precedes",
      "coyle-validate-tool-input",
      "description",
      [
        "r06",
        "r08"
      ],
      {
        "workflow": "harness-mediated-tool-loop"
      }
    ],
    [
      "coyle-execute-tool",
      "precedes",
      "coyle-check-tool-result",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "harness-mediated-tool-loop"
      }
    ],
    [
      "coyle-validate-tool-input",
      "branches_to",
      "coyle-validate-domain-state",
      "description",
      [
        "r07",
        "r08",
        "r09"
      ],
      {
        "workflow": "harness-mediated-tool-loop",
        "condition": "The input has the required types."
      }
    ],
    [
      "coyle-validate-domain-state",
      "branches_to",
      "coyle-execute-tool",
      "description",
      [
        "r09",
        "r10"
      ],
      {
        "workflow": "harness-mediated-tool-loop",
        "condition": "Applicable constraints pass and authorize the effect."
      }
    ],
    [
      "coyle-check-tool-result",
      "branches_to",
      "coyle-escalate-tool-result",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "harness-mediated-tool-loop",
        "condition": "The result is unreasonable or needs a human decision."
      }
    ],
    [
      "coyle-check-tool-result",
      "repeats",
      "coyle-tool-proposal",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "harness-mediated-tool-loop",
        "condition": "Tool result is suitable as further model context and the task continues."
      }
    ]
  ],
  "dispositions": {
    "r13": [
      "metadata",
      "Direct link to the talk."
    ],
    "s13": [
      "navigation",
      "Topic-index links."
    ],
    "s14": [
      "navigation",
      "Topic-index links."
    ],
    "s15": [
      "navigation",
      "Topic-index links."
    ]
  },
  "raw_sha256": "a2013ff3d3079dfcb5e4074cf02ce4a4f710868ad1cf9f52ff330a3f9ab7897c",
  "summary_sha256": "99f0f339953f4577f37f0370d05b541329de14c93258fd854350f578a9231fc0"
}
-->
