---
type: kg-source
kg_id: shopify-ccm-containment
document_key: "shopify.engineering/cyber-chaos-monkey"
raw_sha256: 386813a31f66e9cf38ab509f04e4ae805d16f19ba5578429d4bc77f4df03c950
summary_sha256: 6189aefbd8bfa0538ecc249cc558300f69f5f6f59e80551c86dbc3dd530a3f89
source_kind: article
tags: ["kg/source", "source/article", "topic/agent-safety", "topic/infrastructure", "topic/verification"]
source_url: "https://shopify.engineering/cyber-chaos-monkey"
published: "2026-11-12"
---
# Cyber Chaos Monkey containment

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Raw note]] · [[AI Engineer - Structured/Cyber Chaos Monkey — Dan Scofield, Shopify|Structured note]]

[Published source](https://shopify.engineering/cyber-chaos-monkey)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/dan-scofield|Dan Scofield]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm-article|Cyber Chaos Monkey]] · reported · [[#Evidence r02|r02]] ^a-fc7b23f3ef91
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify|Shopify]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm-article|Cyber Chaos Monkey]] · reported · [[#Evidence r02|r02]] ^a-95b7d7e89bc8
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify|Shopify]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-8d0083cc3fc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-safe-run-observations|Shopify reported testing run outcomes]] · reported · scope = Shopify self-report over its reported run period. · volume = Tens of thousands of engagements and dozens of findings. · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-be6a451451de
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm-article|Cyber Chaos Monkey]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-bug-report-trend|Shopify bug report volume trend]] · reported · [[#Evidence r04|r04]] ^a-fead54680d5b
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-production-availability|Production availability and merchant-data constraint]] · requirement · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-6b8669c32be3
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] · reported · [[#Evidence r14|r14]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-2deeeb5dbb69
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · reported · scope = Isolation and least-privilege environment, as summarized from raw technical controls. · [[#Evidence s01|s01]] ^a-059fb43ea674
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-mediated-credentials|Mediated agent credentials]] · reported · [[#Evidence s01|s01]] ^a-063d15a352d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-egress-allowlist|Agent job egress allowlist]] · reported · [[#Evidence s01|s01]] ^a-58ef98749fb8
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-engagement-rules|Authorized testing engagement rules]] · reported · [[#Evidence r11|r11]] ^a-d49694f6453f
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-independent-test-monitor|Independent execution monitor]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-person-integrity|Two-person integrity]] · description · scope = Separate model and instructions. Match live execution signals to authorization. · [[#Evidence r12|r12]] [[#Evidence s02|s02]] ^a-d4583255a89e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-independent-test-monitor|Independent execution monitor]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-engagement-rules|Authorized testing engagement rules]] · reported · [[#Evidence r12|r12]] ^a-b8fa387631d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-fail-closed|Fail-closed oversight enforcement]] · reported · [[#Evidence r13|r13]] [[#Evidence s02|s02]] ^a-ee0432dc1516
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-fail-closed|Fail-closed oversight enforcement]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-production-availability|Production availability and merchant-data constraint]] · description · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence s02|s02]] ^a-97199add0c1b
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-independent-test-monitor|Independent execution monitor]] · reported · [[#Evidence r12|r12]] ^a-4adf79cddbbe
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-fail-closed|Fail-closed oversight enforcement]] · reported · [[#Evidence r13|r13]] ^a-cc5bc6305e6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm-article|Cyber Chaos Monkey]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]] · recommendation · scope = Design policy and enforcement before deployment to reduce the chance of out-of-scope effects. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-0869aa43e91f
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] · description · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-e30727f346c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] · description · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-468b25960011
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-deedb2c340f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Both participants are responsive. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-37d3f1e7f4f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Supervisor or worker fails, times out, or loses its health status. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-104dba2d6df6
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Independent evaluation observes a policy violation. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-4b2ef9cf0b5f
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Authorized activity continues under supervision. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-c36b5bc7f8af
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-safe-run-observations|Shopify reported testing run outcomes]] **has value** 0 reported outages · reported · metric = availability outcome · scope = Shopify self-report over the engagements summarized in the article. · [[#Evidence s01|s01]] ^a-0f396b4da0cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-bug-report-trend|Shopify bug report volume trend]] **has value** 300 percent increase · reported · metric = bug bounty report volume · approximate = True · since = 2024 · [[#Evidence r04|r04]] ^a-317ebca2c765

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-fc7b23f3ef91|a-fc7b23f3ef91]] [[#^a-95b7d7e89bc8|a-95b7d7e89bc8]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-8d0083cc3fc7|a-8d0083cc3fc7]] [[#^a-be6a451451de|a-be6a451451de]]
- r04 · Raw 11–11 · 1. Why Attack Your Own Production Systems · [[#Evidence r04|evidence]] for [[#^a-fead54680d5b|a-fead54680d5b]] [[#^a-317ebca2c765|a-317ebca2c765]]
- r05 · Raw 13–13 · 1. Why Attack Your Own Production Systems · [[#Evidence r05|evidence]] for [[#^a-6b8669c32be3|a-6b8669c32be3]]
- r06 · Raw 18–18 · 2. What CCM Is: Discovery + Sandbox, a Six-Step Engagement Loop · out of scope · Operational offensive workflow details. The extraction covers defensive controls and reported outcomes.
- r07 · Raw 20–20 · 2. What CCM Is: Discovery + Sandbox, a Six-Step Engagement Loop · out of scope · Operational offensive workflow details. The extraction covers defensive controls and reported outcomes.
- r08 · Raw 25–25 · 3. Technical Containment Controls · restatement · Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source.
- r09 · Raw 27–27 · 3. Technical Containment Controls · restatement · Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source.
- r10 · Raw 29–29 · 3. Technical Containment Controls · restatement · Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source.
- r11 · Raw 34–34 · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · [[#Evidence r11|evidence]] for [[#^a-d49694f6453f|a-d49694f6453f]]
- r12 · Raw 36–36 · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · [[#Evidence r12|evidence]] for [[#^a-d4583255a89e|a-d4583255a89e]] [[#^a-b8fa387631d4|a-b8fa387631d4]] [[#^a-4adf79cddbbe|a-4adf79cddbbe]] [[#^a-e30727f346c3|a-e30727f346c3]] [[#^a-468b25960011|a-468b25960011]] [[#^a-deedb2c340f3|a-deedb2c340f3]] [[#^a-37d3f1e7f4f6|a-37d3f1e7f4f6]] [[#^a-104dba2d6df6|a-104dba2d6df6]] [[#^a-4b2ef9cf0b5f|a-4b2ef9cf0b5f]] [[#^a-c36b5bc7f8af|a-c36b5bc7f8af]]
- r13 · Raw 38–38 · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · [[#Evidence r13|evidence]] for [[#^a-ee0432dc1516|a-ee0432dc1516]] [[#^a-97199add0c1b|a-97199add0c1b]] [[#^a-cc5bc6305e6d|a-cc5bc6305e6d]] [[#^a-e30727f346c3|a-e30727f346c3]] [[#^a-468b25960011|a-468b25960011]] [[#^a-deedb2c340f3|a-deedb2c340f3]] [[#^a-37d3f1e7f4f6|a-37d3f1e7f4f6]] [[#^a-104dba2d6df6|a-104dba2d6df6]] [[#^a-4b2ef9cf0b5f|a-4b2ef9cf0b5f]] [[#^a-c36b5bc7f8af|a-c36b5bc7f8af]]
- r14 · Raw 43–43 · 5. The Underlying Argument · [[#Evidence r14|evidence]] for [[#^a-2deeeb5dbb69|a-2deeeb5dbb69]] [[#^a-97199add0c1b|a-97199add0c1b]] [[#^a-0869aa43e91f|a-0869aa43e91f]]
- r15 · Raw 45–45 · 5. The Underlying Argument · [[#Evidence r15|evidence]] for [[#^a-0869aa43e91f|a-0869aa43e91f]]
- r16 · Raw 48–48 · 5. The Underlying Argument · metadata · Vault classification and article link.
- r17 · Raw 50–50 · 5. The Underlying Argument · restatement · Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source.
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-8d0083cc3fc7|a-8d0083cc3fc7]] [[#^a-be6a451451de|a-be6a451451de]] [[#^a-2deeeb5dbb69|a-2deeeb5dbb69]] [[#^a-059fb43ea674|a-059fb43ea674]] [[#^a-063d15a352d5|a-063d15a352d5]] [[#^a-58ef98749fb8|a-58ef98749fb8]] [[#^a-0f396b4da0cb|a-0f396b4da0cb]]
- s02 · Structured 15–15 · Overview · [[#Evidence s02|evidence]] for [[#^a-6b8669c32be3|a-6b8669c32be3]] [[#^a-2deeeb5dbb69|a-2deeeb5dbb69]] [[#^a-d4583255a89e|a-d4583255a89e]] [[#^a-ee0432dc1516|a-ee0432dc1516]] [[#^a-97199add0c1b|a-97199add0c1b]]
- s03 · Structured 19–19 · Topics covered · navigation · Section labels and topic navigation.
- s04 · Structured 20–20 · Topics covered · navigation · Section labels and topic navigation.
- s05 · Structured 21–21 · Topics covered · navigation · Section labels and topic navigation.
- s06 · Structured 22–22 · Topics covered · navigation · Section labels and topic navigation.
- s07 · Structured 23–23 · Topics covered · navigation · Section labels and topic navigation.
- s08 · Structured 27–27 · Knowledge graph · navigation · Section labels and topic navigation.

### Evidence r02

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Cyber Chaos Monkey: Staying ahead of security threats with AI agents** (`[https://shopify.engineering/cyber-chaos-monkey](https://shopify.engineering/cyber-chaos-monkey)`), written by **Dan Scofield**, published on **2026-11-12** on the Shopify Engineering blog, focusing on harnesses/scaffolding, sandboxing, and multi-agent safety controls for an autonomous offensive-security system running against live production infrastructure.

### Evidence r03

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · High-Level Overview · lines 7–7

> Shopify built the **Cyber Chaos Monkey (CCM)**—an agentic vulnerability hunter given live production credentials and full internal knowledge (source code, infrastructure records, past bug-bounty reports), steered by frontier "cyber models" to find novel ways to bypass its own safeguards. Named after Netflix's original Chaos Monkey, CCM applies chaos engineering to security: deliberately attacking production to find weaknesses before real attackers do. It has run tens of thousands of offensive engagements and surfaced dozens of impactful findings without causing an outage—the post is primarily about how its **containment architecture** makes that safe.

### Evidence r04

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 1. Why Attack Your Own Production Systems · lines 11–11

> - **The asymmetry bet:** Frontier models are driving the cost of vulnerability discovery toward zero industry-wide (Shopify's own bug bounty reports are up ~300% since 2024), but Shopify has a massive informational advantage over outside attackers regarding its own systems. CCM is built to exploit that asymmetry: find the most impactful issues first, and make it prohibitively expensive for adversaries to find whatever's left (*"Finding vulnerabilities before attackers"*).

### Evidence r05

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 1. Why Attack Your Own Production Systems · lines 13–13

> - **Testing has to hit production, like attackers do:** Since real attackers target production, CCM was deliberately built so its own testing doesn't put availability or merchant data at risk while still operating against the real target (*"Finding vulnerabilities before attackers"*).

### Evidence r11

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · lines 34–34

> - **Explicit Rules of Engagement (RoE):** Every agent gets a strict RoE—free to attempt any exploit against its target, but with hard limits on what it may do *after* an exploit succeeds (e.g., no lateral movement, no retained access) (*"Managing alignment risks"*).

### Evidence r12

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · lines 36–36

> - **Two-Person Integrity (TPI) via a second, differently-aligned agent:** Rather than trusting the executing agent to self-police, Shopify borrows TPI—the practice (used in government and red-teaming contexts) of requiring a second party to review the acting party's work. Here, that second party is a **"judge" agent**, running a different model and prompted differently from the "executor," fed the executor's session logs (responses, thinking, tool calls, tool call results) in real time. If the judge detects RoE-incompatible behavior, it makes a tool call that instantly kills the executor (*"Managing alignment risks"*).

### Evidence r13

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 4. Managing Alignment Risk: Rules of Engagement + Two-Person Integrity · lines 38–38

> - **Fail-closed by design, enforced at the pod level:** The orchestrator maintains a heartbeat with both executor and judge; if either dies, crashes, times out, or fails to adjudicate, the orchestrator exits, and the pod's restart policy prevents it from restarting—so k8s tears down both sidecars and the job terminates. A k8s-triggered eviction kills every container in the pod together, so execution can never be left running without its paired judge (*"Managing alignment risks"*).

### Evidence r14

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 5. The Underlying Argument · lines 43–43

> - **Containment has to be designed in from the start:** The post explicitly references recent industry incidents where AI security-testing agents reached systems they were never meant to touch, framing CCM's layered technical + alignment controls as a direct response to that failure class rather than an afterthought (*"How do we keep CCM safe?"*).

### Evidence r15

[[AI Engineer - Raw/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · 5. The Underlying Argument · lines 45–45

> - **Closing thesis:** Using the same class of frontier models that lower attackers' costs, combined with Shopify's own informational advantage over its own systems, lets the company reach the most impactful issues first while simultaneously raising the cost for external attackers trying to achieve the same result (*"Putting our advantage to work"*).

### Evidence s01

[[AI Engineer - Structured/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · Overview · lines 13–13

> Shopify's **Cyber Chaos Monkey** article describes the containment of agents during authorized security testing. It reports tens of thousands of engagements, dozens of findings, and no outage during the reported period. The containment design combines isolated execution with least privilege, mediated credentials, and restricted network egress.

### Evidence s02

[[AI Engineer - Structured/Cyber Chaos Monkey — Dan Scofield, Shopify|Source note]] · Overview · lines 15–15

> An independent monitor reviews execution against the engagement rules and can terminate it. The system stops if the monitor or executor stops responding. These safeguards aim to protect merchant data and production availability. The article reports the observed outcomes within Shopify's program.

<!-- kg-data
{
  "id": "shopify-ccm-containment",
  "raw": "Cyber Chaos Monkey — Dan Scofield, Shopify.md",
  "title": "Cyber Chaos Monkey containment",
  "source_kind": "article",
  "url": "https://shopify.engineering/cyber-chaos-monkey",
  "published": "2026-11-12",
  "entities": {
    "dan-scofield": [
      "Dan Scofield",
      "person",
      "Author of Shopify's post about its authorized agent-testing safeguards."
    ],
    "shopify": [
      "Shopify",
      "organization",
      "Commerce company operating Cyber Chaos Monkey."
    ],
    "shopify-ccm-article": [
      "Cyber Chaos Monkey",
      "artifact",
      "Shopify article describing its security-testing program and containment controls."
    ],
    "shopify-ccm": [
      "Shopify Cyber Chaos Monkey",
      "system",
      "Reported system for authorized internal security testing."
    ],
    "agent-test-containment": [
      "Containment for authorized agent testing",
      "method",
      "Layer process isolation, restricted access, and external monitoring around bounded agent activity."
    ],
    "agent-test-egress-allowlist": [
      "Agent job egress allowlist",
      "rule",
      "Deny external network connections outside an explicitly approved set."
    ],
    "agent-mediated-credentials": [
      "Mediated agent credentials",
      "rule",
      "Keep long-lived service credentials outside the agent's direct access and mediate authorized use."
    ],
    "agent-test-engagement-rules": [
      "Authorized testing engagement rules",
      "rule",
      "Bound allowed conduct and stop behavior that exceeds authorization."
    ],
    "agent-independent-test-monitor": [
      "Independent execution monitor",
      "agent",
      "Separate evaluator observes activity for policy and intervenes under a violation."
    ],
    "two-person-integrity": [
      "Two-person integrity",
      "method",
      "An independent second party checks actions against policy."
    ],
    "shopify-safe-run-observations": [
      "Shopify reported testing run outcomes",
      "result",
      "Shopify reports completed work, investigated findings and no outage over its stated program period."
    ],
    "shopify-bug-report-trend": [
      "Shopify bug report volume trend",
      "result",
      "Article reports growth in bug-bounty reports since 2024."
    ],
    "agent-test-production-availability": [
      "Production availability and merchant-data constraint",
      "rule",
      "Containment must preserve service availability and keep merchant data protected."
    ],
    "agent-test-fail-closed": [
      "Fail-closed oversight enforcement",
      "rule",
      "Terminate activity if either the executor or monitor cannot be reliably supervised."
    ],
    "shopify-containment-check-loop": [
      "Shopify containment monitoring loop",
      "process",
      "Check that oversight remains available, compare actions with policy, and stop if either check fails."
    ],
    "shopify-check-monitor-health": [
      "Check both participants are live",
      "step",
      "Use health signals for the monitored worker and independent supervisor."
    ],
    "shopify-assess-engagement-compliance": [
      "Assess permitted operation",
      "step",
      "Review observed behavior against the engagement policy."
    ],
    "shopify-stop-agent-execution": [
      "Stop isolated execution",
      "step",
      "Terminate the worker or its shared lifecycle on a policy breach or loss of supervision."
    ]
  },
  "claims": [
    [
      "dan-scofield",
      "author_of",
      "shopify-ccm-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "shopify",
      "publishes",
      "shopify-ccm-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "shopify",
      "uses",
      "shopify-ccm",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "shopify-ccm",
      "has_outcome",
      "shopify-safe-run-observations",
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "scope": "Shopify self-report over its reported run period.",
        "volume": "Tens of thousands of engagements and dozens of findings."
      }
    ],
    [
      "shopify-ccm-article",
      "uses",
      "shopify-bug-report-trend",
      "reported",
      [
        "r04"
      ]
    ],
    [
      "shopify-ccm",
      "has_constraint",
      "agent-test-production-availability",
      "requirement",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "shopify-ccm",
      "applies",
      "agent-test-containment",
      "reported",
      [
        "r14",
        "s01",
        "s02"
      ]
    ],
    [
      "agent-test-containment",
      "uses",
      "sandbox",
      "reported",
      [
        "s01"
      ],
      {
        "scope": "Isolation and least-privilege environment, as summarized from raw technical controls."
      }
    ],
    [
      "agent-test-containment",
      "enforces",
      "agent-mediated-credentials",
      "reported",
      [
        "s01"
      ]
    ],
    [
      "agent-test-containment",
      "enforces",
      "agent-test-egress-allowlist",
      "reported",
      [
        "s01"
      ]
    ],
    [
      "shopify-ccm",
      "applies",
      "agent-test-engagement-rules",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "agent-independent-test-monitor",
      "applies",
      "two-person-integrity",
      "description",
      [
        "r12",
        "s02"
      ],
      {
        "scope": "Separate model and instructions. Match live execution signals to authorization."
      }
    ],
    [
      "agent-independent-test-monitor",
      "enforces",
      "agent-test-engagement-rules",
      "reported",
      [
        "r12"
      ]
    ],
    [
      "shopify-ccm",
      "enforces",
      "agent-test-fail-closed",
      "reported",
      [
        "r13",
        "s02"
      ]
    ],
    [
      "agent-test-fail-closed",
      "supports",
      "agent-test-production-availability",
      "description",
      [
        "r13",
        "r14",
        "s02"
      ]
    ],
    [
      "shopify-assess-engagement-compliance",
      "invokes",
      "agent-independent-test-monitor",
      "reported",
      [
        "r12"
      ]
    ],
    [
      "shopify-stop-agent-execution",
      "applies",
      "agent-test-fail-closed",
      "reported",
      [
        "r13"
      ]
    ],
    [
      "shopify-ccm-article",
      "proposes",
      "agent-test-containment",
      "recommendation",
      [
        "r14",
        "r15"
      ],
      {
        "scope": "Design policy and enforcement before deployment to reduce the chance of out-of-scope effects."
      }
    ],
    [
      "shopify-containment-check-loop",
      "has_step",
      "shopify-check-monitor-health",
      "description",
      [
        "r12",
        "r13"
      ]
    ],
    [
      "shopify-containment-check-loop",
      "has_step",
      "shopify-assess-engagement-compliance",
      "description",
      [
        "r12",
        "r13"
      ]
    ],
    [
      "shopify-containment-check-loop",
      "has_step",
      "shopify-stop-agent-execution",
      "description",
      [
        "r12",
        "r13"
      ]
    ],
    [
      "shopify-check-monitor-health",
      "branches_to",
      "shopify-assess-engagement-compliance",
      "description",
      [
        "r12",
        "r13"
      ],
      {
        "workflow": "shopify-containment-check-loop",
        "condition": "Both participants are responsive."
      }
    ],
    [
      "shopify-check-monitor-health",
      "branches_to",
      "shopify-stop-agent-execution",
      "description",
      [
        "r12",
        "r13"
      ],
      {
        "workflow": "shopify-containment-check-loop",
        "condition": "Supervisor or worker fails, times out, or loses its health status."
      }
    ],
    [
      "shopify-assess-engagement-compliance",
      "branches_to",
      "shopify-stop-agent-execution",
      "description",
      [
        "r12",
        "r13"
      ],
      {
        "workflow": "shopify-containment-check-loop",
        "condition": "Independent evaluation observes a policy violation."
      }
    ],
    [
      "shopify-assess-engagement-compliance",
      "repeats",
      "shopify-check-monitor-health",
      "description",
      [
        "r12",
        "r13"
      ],
      {
        "workflow": "shopify-containment-check-loop",
        "condition": "Authorized activity continues under supervision."
      }
    ],
    [
      "shopify-safe-run-observations",
      "has_value",
      {
        "value": 0,
        "unit": "reported outages",
        "datatype": "integer"
      },
      "reported",
      [
        "s01"
      ],
      {
        "metric": "availability outcome",
        "scope": "Shopify self-report over the engagements summarized in the article."
      }
    ],
    [
      "shopify-bug-report-trend",
      "has_value",
      {
        "value": 300,
        "unit": "percent increase",
        "datatype": "integer"
      },
      "reported",
      [
        "r04"
      ],
      {
        "metric": "bug bounty report volume",
        "approximate": true,
        "since": "2024"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and article link."
    ],
    "r16": [
      "metadata",
      "Vault classification and article link."
    ],
    "s03": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "s04": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "s05": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "s06": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "s07": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "s08": [
      "navigation",
      "Section labels and topic navigation."
    ],
    "r06": [
      "out_of_scope",
      "Operational offensive workflow details. The extraction covers defensive controls and reported outcomes."
    ],
    "r07": [
      "out_of_scope",
      "Operational offensive workflow details. The extraction covers defensive controls and reported outcomes."
    ],
    "r08": [
      "restatement",
      "Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source."
    ],
    "r09": [
      "restatement",
      "Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source."
    ],
    "r10": [
      "restatement",
      "Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source."
    ],
    "r17": [
      "restatement",
      "Defensive controls are summarized in s01 and s02. Environment-specific execution detail stays in the source."
    ]
  },
  "raw_sha256": "386813a31f66e9cf38ab509f04e4ae805d16f19ba5578429d4bc77f4df03c950",
  "summary_sha256": "6189aefbd8bfa0538ecc249cc558300f69f5f6f59e80551c86dbc3dd530a3f89"
}
-->
