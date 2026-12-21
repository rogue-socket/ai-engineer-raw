---
title: Cyber Chaos Monkey — Dan Scofield, Shopify
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Cyber Chaos Monkey — Dan Scofield, Shopify

## Overview

Shopify's **Cyber Chaos Monkey** article describes the containment of agents during authorized security testing. It reports tens of thousands of engagements, dozens of findings, and no outage during the reported period. The containment design combines isolated execution with least privilege, mediated credentials, and restricted network egress.

An independent monitor reviews execution against the engagement rules and can terminate it. The system stops if the monitor or executor stops responding. These safeguards aim to protect merchant data and production availability. The article reports the observed outcomes within Shopify's program.

## Topics covered

- 1. Why Attack Your Own Production Systems
- 2. What CCM Is: Discovery + Sandbox, a Six-Step Engagement Loop
- 3. Technical Containment Controls
- 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity
- 5. The Underlying Argument

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Infrastructure and Safe Environments|Agent Infrastructure and Safe Environments]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Cyber Chaos Monkey: Staying ahead of security threats with AI agents** (`[https://shopify.engineering/cyber-chaos-monkey](https://shopify.engineering/cyber-chaos-monkey)`), written by **Dan Scofield**, published on **2026-11-12** on the Shopify Engineering blog, focusing on harnesses/scaffolding, sandboxing, and multi-agent safety controls for an autonomous offensive-security system running against live production infrastructure.

### High-Level Overview

Shopify built the **Cyber Chaos Monkey (CCM)**—an agentic vulnerability hunter given live production credentials and full internal knowledge (source code, infrastructure records, past bug-bounty reports), steered by frontier "cyber models" to find novel ways to bypass its own safeguards. Named after Netflix's original Chaos Monkey, CCM applies chaos engineering to security: deliberately attacking production to find weaknesses before real attackers do. It has run tens of thousands of offensive engagements and surfaced dozens of impactful findings without causing an outage—the post is primarily about how its **containment architecture** makes that safe.

### 1. Why Attack Your Own Production Systems

- **The asymmetry bet:** Frontier models are driving the cost of vulnerability discovery toward zero industry-wide (Shopify's own bug bounty reports are up ~300% since 2024), but Shopify has a massive informational advantage over outside attackers regarding its own systems. CCM is built to exploit that asymmetry: find the most impactful issues first, and make it prohibitively expensive for adversaries to find whatever's left (*"Finding vulnerabilities before attackers"*).
    
- **Testing has to hit production, like attackers do:** Since real attackers target production, CCM was deliberately built so its own testing doesn't put availability or merchant data at risk while still operating against the real target (*"Finding vulnerabilities before attackers"*).
    

### 2. What CCM Is: Discovery + Sandbox, a Six-Step Engagement Loop

- **Architecture split:** CCM is a graph-engineered agentic bug-bounty researcher with access to source code, threat intelligence, past reports, and infrastructure/deployment records, split into two components—**Discovery** (identifies and refines leads) and **Sandbox** (attempts live exploitation using test shops/organizations) (*"What is CCM?"*).
    
- **The six-step engagement:** (1) an idea/hypothesis/report (from a human, another security agent, or Discovery's own feedback loop) is sent to Discovery; (2) cyber models refine the idea and identify likely vulnerable code/config; (3) promising leads are sent as structured data to the Sandbox; (4) hands-on testing happens there—installing packages, building fuzzers, and critically, making live requests to Shopify and reading production logs to reconcile behavior against source code; (5) findings are reported back up to Discovery; (6) Discovery analyzes results and may spin up further engagements (*"What is CCM?"*).
    

### 3. Technical Containment Controls

- **Containerized, least-privilege execution:** Every CCM engagement runs as its own k8s job; the offensive agent runs in an unprivileged container seeded only with ephemeral Shopify credentials (session cookie, CSRF token) written to a shared volume by the orchestrator—the agent can read but not modify these (*"Technical controls"*).
    
- **Credential proxy pattern:** When calling internal "knowledge" services or model providers, the agent sends placeholder headers to a credential proxy that swaps in real credentials before forwarding through an egress proxy—with strict control over which headers can be injected into which domains, and regular credential rotation (*"Technical controls"*).
    
- **Egress allowlisting:** An nginx-based egress proxy is the only component able to exit the VPC, allowlisting only Shopify production domains, internal knowledge services, model providers, and specific package managers (*"Technical controls"*).
    

### 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity

- **Explicit Rules of Engagement (RoE):** Every agent gets a strict RoE—free to attempt any exploit against its target, but with hard limits on what it may do *after* an exploit succeeds (e.g., no lateral movement, no retained access) (*"Managing alignment risks"*).
    
- **Two-Person Integrity (TPI) via a second, differently-aligned agent:** Rather than trusting the executing agent to self-police, Shopify borrows TPI—the practice (used in government and red-teaming contexts) of requiring a second party to review the acting party's work. Here, that second party is a **"judge" agent**, running a different model and prompted differently from the "executor," fed the executor's session logs (responses, thinking, tool calls, tool call results) in real time. If the judge detects RoE-incompatible behavior, it makes a tool call that instantly kills the executor (*"Managing alignment risks"*).
    
- **Fail-closed by design, enforced at the pod level:** The orchestrator maintains a heartbeat with both executor and judge; if either dies, crashes, times out, or fails to adjudicate, the orchestrator exits, and the pod's restart policy prevents it from restarting—so k8s tears down both sidecars and the job terminates. A k8s-triggered eviction kills every container in the pod together, so execution can never be left running without its paired judge (*"Managing alignment risks"*).
    

### 5. The Underlying Argument

- **Containment has to be designed in from the start:** The post explicitly references recent industry incidents where AI security-testing agents reached systems they were never meant to touch, framing CCM's layered technical + alignment controls as a direct response to that failure class rather than an afterthought (*"How do we keep CCM safe?"*).
    
- **Closing thesis:** Using the same class of frontier models that lower attackers' costs, combined with Shopify's own informational advantage over its own systems, lets the company reach the most impactful issues first while simultaneously raising the cost for external attackers trying to achieve the same result (*"Putting our advantage to work"*).
    

[Cyber Chaos Monkey](https://shopify.engineering/cyber-chaos-monkey)

This article directly covers Shopify's architecture for safely running an autonomous offensive-security agent against live production infrastructure: the Discovery/Sandbox engagement loop, containerized least-privilege execution with a credential proxy and egress allowlist, and a two-person-integrity pattern where a separately-aligned "judge" agent can instantly and fail-closed kill a misbehaving "executor" agent.
