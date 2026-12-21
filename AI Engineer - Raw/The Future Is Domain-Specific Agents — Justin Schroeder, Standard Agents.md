**Category** — AI Engineering

**Source** — [The Future Is Domain-Specific Agents](https://www.youtube.com/watch?v=spNAUEgq_A8), presented by Justin Schroeder (Standard Agents) at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-06-29 UTC (30m 38s).

**Extraction basis** — [AI Engineer’s talk page and transcript](https://ai.engineer/talks/spNAUEgq_A8-future-is-domain-specific-agents) and the related [Standard Agent Specification](https://standardagentspec.org/).

### 1. Design around the business operation

Integrating a model into a real workflow involves recovery, validation, stopping rules, and inspection of each turn. Tools and skills add capabilities to an existing agent. Schroeder proposes moving distinct responsibilities into agents with their own model, system prompt, tools, and task history. [05:16](https://youtu.be/spNAUEgq_A8?t=316) · [13:27](https://youtu.be/spNAUEgq_A8?t=807)

### 2. Keep the request and authority narrow

A coordinator sends a specific question to a Gmail specialist. The specialist searches with its local context and returns the relevant facts. Schroeder argues that the smaller information and action surface can reduce token use, make permissions easier to review, and let cheaper models handle some operations. [16:37](https://youtu.be/spNAUEgq_A8?t=997) · [19:30](https://youtu.be/spNAUEgq_A8?t=1170)

### 3. Package the machinery with the agent

The proposed bundle includes callable tools, hooks that run at defined points, rules for limits and validation, and a filesystem and sandbox for artifacts and code. A tool can also delegate to another agent. In the Salesforce example, one specialist retrieves sales data and delegates spreadsheet creation to a Google Workspace specialist. [24:16](https://youtu.be/spNAUEgq_A8?t=1456) · [26:54](https://youtu.be/spNAUEgq_A8?t=1614) · [28:02](https://youtu.be/spNAUEgq_A8?t=1682)
