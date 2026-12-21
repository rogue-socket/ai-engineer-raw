---
type: kg-source
kg_id: schroeder-domain-specific-agents-2026
document_key: "youtube:spNAUEgq_A8"
raw_sha256: 43110ba3b40b543b8c3fcc90f24500e40768f5472aa43ccfa210169f7cab5458
summary_sha256: f8957fc99f305ced176d71b97875764958ed940cb2eb5b0eacf79c296af9c6a4
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-design", "topic/agent-safety", "topic/orchestration"]
source_url: "https://www.youtube.com/watch?v=spNAUEgq_A8"
published: "2026-06-29"
---
# The Future Is Domain-Specific Agents

[[AI Engineer - Raw/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Raw note]] · [[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Structured note]]

[Published source](https://www.youtube.com/watch?v=spNAUEgq_A8)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/justin-schroeder|Justin Schroeder]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] · proposal · [[#Evidence r02|r02]] [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-333453b22b25
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/coordinator-agent|Coordinator agent]] · proposal · role = Retains the full objective and dispatches local requests. · [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-db89fe1b0af6
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · proposal · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-35eac7a689fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-business-operation|Bounded business operation]] · proposal · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-7cef1210872b
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · proposal · [[#Evidence r04|r04]] ^a-0908386a0db2
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-local-context|Local agent context]] · proposal · claim = Narrower relevant context can reduce token use and allow evaluating a cheaper model. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-abc58cbb1a2c
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/authorized-toolset|Authorized toolset]] · proposal · [[#Evidence r04|r04]] [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-a5e6f4788b98
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-hook|Execution hook]] · proposal · effect = Attach context or run required operations at lifecycle points. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-63d0433f9159
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-rule|Runtime rule]] · proposal · scope = Validation, stopping, execution limits, recovery, and turn inspection. · [[#Evidence r04|r04]] [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-3bc107091363
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · proposal · [[#Evidence r06|r06]] ^a-eb1128ea55f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-artifact-storage|Agent artifact storage]] · proposal · [[#Evidence r06|r06]] ^a-16fddc692a8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/bounded-business-operation|Bounded business operation]] · proposal · interface = Callable tool for a coordinator or another specialist. · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-a3ece38fb802
- [[AI Engineer - Knowledge Graph/Graph/Entities/gmail-specialist|Gmail specialist]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · illustration · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-dc544c59419d
- [[AI Engineer - Knowledge Graph/Graph/Entities/gmail-specialist|Gmail specialist]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-local-context|Local agent context]] · illustration · inputs = Focused request and relevant inbox evidence. · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-a91040989d4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/salesforce-specialist|Salesforce specialist]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-140da04f0427
- [[AI Engineer - Knowledge Graph/Graph/Entities/workspace-specialist|Google Workspace specialist]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-65d21133b5cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-2c9e83264914
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-data-retrieval-step|Retrieve sales data]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-43705e404f42
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-be8d45b0712b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-data-retrieval-step|Retrieve sales data]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/salesforce-specialist|Salesforce specialist]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-d4271b8591bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-data-retrieval-step|Retrieve sales data]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-results|Sales results]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-d459af0de7b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-data-retrieval-step|Retrieve sales data]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-5515b8a48361
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/workspace-specialist|Google Workspace specialist]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-87de825a5175
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-results|Sales results]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-6338e777e28e
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet|Sales spreadsheet]] · illustration · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-718031c50644
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-delegation-contract|Agent delegation contract]] · recommendation · [[#Evidence s06|s06]] ^a-b93c338b936b
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-success-rate|Task success rate]] · recommendation · [[#Evidence s06|s06]] ^a-07255bd8c051
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-retry-count|Agent retry count]] · recommendation · [[#Evidence s06|s06]] ^a-3c664d94b1ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · recommendation · condition = Use end-to-end cost including coordination, not specialist model price alone. · [[#Evidence s06|s06]] ^a-743518ce2e8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agents-cost-claims|Schroeder’s scoped-agent efficiency claims]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/justin-schroeder|Justin Schroeder]] · reported · [[#Evidence r02|r02]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-43e62f2c9568
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agents-cost-claims|Schroeder’s scoped-agent efficiency claims]] **has value** 80 % token efficiency · reported · bound = More than · baseline = Unspecified · scope = Some internally scoped tasks · [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-d0ac71215660
- [[AI Engineer - Knowledge Graph/Graph/Entities/standard-agents-cost-claims|Schroeder’s scoped-agent efficiency claims]] **has value** 137 × · reported · measurement = Speaker's model-cost comparison · limit = Workload and matched success rates unspecified · [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-d5d48f80debe

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification or citation retained with the source.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-333453b22b25|a-333453b22b25]] [[#^a-43e62f2c9568|a-43e62f2c9568]]
- r03 · Raw 5–5 · Opening · metadata · Classification or citation retained with the source.
- r04 · Raw 9–9 · 1. Design around the business operation · [[#Evidence r04|evidence]] for [[#^a-333453b22b25|a-333453b22b25]] [[#^a-35eac7a689fe|a-35eac7a689fe]] [[#^a-7cef1210872b|a-7cef1210872b]] [[#^a-0908386a0db2|a-0908386a0db2]] [[#^a-abc58cbb1a2c|a-abc58cbb1a2c]] [[#^a-a5e6f4788b98|a-a5e6f4788b98]] [[#^a-3bc107091363|a-3bc107091363]]
- r05 · Raw 13–13 · 2. Keep the request and authority narrow · [[#Evidence r05|evidence]] for [[#^a-db89fe1b0af6|a-db89fe1b0af6]] [[#^a-abc58cbb1a2c|a-abc58cbb1a2c]] [[#^a-dc544c59419d|a-dc544c59419d]] [[#^a-a91040989d4e|a-a91040989d4e]]
- r06 · Raw 17–17 · 3. Package the machinery with the agent · [[#Evidence r06|evidence]] for [[#^a-a5e6f4788b98|a-a5e6f4788b98]] [[#^a-63d0433f9159|a-63d0433f9159]] [[#^a-3bc107091363|a-3bc107091363]] [[#^a-eb1128ea55f0|a-eb1128ea55f0]] [[#^a-16fddc692a8d|a-16fddc692a8d]] [[#^a-a3ece38fb802|a-a3ece38fb802]] [[#^a-140da04f0427|a-140da04f0427]] [[#^a-65d21133b5cf|a-65d21133b5cf]] [[#^a-2c9e83264914|a-2c9e83264914]] [[#^a-43705e404f42|a-43705e404f42]] [[#^a-be8d45b0712b|a-be8d45b0712b]] [[#^a-d4271b8591bc|a-d4271b8591bc]] [[#^a-d459af0de7b3|a-d459af0de7b3]] [[#^a-5515b8a48361|a-5515b8a48361]] [[#^a-87de825a5175|a-87de825a5175]] [[#^a-6338e777e28e|a-6338e777e28e]] [[#^a-718031c50644|a-718031c50644]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-333453b22b25|a-333453b22b25]] [[#^a-db89fe1b0af6|a-db89fe1b0af6]] [[#^a-35eac7a689fe|a-35eac7a689fe]] [[#^a-7cef1210872b|a-7cef1210872b]] [[#^a-abc58cbb1a2c|a-abc58cbb1a2c]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-abc58cbb1a2c|a-abc58cbb1a2c]] [[#^a-dc544c59419d|a-dc544c59419d]] [[#^a-a91040989d4e|a-a91040989d4e]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-a5e6f4788b98|a-a5e6f4788b98]] [[#^a-63d0433f9159|a-63d0433f9159]] [[#^a-3bc107091363|a-3bc107091363]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-a3ece38fb802|a-a3ece38fb802]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-140da04f0427|a-140da04f0427]] [[#^a-65d21133b5cf|a-65d21133b5cf]] [[#^a-2c9e83264914|a-2c9e83264914]] [[#^a-43705e404f42|a-43705e404f42]] [[#^a-be8d45b0712b|a-be8d45b0712b]] [[#^a-d4271b8591bc|a-d4271b8591bc]] [[#^a-d459af0de7b3|a-d459af0de7b3]] [[#^a-5515b8a48361|a-5515b8a48361]] [[#^a-87de825a5175|a-87de825a5175]] [[#^a-6338e777e28e|a-6338e777e28e]] [[#^a-718031c50644|a-718031c50644]] [[#^a-43e62f2c9568|a-43e62f2c9568]] [[#^a-d0ac71215660|a-d0ac71215660]] [[#^a-d5d48f80debe|a-d5d48f80debe]]
- s06 · Structured 35–35 · Practical implications · [[#Evidence s06|evidence]] for [[#^a-b93c338b936b|a-b93c338b936b]] [[#^a-07255bd8c051|a-07255bd8c051]] [[#^a-3c664d94b1ba|a-3c664d94b1ba]] [[#^a-743518ce2e8d|a-743518ce2e8d]]
- s07 · Structured 39–39 · Evidence limits · [[#Evidence s07|evidence]] for [[#^a-2c9e83264914|a-2c9e83264914]] [[#^a-43e62f2c9568|a-43e62f2c9568]] [[#^a-d0ac71215660|a-d0ac71215660]] [[#^a-d5d48f80debe|a-d5d48f80debe]]
- s08 · Structured 43–43 · Knowledge graph · navigation · Existing article or concept navigation.
- s09 · Structured 44–44 · Knowledge graph · navigation · Existing article or concept navigation.
- s10 · Structured 45–45 · Knowledge graph · navigation · Existing article or concept navigation.
- s11 · Structured 46–46 · Knowledge graph · navigation · Existing article or concept navigation.
- s12 · Structured 47–47 · Knowledge graph · navigation · Existing article or concept navigation.
- s13 · Structured 51–51 · Source · metadata · Classification or citation retained with the source.

### Evidence r02

[[AI Engineer - Raw/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Opening · lines 3–3

> **Source** — [The Future Is Domain-Specific Agents](https://www.youtube.com/watch?v=spNAUEgq_A8), presented by Justin Schroeder (Standard Agents) at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-06-29 UTC (30m 38s).

### Evidence r04

[[AI Engineer - Raw/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · 1. Design around the business operation · lines 9–9

> Integrating a model into a real workflow involves recovery, validation, stopping rules, and inspection of each turn. Tools and skills add capabilities to an existing agent. Schroeder proposes moving distinct responsibilities into agents with their own model, system prompt, tools, and task history. [05:16](https://youtu.be/spNAUEgq_A8?t=316) · [13:27](https://youtu.be/spNAUEgq_A8?t=807)

### Evidence r05

[[AI Engineer - Raw/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · 2. Keep the request and authority narrow · lines 13–13

> A coordinator sends a specific question to a Gmail specialist. The specialist searches with its local context and returns the relevant facts. Schroeder argues that the smaller information and action surface can reduce token use, make permissions easier to review, and let cheaper models handle some operations. [16:37](https://youtu.be/spNAUEgq_A8?t=997) · [19:30](https://youtu.be/spNAUEgq_A8?t=1170)

### Evidence r06

[[AI Engineer - Raw/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · 3. Package the machinery with the agent · lines 17–17

> The proposed bundle includes callable tools, hooks that run at defined points, rules for limits and validation, and a filesystem and sandbox for artifacts and code. A tool can also delegate to another agent. In the Salesforce example, one specialist retrieves sales data and delegates spreadsheet creation to a Google Workspace specialist. [24:16](https://youtu.be/spNAUEgq_A8?t=1456) · [26:54](https://youtu.be/spNAUEgq_A8?t=1614) · [28:02](https://youtu.be/spNAUEgq_A8?t=1682)

### Evidence s01

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Overview · lines 21–21

> Schroeder proposes composing business workflows from agents that each own a bounded operation. The coordinator retains the overall objective. A specialist handles one part with its own tools, state, model, and rules, then returns a result for the next decision.

### Evidence s02

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 25–25

> - **Local context and model choice.** A Gmail specialist can answer a focused request using the relevant inbox evidence and its own instructions. The smaller context makes it possible to test whether a lower-cost model meets that operation’s quality bar. [16:37](https://youtu.be/spNAUEgq_A8?t=997)

### Evidence s03

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Enforced boundaries.** Tools define the actions a specialist can take. Runtime rules set validation, stop conditions, and execution limits. Hooks can add context or run required operations at predictable points. [Standard Agent Specification](https://standardagentspec.org/) · [Hooks documentation](https://standardagents.ai/docs/core-concepts/hooks)

### Evidence s04

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Composition and portability.** An agent can expose a bounded operation as a tool for its caller, including a coordinator or another specialist. Packaging the behavior and runtime requirements makes the specialist easier to reuse. [28:02](https://youtu.be/spNAUEgq_A8?t=1682) · [Standard Agent Specification](https://standardagentspec.org/)

### Evidence s05

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Evidence and examples · lines 31–31

> Schroeder illustrates delegation with a Salesforce specialist that retrieves sales results and a Google Workspace specialist that prepares the spreadsheet. He also reports more than 80% token efficiency on some internally scoped tasks and cites a 137× model-cost comparison. [16:37](https://youtu.be/spNAUEgq_A8?t=997) · [28:02](https://youtu.be/spNAUEgq_A8?t=1682)

### Evidence s06

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Practical implications · lines 35–35

> Define the inputs, expected result, and permitted actions for each handoff. Measure the full workflow’s success rate, retries, and cost per completed task so a cheap specialist can be evaluated alongside coordination costs.

### Evidence s07

[[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Source note]] · Evidence limits · lines 39–39

> The Salesforce flow is illustrative. The token-efficiency figure has an unspecified baseline, and the model-cost comparison omits workload and matched success rates. Treat the numbers as speaker-reported observations. [AI Engineer’s transcript](https://ai.engineer/talks/spNAUEgq_A8-future-is-domain-specific-agents)

<!-- kg-data
{
  "id": "schroeder-domain-specific-agents-2026",
  "raw": "The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents.md",
  "title": "The Future Is Domain-Specific Agents",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=spNAUEgq_A8",
  "published": "2026-06-29",
  "entities": {
    "justin-schroeder": [
      "Justin Schroeder",
      "person",
      "Standard Agents speaker proposing agent composition around bounded operations."
    ],
    "domain-specialist-agent": [
      "Domain-specialist agent",
      "agent",
      "An agent responsible for a narrow business operation with its own context and authorized capabilities."
    ],
    "coordinator-agent": [
      "Coordinator agent",
      "role",
      "The role retaining the overall objective and delegating portions of it to specialists."
    ],
    "execution-hook": [
      "Execution hook",
      "rule",
      "An operation triggered at a defined point in an agent lifecycle."
    ],
    "authorized-toolset": [
      "Authorized toolset",
      "artifact",
      "The action interfaces an agent may invoke under its assigned capabilities."
    ],
    "sandbox": [
      "Execution sandbox",
      "environment",
      "An isolated runtime limiting the execution environment and access to resources."
    ],
    "agent-artifact-storage": [
      "Agent artifact storage",
      "artifact",
      "A filesystem or equivalent storage retaining agent-generated artifacts."
    ],
    "runtime-rule": [
      "Runtime rule",
      "rule",
      "An executable constraint for how an agent may act, validate, or terminate."
    ],
    "bounded-business-operation": [
      "Bounded business operation",
      "task",
      "A local business objective with explicit action scope and expected output."
    ],
    "domain-agent-composition": [
      "Domain-agent composition",
      "process",
      "Coordinate bounded specialists as callable units in a larger workflow."
    ],
    "agent-local-context": [
      "Local agent context",
      "artifact",
      "The task history and inputs visible to one specialist for its local operation."
    ],
    "gmail-specialist": [
      "Gmail specialist",
      "agent",
      "Illustrative domain agent that searches email for a focused request."
    ],
    "salesforce-specialist": [
      "Salesforce specialist",
      "agent",
      "Illustrative agent that retrieves sales information in a bounded operation."
    ],
    "workspace-specialist": [
      "Google Workspace specialist",
      "agent",
      "Illustrative agent that turns the retrieved information into a spreadsheet."
    ],
    "sales-to-spreadsheet-workflow": [
      "Sales-to-spreadsheet workflow",
      "process",
      "Illustration delegating sales retrieval and spreadsheet preparation to separate specialists."
    ],
    "sales-data-retrieval-step": [
      "Retrieve sales data",
      "step",
      "Ask the Salesforce specialist to retrieve sales results."
    ],
    "sales-spreadsheet-step": [
      "Prepare sales spreadsheet",
      "step",
      "Delegate spreadsheet creation to the Google Workspace specialist."
    ],
    "sales-results": [
      "Sales results",
      "artifact",
      "Structured information retrieved from Salesforce in the example."
    ],
    "sales-spreadsheet": [
      "Sales spreadsheet",
      "artifact",
      "The Google Workspace specialist’s output in the illustrative workflow."
    ],
    "agent-delegation-contract": [
      "Agent delegation contract",
      "artifact",
      "A handoff specifying inputs, permitted actions, and expected result for a bounded operation."
    ],
    "agent-retry-count": [
      "Agent retry count",
      "metric",
      "Number of retry attempts in a specified workflow."
    ],
    "standard-agents-cost-claims": [
      "Schroeder’s scoped-agent efficiency claims",
      "result",
      "Speaker-reported token-efficiency and model-cost figures with missing benchmark controls."
    ]
  },
  "claims": [
    [
      "justin-schroeder",
      "proposes",
      "domain-agent-composition",
      "proposal",
      [
        "r02",
        "r04",
        "s01"
      ]
    ],
    [
      "domain-agent-composition",
      "uses",
      "coordinator-agent",
      "proposal",
      [
        "r05",
        "s01"
      ],
      {
        "role": "Retains the full objective and dispatches local requests."
      }
    ],
    [
      "domain-agent-composition",
      "uses",
      "domain-specialist-agent",
      "proposal",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "domain-specialist-agent",
      "addresses",
      "bounded-business-operation",
      "proposal",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "domain-specialist-agent",
      "uses",
      "agent-prompt",
      "proposal",
      [
        "r04"
      ]
    ],
    [
      "domain-specialist-agent",
      "uses",
      "agent-local-context",
      "proposal",
      [
        "r04",
        "r05",
        "s01",
        "s02"
      ],
      {
        "claim": "Narrower relevant context can reduce token use and allow evaluating a cheaper model."
      }
    ],
    [
      "domain-specialist-agent",
      "has_part",
      "authorized-toolset",
      "proposal",
      [
        "r04",
        "r06",
        "s03"
      ]
    ],
    [
      "domain-specialist-agent",
      "has_part",
      "execution-hook",
      "proposal",
      [
        "r06",
        "s03"
      ],
      {
        "effect": "Attach context or run required operations at lifecycle points."
      }
    ],
    [
      "domain-specialist-agent",
      "has_part",
      "runtime-rule",
      "proposal",
      [
        "r04",
        "r06",
        "s03"
      ],
      {
        "scope": "Validation, stopping, execution limits, recovery, and turn inspection."
      }
    ],
    [
      "domain-specialist-agent",
      "runs_in",
      "sandbox",
      "proposal",
      [
        "r06"
      ]
    ],
    [
      "domain-specialist-agent",
      "uses",
      "agent-artifact-storage",
      "proposal",
      [
        "r06"
      ]
    ],
    [
      "domain-specialist-agent",
      "exposes",
      "bounded-business-operation",
      "proposal",
      [
        "r06",
        "s04"
      ],
      {
        "interface": "Callable tool for a coordinator or another specialist."
      }
    ],
    [
      "gmail-specialist",
      "instance_of",
      "domain-specialist-agent",
      "illustration",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "gmail-specialist",
      "uses",
      "agent-local-context",
      "illustration",
      [
        "r05",
        "s02"
      ],
      {
        "inputs": "Focused request and relevant inbox evidence."
      }
    ],
    [
      "salesforce-specialist",
      "instance_of",
      "domain-specialist-agent",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "workspace-specialist",
      "instance_of",
      "domain-specialist-agent",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-to-spreadsheet-workflow",
      "instance_of",
      "domain-agent-composition",
      "illustration",
      [
        "r06",
        "s05",
        "s07"
      ]
    ],
    [
      "sales-to-spreadsheet-workflow",
      "has_step",
      "sales-data-retrieval-step",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-to-spreadsheet-workflow",
      "has_step",
      "sales-spreadsheet-step",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-data-retrieval-step",
      "invokes",
      "salesforce-specialist",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-data-retrieval-step",
      "produces",
      "sales-results",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-data-retrieval-step",
      "precedes",
      "sales-spreadsheet-step",
      "illustration",
      [
        "r06",
        "s05"
      ],
      {
        "workflow": "sales-to-spreadsheet-workflow"
      }
    ],
    [
      "sales-spreadsheet-step",
      "invokes",
      "workspace-specialist",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-spreadsheet-step",
      "consumes",
      "sales-results",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "sales-spreadsheet-step",
      "produces",
      "sales-spreadsheet",
      "illustration",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "agent-handoff",
      "requires",
      "agent-delegation-contract",
      "recommendation",
      [
        "s06"
      ]
    ],
    [
      "domain-agent-composition",
      "has_metric",
      "task-success-rate",
      "recommendation",
      [
        "s06"
      ]
    ],
    [
      "domain-agent-composition",
      "has_metric",
      "agent-retry-count",
      "recommendation",
      [
        "s06"
      ]
    ],
    [
      "domain-agent-composition",
      "has_metric",
      "per-task-cost",
      "recommendation",
      [
        "s06"
      ],
      {
        "condition": "Use end-to-end cost including coordination, not specialist model price alone."
      }
    ],
    [
      "standard-agents-cost-claims",
      "reported_by",
      "justin-schroeder",
      "reported",
      [
        "r02",
        "s05",
        "s07"
      ]
    ],
    [
      "standard-agents-cost-claims",
      "has_value",
      {
        "value": 80,
        "unit": "% token efficiency",
        "datatype": "integer"
      },
      "reported",
      [
        "s05",
        "s07"
      ],
      {
        "bound": "More than",
        "baseline": "Unspecified",
        "scope": "Some internally scoped tasks"
      }
    ],
    [
      "standard-agents-cost-claims",
      "has_value",
      {
        "value": 137,
        "unit": "×",
        "datatype": "integer"
      },
      "reported",
      [
        "s05",
        "s07"
      ],
      {
        "measurement": "Speaker's model-cost comparison",
        "limit": "Workload and matched success rates unspecified"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "r03": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "s13": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "s08": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s09": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s10": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s11": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s12": [
      "navigation",
      "Existing article or concept navigation."
    ]
  },
  "raw_sha256": "43110ba3b40b543b8c3fcc90f24500e40768f5472aa43ccfa210169f7cab5458",
  "summary_sha256": "f8957fc99f305ced176d71b97875764958ed940cb2eb5b0eacf79c296af9c6a4"
}
-->
