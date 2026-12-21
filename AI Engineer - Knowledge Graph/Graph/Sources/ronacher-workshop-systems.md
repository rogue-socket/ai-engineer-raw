---
type: kg-source
kg_id: ronacher-workshop-systems
document_key: "youtube:JNexz3Tbiu8"
raw_sha256: 0132bd20cd3d0564aa98ee777f35c20b4321edf986f5630bbab81afd79e59f86
summary_sha256: 125683a7834f45b96089357c730a384042ffdf593d1a4ff301d486ba56eecf1d
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-harnesses", "topic/model-serving", "topic/infrastructure"]
source_url: "https://youtu.be/JNexz3Tbiu8"
published: "2026-11-23"
---
# Build the Workshop Before the Software Factory (AI Engineering)

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Raw note]] · [[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Structured note]]

[Published source](https://youtu.be/JNexz3Tbiu8)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/armin-ronacher|Armin Ronacher]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] · reported · [[#Evidence r02|r02]] ^a-459b2c38b9e9
- [[AI Engineer - Knowledge Graph/Graph/Entities/armin-ronacher|Armin Ronacher]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pi-coding-agent|Pi coding agent]] · reported · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-cb0be6c77710
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] · reported · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r11|r11]] [[#Evidence s01|s01]] ^a-332169e7308e
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/pi-coding-agent|Pi coding agent]] · observation · control = Core toolset largely unchanged while underlying models improved. Personal sessions, not a controlled benchmark. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-f875a6742e35
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · reported · role = Classify session observations. · [[#Evidence r05|r05]] ^a-7436438c68a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-human-correction-count|Human correction count]] · observation · direction = Declined over the period reported. · [[#Evidence r05|r05]] ^a-4565eb9ec82b
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-active-duration|Agent task duration]] · observation · [[#Evidence r05|r05]] ^a-abd8ef6d94d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pi-coding-agent|Pi coding agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pi-auto-research|Pi Auto Research]] · reported · time = Illustrative earlier setup. Ronacher considers this less necessary with stronger models. · [[#Evidence r04|r04]] ^a-3b87bc6aa600
- [[AI Engineer - Knowledge Graph/Graph/Entities/pi-coding-agent|Pi coding agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/code-mode|Code mode for tool orchestration]] · reported · trend = The speaker observed rising code-mode use and higher Bash preference while configuration stayed similar. · [[#Evidence r06|r06]] [[#Evidence r09|r09]] ^a-60be60aa2185
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-external-traffic-pressure|Agent-generated external traffic pressure]] · observation · affected = ['older personal websites', 'shared repositories'] · [[#Evidence r07|r07]] ^a-30c56f3e3b64
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · proposal · [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence s01|s01]] ^a-c81d7acf652f
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · proposal · effect = Suspend sandbox along with agent while long or flex-scheduled inference is paused. · [[#Evidence r08|r08]] ^a-9b9f55af270a
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · proposal · scope = Avoid expensive idle resources during delayed inference and allow discounted scheduling. · [[#Evidence r08|r08]] ^a-2d252d039b55
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-workshop-talk|Build the Workshop Before the Software Factory]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/classifier-assisted-tool-orchestration|Classifier-assisted tool orchestration]] · proposal · [[#Evidence r09|r09]] [[#Evidence r11|r11]] ^a-67c1ffc70663
- [[AI Engineer - Knowledge Graph/Graph/Entities/classifier-assisted-tool-orchestration|Classifier-assisted tool orchestration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/code-mode|Code mode for tool orchestration]] · definition · origin = Cloudflare idea as reported in the talk. JavaScript alongside Bash coordinates tool calls. · [[#Evidence r09|r09]] ^a-143600906b08
- [[AI Engineer - Knowledge Graph/Graph/Entities/classifier-assisted-tool-orchestration|Classifier-assisted tool orchestration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/jev-decision-model|Jev]] · illustration · role = Cheap per-item decisions. · [[#Evidence r09|r09]] ^a-9c8f12b4b241
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/code-mode|Code mode for tool orchestration]] · reported · [[#Evidence r09|r09]] ^a-c08bfe33950b
- [[AI Engineer - Knowledge Graph/Graph/Entities/classifier-assisted-tool-orchestration|Classifier-assisted tool orchestration]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-support-triage-example|Code-mode support triage example]] · illustration · decision = Does the item need more customer feedback? Cost and speed improvement are described qualitatively. · [[#Evidence r09|r09]] ^a-3aa414521ed6
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-checkpoint|Checkpoint agent state]] · proposal · [[#Evidence r08|r08]] ^a-a2370411b61e
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] · proposal · [[#Evidence r08|r08]] ^a-d2ce71c602c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-resume|Resume checkpointed execution]] · proposal · [[#Evidence r08|r08]] ^a-71bc62c15ead
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-checkpoint|Checkpoint agent state]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · [[#Evidence r08|r08]] ^a-4774756878c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-suspend|Suspend agent and sandbox]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/durable-execution-resume|Resume checkpointed execution]] · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] · condition = Inference or the wait condition clears and the run can continue. · [[#Evidence r08|r08]] ^a-83af30309330
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **has value** 2.5 minutes · reported · metric = P90 task duration · cohort = Earlier Opus 4.6 sessions as described in the vault note. · approximate = True · [[#Evidence r05|r05]] ^a-33a9c99083ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] **has value** 14 minutes · reported · metric = P90 task duration · cohort = Newest models in Ronacher's data. · comparison = at least · [[#Evidence r05|r05]] ^a-f6aad119968e
- [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-support-triage-example|Code-mode support triage example]] **has value** 3000 customer support requests · illustration · metric = incoming work volume · [[#Evidence r09|r09]] ^a-d5b7300a106a

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and canonical talk link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-459b2c38b9e9|a-459b2c38b9e9]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-cb0be6c77710|a-cb0be6c77710]] [[#^a-332169e7308e|a-332169e7308e]] [[#^a-f875a6742e35|a-f875a6742e35]]
- r04 · Raw 11–11 · 1. The Harness Didn't Change—the Models Did · [[#Evidence r04|evidence]] for [[#^a-cb0be6c77710|a-cb0be6c77710]] [[#^a-f875a6742e35|a-f875a6742e35]] [[#^a-3b87bc6aa600|a-3b87bc6aa600]]
- r05 · Raw 13–13 · 1. The Harness Didn't Change—the Models Did · [[#Evidence r05|evidence]] for [[#^a-332169e7308e|a-332169e7308e]] [[#^a-f875a6742e35|a-f875a6742e35]] [[#^a-7436438c68a5|a-7436438c68a5]] [[#^a-4565eb9ec82b|a-4565eb9ec82b]] [[#^a-abd8ef6d94d5|a-abd8ef6d94d5]] [[#^a-33a9c99083ea|a-33a9c99083ea]] [[#^a-f6aad119968e|a-f6aad119968e]]
- r06 · Raw 15–15 · 1. The Harness Didn't Change—the Models Did · [[#Evidence r06|evidence]] for [[#^a-f875a6742e35|a-f875a6742e35]] [[#^a-60be60aa2185|a-60be60aa2185]]
- r07 · Raw 17–17 · 1. The Harness Didn't Change—the Models Did · [[#Evidence r07|evidence]] for [[#^a-30c56f3e3b64|a-30c56f3e3b64]]
- r08 · Raw 22–22 · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · [[#Evidence r08|evidence]] for [[#^a-c81d7acf652f|a-c81d7acf652f]] [[#^a-9b9f55af270a|a-9b9f55af270a]] [[#^a-2d252d039b55|a-2d252d039b55]] [[#^a-a2370411b61e|a-a2370411b61e]] [[#^a-d2ce71c602c2|a-d2ce71c602c2]] [[#^a-71bc62c15ead|a-71bc62c15ead]] [[#^a-4774756878c4|a-4774756878c4]] [[#^a-83af30309330|a-83af30309330]]
- r09 · Raw 24–24 · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · [[#Evidence r09|evidence]] for [[#^a-60be60aa2185|a-60be60aa2185]] [[#^a-67c1ffc70663|a-67c1ffc70663]] [[#^a-143600906b08|a-143600906b08]] [[#^a-9c8f12b4b241|a-9c8f12b4b241]] [[#^a-c08bfe33950b|a-c08bfe33950b]] [[#^a-3aa414521ed6|a-3aa414521ed6]] [[#^a-d5b7300a106a|a-d5b7300a106a]]
- r10 · Raw 27–27 · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · metadata · Vault classification and canonical talk link.
- r11 · Raw 29–29 · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · [[#Evidence r11|evidence]] for [[#^a-332169e7308e|a-332169e7308e]] [[#^a-c81d7acf652f|a-c81d7acf652f]] [[#^a-67c1ffc70663|a-67c1ffc70663]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-cb0be6c77710|a-cb0be6c77710]] [[#^a-332169e7308e|a-332169e7308e]] [[#^a-c81d7acf652f|a-c81d7acf652f]]
- s02 · Structured 18–18 · Topics covered · navigation · Headings, topic notes, and the sibling edition.
- s03 · Structured 19–19 · Topics covered · navigation · Headings, topic notes, and the sibling edition.
- s04 · Structured 23–23 · Knowledge graph · navigation · Headings, topic notes, and the sibling edition.
- s05 · Structured 24–24 · Knowledge graph · navigation · Headings, topic notes, and the sibling edition.
- s06 · Structured 25–25 · Knowledge graph · navigation · Headings, topic notes, and the sibling edition.
- s07 · Structured 26–26 · Knowledge graph · navigation · Headings, topic notes, and the sibling edition.
- s08 · Structured 28–28 · Knowledge graph · navigation · Headings, topic notes, and the sibling edition.

### Evidence r02

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of the harness/infrastructure half of **Build the Workshop Before the Software Factory — Armin Ronacher, Earendil** (`[https://youtu.be/JNexz3Tbiu8](https://youtu.be/JNexz3Tbiu8)`), published on **2026-11-23** by **AI Engineer** (19m 55s). This half covers Ronacher's analysis of why his Pi coding agent's harness hasn't changed while its capability has, plus his proposed harness directions (durable agents, code mode, classifier models); the personal day-to-day practice half of this same talk (human attention as the bottleneck, knowing when to push back) is covered in the companion **Developer Guide** copy of this note.

### Evidence r03

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · High-Level Overview · lines 7–7

> Ronacher backs a specific claim with a year of his own Pi session data: **the harness didn't change—the models did.** Pi's core toolset has been essentially frozen since the prior December, yet it does dramatically more today purely because underlying models improved. He closes with concrete harness directions for where scaffolding still needs to catch up: durable, suspendable agents for long-running work, and "code mode" paired with cheap classifier/decision models for large-scale workflow orchestration.

### Evidence r04

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 1. The Harness Didn't Change—the Models Did · lines 11–11

> - **Same tools, far more capability:** Pi's core toolset has been essentially unchanged since December of the prior year, yet it does dramatically more today purely because underlying models improved—to the point that previously essential scaffolding (e.g., a "Pi Auto Research" plugin for driving toward a goal like a performance improvement) is no longer necessary with current frontier models [​[01:26](https://youtu.be/JNexz3Tbiu8?t=86)], [​[01:44](https://youtu.be/JNexz3Tbiu8?t=104)], [​[02:16](https://youtu.be/JNexz3Tbiu8?t=136)], [​[02:32](https://youtu.be/JNexz3Tbiu8?t=152)].

### Evidence r05

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 1. The Harness Didn't Change—the Models Did · lines 13–13

> - **Session data: fewer corrections, much longer unattended runs:** Analyzing his own Pi sessions (using Jev to classify them), Ronacher shows the number of corrections/interruptions he had to make dropping steadily as models improved, and the P90 task duration growing from ~2.5 minutes (Opus 4.6, December) to 14+ minutes with the newest models—without any harness change [​[02:40](https://youtu.be/JNexz3Tbiu8?t=160)], [​[02:49](https://youtu.be/JNexz3Tbiu8?t=169)], [​[03:16](https://youtu.be/JNexz3Tbiu8?t=196)], [​[03:25](https://youtu.be/JNexz3Tbiu8?t=205)].

### Evidence r06

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 1. The Harness Didn't Change—the Models Did · lines 15–15

> - **Emergent tool preference:** Present-day agents lean on `bash` far more than other available tools purely as emergent model behavior, not configuration change, with "code mode" usage also creeping up over the same period [​[03:50](https://youtu.be/JNexz3Tbiu8?t=230)], [​[04:05](https://youtu.be/JNexz3Tbiu8?t=245)], [​[04:14](https://youtu.be/JNexz3Tbiu8?t=254)].

### Evidence r07

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 1. The Harness Didn't Change—the Models Did · lines 17–17

> - **Unprepared external systems:** Scaling agent usage is also quietly overloading infrastructure not built for the new volume—old personal websites, shared repos, and similar systems are "totally not ready" for the traffic agents now generate [​[05:39](https://youtu.be/JNexz3Tbiu8?t=339)], [​[05:47](https://youtu.be/JNexz3Tbiu8?t=347)], [​[05:54](https://youtu.be/JNexz3Tbiu8?t=354)].

### Evidence r08

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · lines 22–22

> - **Durable, suspendable/resumable agents:** As tasks grow from minutes to hours or run unattended overnight across thousands of issues, harnesses need agents that can checkpoint, suspend, and resume themselves rather than requiring a manual restart—partly for reliability, and partly for cost efficiency (e.g., flex/discounted token-cost scheduling where inference may pause for minutes, during which the agent and its sandbox should also suspend rather than idle expensively) [​[15:20](https://youtu.be/JNexz3Tbiu8?t=920)], [​[15:43](https://youtu.be/JNexz3Tbiu8?t=943)], [​[15:51](https://youtu.be/JNexz3Tbiu8?t=951)], [​[16:15](https://youtu.be/JNexz3Tbiu8?t=975)], [​[16:23](https://youtu.be/JNexz3Tbiu8?t=983)].

### Evidence r09

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · lines 24–24

> - **Code mode + classifier/decision models for cheap orchestration:** Originating from an idea at Cloudflare, "code mode" gives the agent JavaScript (alongside bash) to natively orchestrate tool calls itself instead of stuffing thousands of tool definitions into context—now implemented in harnesses like Codex and Pi. Paired with cheap, fast decision models (like **Jev**), this lets a harness build an on-demand workflow with per-step decision points (e.g., triaging 3,000 incoming customer-support requests, deciding per item whether it needs more customer feedback) and resolve it in a fraction of the time and cost a full LLM-per-decision approach would take [​[16:57](https://youtu.be/JNexz3Tbiu8?t=1017)], [​[17:15](https://youtu.be/JNexz3Tbiu8?t=1035)], [​[17:30](https://youtu.be/JNexz3Tbiu8?t=1050)], [​[18:19](https://youtu.be/JNexz3Tbiu8?t=1099)], [​[18:44](https://youtu.be/JNexz3Tbiu8?t=1124)], [​[18:53](https://youtu.be/JNexz3Tbiu8?t=1133)].

### Evidence r11

[[AI Engineer - Raw/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · 2. Harness Directions: Durable Agents, Code Mode & Classifier Models · lines 29–29

> This half of the talk directly covers Armin Ronacher's case—backed by a year of his own Pi coding-agent session data—that model improvement, not harness changes, is driving most recent gains, plus his two concrete proposed harness directions: durable/suspendable agents and code mode paired with classifier models for cheap, large-scale workflow orchestration.

### Evidence s01

[[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Source note]] · Overview · lines 14–14

> Ronacher backs a specific claim with a year of his own Pi session data: **the harness didn't change—the models did.** Pi's core toolset has been essentially frozen since the prior December, yet it does dramatically more today purely because underlying models improved. He closes with concrete harness directions for where scaffolding still needs to catch up: durable, suspendable agents for long-running work, and "code mode" paired with cheap classifier/decision models for large-scale workflow orchestration.

<!-- kg-data
{
  "id": "ronacher-workshop-systems",
  "raw": "Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil.md",
  "title": "Build the Workshop Before the Software Factory (AI Engineering)",
  "source_kind": "talk",
  "url": "https://youtu.be/JNexz3Tbiu8",
  "published": "2026-11-23",
  "entities": {
    "armin-ronacher": [
      "Armin Ronacher",
      "person",
      "Creator of Pi and presenter of Build the Workshop Before the Software Factory."
    ],
    "earendil": [
      "Earendil",
      "organization",
      "Organization associated with Pi in the talk."
    ],
    "ronacher-workshop-talk": [
      "Build the Workshop Before the Software Factory",
      "artifact",
      "Ronacher's talk about how model and harness changes affect personal coding work."
    ],
    "pi-coding-agent": [
      "Pi coding agent",
      "implementation",
      "Earendil-associated coding agent discussed by its creator Armin Ronacher."
    ],
    "pi-auto-research": [
      "Pi Auto Research",
      "implementation",
      "Older plugin for a goal-directed research or performance improvement loop inside Pi."
    ],
    "ronacher-pi-session-analysis": [
      "Ronacher's Pi session analysis",
      "experiment",
      "Longitudinal analysis of one practitioner's Pi sessions with largely unchanged core tooling and newer underlying models."
    ],
    "jev-decision-model": [
      "Jev",
      "model",
      "Small decision and classification model used to analyze sessions and proposed for workflow routing."
    ],
    "agent-active-duration": [
      "Agent task duration",
      "metric",
      "Time agents spend actively executing a task, reportable by percentile."
    ],
    "agent-human-correction-count": [
      "Human correction count",
      "metric",
      "Human interventions or interruptions during an agent session."
    ],
    "agent-external-traffic-pressure": [
      "Agent-generated external traffic pressure",
      "problem",
      "Volume from widespread agent use burdens older websites or shared services."
    ],
    "durable-agent-execution": [
      "Durable agent execution",
      "process",
      "Persist an agent and sandbox's execution state and resume long-running work after interruption."
    ],
    "durable-execution-checkpoint": [
      "Checkpoint agent state",
      "step",
      "Persist workflow progress, state and related execution context."
    ],
    "durable-execution-suspend": [
      "Suspend agent and sandbox",
      "step",
      "Release active resources while waiting for inference or another wake condition."
    ],
    "durable-execution-resume": [
      "Resume checkpointed execution",
      "step",
      "Restart work from saved state rather than beginning the run again."
    ],
    "code-mode": [
      "Code mode for tool orchestration",
      "method",
      "Give the agent a programming interface to compose tool calls without injecting every tool definition at once."
    ],
    "classifier-assisted-tool-orchestration": [
      "Classifier-assisted tool orchestration",
      "method",
      "Combine code-mode tool composition with cheap classifiers for per-item decisions."
    ],
    "ronacher-support-triage-example": [
      "Code-mode support triage example",
      "task",
      "Illustrative incoming support backlog with decisions about whether to request more customer feedback."
    ]
  },
  "claims": [
    [
      "armin-ronacher",
      "author_of",
      "ronacher-workshop-talk",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "armin-ronacher",
      "uses",
      "pi-coding-agent",
      "reported",
      [
        "r03",
        "r04",
        "s01"
      ]
    ],
    [
      "ronacher-workshop-talk",
      "uses",
      "ronacher-pi-session-analysis",
      "reported",
      [
        "r03",
        "r05",
        "r11",
        "s01"
      ]
    ],
    [
      "ronacher-pi-session-analysis",
      "evaluates",
      "pi-coding-agent",
      "observation",
      [
        "r03",
        "r04",
        "r05",
        "r06"
      ],
      {
        "control": "Core toolset largely unchanged while underlying models improved. Personal sessions, not a controlled benchmark."
      }
    ],
    [
      "ronacher-pi-session-analysis",
      "uses",
      "jev-decision-model",
      "reported",
      [
        "r05"
      ],
      {
        "role": "Classify session observations."
      }
    ],
    [
      "ronacher-pi-session-analysis",
      "has_metric",
      "agent-human-correction-count",
      "observation",
      [
        "r05"
      ],
      {
        "direction": "Declined over the period reported."
      }
    ],
    [
      "ronacher-pi-session-analysis",
      "has_metric",
      "agent-active-duration",
      "observation",
      [
        "r05"
      ]
    ],
    [
      "pi-coding-agent",
      "uses",
      "pi-auto-research",
      "reported",
      [
        "r04"
      ],
      {
        "time": "Illustrative earlier setup. Ronacher considers this less necessary with stronger models."
      }
    ],
    [
      "pi-coding-agent",
      "uses",
      "code-mode",
      "reported",
      [
        "r06",
        "r09"
      ],
      {
        "trend": "The speaker observed rising code-mode use and higher Bash preference while configuration stayed similar."
      }
    ],
    [
      "ronacher-workshop-talk",
      "warns_about",
      "agent-external-traffic-pressure",
      "observation",
      [
        "r07"
      ],
      {
        "affected": [
          "older personal websites",
          "shared repositories"
        ]
      }
    ],
    [
      "ronacher-workshop-talk",
      "proposes",
      "durable-agent-execution",
      "proposal",
      [
        "r08",
        "r11",
        "s01"
      ]
    ],
    [
      "durable-execution-suspend",
      "modifies",
      "sandbox",
      "proposal",
      [
        "r08"
      ],
      {
        "effect": "Suspend sandbox along with agent while long or flex-scheduled inference is paused."
      }
    ],
    [
      "durable-agent-execution",
      "addresses",
      "agent-context-cost",
      "proposal",
      [
        "r08"
      ],
      {
        "scope": "Avoid expensive idle resources during delayed inference and allow discounted scheduling."
      }
    ],
    [
      "ronacher-workshop-talk",
      "proposes",
      "classifier-assisted-tool-orchestration",
      "proposal",
      [
        "r09",
        "r11"
      ]
    ],
    [
      "classifier-assisted-tool-orchestration",
      "uses",
      "code-mode",
      "definition",
      [
        "r09"
      ],
      {
        "origin": "Cloudflare idea as reported in the talk. JavaScript alongside Bash coordinates tool calls."
      }
    ],
    [
      "classifier-assisted-tool-orchestration",
      "uses",
      "jev-decision-model",
      "illustration",
      [
        "r09"
      ],
      {
        "role": "Cheap per-item decisions."
      }
    ],
    [
      "codex-harness",
      "uses",
      "code-mode",
      "reported",
      [
        "r09"
      ]
    ],
    [
      "classifier-assisted-tool-orchestration",
      "addresses",
      "ronacher-support-triage-example",
      "illustration",
      [
        "r09"
      ],
      {
        "decision": "Does the item need more customer feedback? Cost and speed improvement are described qualitatively."
      }
    ],
    [
      "durable-agent-execution",
      "has_step",
      "durable-execution-checkpoint",
      "proposal",
      [
        "r08"
      ]
    ],
    [
      "durable-agent-execution",
      "has_step",
      "durable-execution-suspend",
      "proposal",
      [
        "r08"
      ]
    ],
    [
      "durable-agent-execution",
      "has_step",
      "durable-execution-resume",
      "proposal",
      [
        "r08"
      ]
    ],
    [
      "durable-execution-checkpoint",
      "precedes",
      "durable-execution-suspend",
      "proposal",
      [
        "r08"
      ],
      {
        "workflow": "durable-agent-execution"
      }
    ],
    [
      "durable-execution-suspend",
      "branches_to",
      "durable-execution-resume",
      "proposal",
      [
        "r08"
      ],
      {
        "workflow": "durable-agent-execution",
        "condition": "Inference or the wait condition clears and the run can continue."
      }
    ],
    [
      "ronacher-pi-session-analysis",
      "has_value",
      {
        "value": 2.5,
        "unit": "minutes",
        "datatype": "decimal"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "P90 task duration",
        "cohort": "Earlier Opus 4.6 sessions as described in the vault note.",
        "approximate": true
      }
    ],
    [
      "ronacher-pi-session-analysis",
      "has_value",
      {
        "value": 14,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "P90 task duration",
        "cohort": "Newest models in Ronacher's data.",
        "comparison": "at least"
      }
    ],
    [
      "ronacher-support-triage-example",
      "has_value",
      {
        "value": 3000,
        "unit": "customer support requests",
        "datatype": "integer"
      },
      "illustration",
      [
        "r09"
      ],
      {
        "metric": "incoming work volume"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and canonical talk link."
    ],
    "r10": [
      "metadata",
      "Vault classification and canonical talk link."
    ],
    "s02": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s03": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s04": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s05": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s06": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s07": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ],
    "s08": [
      "navigation",
      "Headings, topic notes, and the sibling edition."
    ]
  },
  "raw_sha256": "0132bd20cd3d0564aa98ee777f35c20b4321edf986f5630bbab81afd79e59f86",
  "summary_sha256": "125683a7834f45b96089357c730a384042ffdf593d1a4ff301d486ba56eecf1d"
}
-->
