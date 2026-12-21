---
type: kg-source
kg_id: browne-ai-harnesses-2026
document_key: "youtube:ebILGCoN4UU"
raw_sha256: e12f51dff964704d3326e89320eef73016fa5271b9f92a0d5f2abc2a2b5b46e3
summary_sha256: b50b3bd7f710d7735a85f09621935f70d1b5513d20b0d82e49ba143bda6bbea3
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-harnesses", "topic/context-engineering"]
source_url: "https://www.youtube.com/watch?v=ebILGCoN4UU"
published: "2026-10-30"
---
# My Last Video About AI Harnesses

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Raw note]] · [[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Structured note]]

[Published source](https://www.youtube.com/watch?v=ebILGCoN4UU)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/theo-browne|Theo Browne]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-2a7441389337
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-ui|Agent interface]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · description · boundary = The interface presents workflow to human; the harness implements tool behavior. · [[#Evidence r04|r04]] [[#Evidence r06|r06]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-420b43da1f21
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-tool-request|Model tool request]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-2f5317edc30d
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-3a10694927d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-read-request|Read structured action request]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-8a88d7787c47
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-run-tool|Execute the requested tool]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-5502b8009b61
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-return-result|Return tool result to model]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-9bc19449937a
- [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-read-request|Read structured action request]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-tool-request|Model tool request]] · definition · [[#Evidence r05|r05]] ^a-ffffcd3b33f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-read-request|Read structured action request]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-run-tool|Execute the requested tool]] · definition · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · [[#Evidence r05|r05]] ^a-1e4b8ad0a436
- [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-run-tool|Execute the requested tool]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-return-result|Return tool result to model]] · definition · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · [[#Evidence r05|r05]] ^a-c7055d6092b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-code|T3 Code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] · description · [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-26790ac3dfc4
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-code|T3 Code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] · description · [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-4cce2c85192a
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-code|T3 Code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/t3-shared-mcp-server|T3 Code shared MCP server]] · description · example = Cross-runtime subagent tools. · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-14596c99f98d
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-shared-mcp-server|T3 Code shared MCP server]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-26602334a54c
- [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mcp-transport|MCP transport]] · description · examples = Local subprocess over stdio or HTTP endpoint. · [[#Evidence r08|r08]] [[#Evidence s03|s03]] ^a-e65bf3700340
- [[AI Engineer - Knowledge Graph/Graph/Entities/t3-runtime-switch|T3 Code runtime switch example]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-portability|Agent runtime portability]] · reported · polarity = negative · scope = Skills configured for Claude Code did not automatically transfer to Codex through the same interface. · [[#Evidence r09|r09]] [[#Evidence s04|s04]] [[#Evidence s05|s05]] ^a-df097a676980
- [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-portability|Agent runtime portability]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · description · constraint = Explicit integration of the skills, tools, permissions and configuration of each runtime. · [[#Evidence r04|r04]] [[#Evidence r09|r09]] [[#Evidence s04|s04]] ^a-272f77649c82
- [[AI Engineer - Knowledge Graph/Graph/Entities/theo-browne|Theo Browne]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-portability|Agent runtime portability]] · forecast · claim = Models and vendor runtimes may be co-optimized and the interface can hide differences with integration. · evidence limit = Prediction without controlled benchmark; full captions unavailable and timestamps approximate. · [[#Evidence r04|r04]] [[#Evidence r10|r10]] [[#Evidence s08|s08]] ^a-f11e3f35ee3b
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-harness-comparison|Task-matched harness comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-portability|Agent runtime portability]] · recommendation · controls = Record interface, model and harness version; compare skills, tools, permissions and handoffs on the same representative task. · [[#Evidence r11|r11]] [[#Evidence s07|s07]] ^a-acfd69ac0d7f

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification, publication and secondary evidence are retained in the source.
- r02 · Raw 3–3 · Opening · metadata · Classification, publication and secondary evidence are retained in the source.
- r03 · Raw 5–5 · Opening · metadata · Classification, publication and secondary evidence are retained in the source.
- r04 · Raw 9–9 · High-Level Overview · [[#Evidence r04|evidence]] for [[#^a-2a7441389337|a-2a7441389337]] [[#^a-420b43da1f21|a-420b43da1f21]] [[#^a-272f77649c82|a-272f77649c82]] [[#^a-f11e3f35ee3b|a-f11e3f35ee3b]]
- r05 · Raw 13–13 · 1. Interface, model, and harness · [[#Evidence r05|evidence]] for [[#^a-2a7441389337|a-2a7441389337]] [[#^a-2f5317edc30d|a-2f5317edc30d]] [[#^a-3a10694927d0|a-3a10694927d0]] [[#^a-8a88d7787c47|a-8a88d7787c47]] [[#^a-5502b8009b61|a-5502b8009b61]] [[#^a-9bc19449937a|a-9bc19449937a]] [[#^a-ffffcd3b33f1|a-ffffcd3b33f1]] [[#^a-1e4b8ad0a436|a-1e4b8ad0a436]] [[#^a-c7055d6092b3|a-c7055d6092b3]]
- r06 · Raw 14–14 · 1. Interface, model, and harness · [[#Evidence r06|evidence]] for [[#^a-420b43da1f21|a-420b43da1f21]] [[#^a-26790ac3dfc4|a-26790ac3dfc4]] [[#^a-4cce2c85192a|a-4cce2c85192a]]
- r07 · Raw 18–18 · 2. Built-in tools and MCP integrations · [[#Evidence r07|evidence]] for [[#^a-14596c99f98d|a-14596c99f98d]] [[#^a-26602334a54c|a-26602334a54c]]
- r08 · Raw 19–19 · 2. Built-in tools and MCP integrations · [[#Evidence r08|evidence]] for [[#^a-e65bf3700340|a-e65bf3700340]]
- r09 · Raw 23–23 · 3. What switching runtimes actually changes · [[#Evidence r09|evidence]] for [[#^a-26790ac3dfc4|a-26790ac3dfc4]] [[#^a-4cce2c85192a|a-4cce2c85192a]] [[#^a-df097a676980|a-df097a676980]] [[#^a-272f77649c82|a-272f77649c82]]
- r10 · Raw 24–24 · 3. What switching runtimes actually changes · [[#Evidence r10|evidence]] for [[#^a-f11e3f35ee3b|a-f11e3f35ee3b]]
- r11 · Raw 28–28 · Practical implication · [[#Evidence r11|evidence]] for [[#^a-acfd69ac0d7f|a-acfd69ac0d7f]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-2a7441389337|a-2a7441389337]] [[#^a-420b43da1f21|a-420b43da1f21]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-420b43da1f21|a-420b43da1f21]] [[#^a-2f5317edc30d|a-2f5317edc30d]] [[#^a-3a10694927d0|a-3a10694927d0]] [[#^a-8a88d7787c47|a-8a88d7787c47]] [[#^a-5502b8009b61|a-5502b8009b61]] [[#^a-9bc19449937a|a-9bc19449937a]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-26602334a54c|a-26602334a54c]] [[#^a-e65bf3700340|a-e65bf3700340]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-df097a676980|a-df097a676980]] [[#^a-272f77649c82|a-272f77649c82]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-26790ac3dfc4|a-26790ac3dfc4]] [[#^a-4cce2c85192a|a-4cce2c85192a]] [[#^a-df097a676980|a-df097a676980]]
- s06 · Structured 32–32 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-14596c99f98d|a-14596c99f98d]]
- s07 · Structured 36–36 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-acfd69ac0d7f|a-acfd69ac0d7f]]
- s08 · Structured 40–40 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-f11e3f35ee3b|a-f11e3f35ee3b]]
- s09 · Structured 44–44 · Knowledge graph · navigation · Topic index links.
- s10 · Structured 45–45 · Knowledge graph · navigation · Topic index links.
- s11 · Structured 49–49 · Source · metadata · Classification, publication and secondary evidence are retained in the source.

### Evidence r04

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · High-Level Overview · lines 9–9

> Browne separates the application a person uses from the runtime a model uses to act. His product argument is that users should eventually choose based on what a model and its runtime can do together, how well the workflow fits, and what it costs. Hiding the runtime choice from users requires real integration work. [Companion article](https://t3.gg/blog/post/what-is-a-harness) · [42:54](https://youtu.be/ebILGCoN4UU?t=2574)

### Evidence r05

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 1. Interface, model, and harness · lines 13–13

> - The interface presents the workflow to the human. The model emits responses, including structured requests for actions. The harness exposes tools, interprets those requests, executes the tools, and returns results to the model. In this framing, an agent combines a model with a harness. [14:00](https://youtu.be/ebILGCoN4UU?t=840) · [Companion article](https://t3.gg/blog/post/what-is-a-harness)

### Evidence r06

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 1. Interface, model, and harness · lines 14–14

> - A single product can ship both interface and runtime. Browne uses Claude Code and Codex to illustrate why the layers get conflated, and describes T3 Code as an agentic development environment that connects to existing runtimes. [16:59](https://youtu.be/ebILGCoN4UU?t=1019) · [T3 Code repository](https://github.com/pingdotgg/t3code)

### Evidence r07

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 2. Built-in tools and MCP integrations · lines 18–18

> - The harness has its own tools, such as file operations. It can also reach capabilities exposed by another component. Browne describes putting T3 Code’s cross-runtime functionality behind one MCP server so supported runtimes can call it without separate implementations for each. [Companion article](https://t3.gg/blog/post/what-is-a-harness)

### Evidence r08

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 2. Built-in tools and MCP integrations · lines 19–19

> - The boundary is about which component owns the capability. MCP can connect to a local subprocess over stdio or to an HTTP endpoint. [MCP transport specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)

### Evidence r09

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 3. What switching runtimes actually changes · lines 23–23

> - A model picker can hide a runtime switch. Browne describes users expecting skills configured in Claude Code to appear when switching to Codex within T3 Code. The shared interface stayed familiar, but the provider-specific configuration did not transfer. [39:34](https://youtu.be/ebILGCoN4UU?t=2374) · [Talk recap](https://homus.dev/talks/my-last-video-about-ai-harnesses)

### Evidence r10

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · 3. What switching runtimes actually changes · lines 24–24

> - His prediction is that models and their vendor runtimes will increasingly be optimized together. A front end still has to reconcile different capabilities and behaviors to make switching feel seamless. This is Browne’s product thesis, without a controlled benchmark establishing that runtime differences are negligible. [42:54](https://youtu.be/ebILGCoN4UU?t=2574) · [46:02](https://youtu.be/ebILGCoN4UU?t=2762)

### Evidence r11

[[AI Engineer - Raw/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Practical implication · lines 28–28

> When comparing coding-agent setups, record the interface, model, and harness version separately. Run the same representative task and check which skills, tools, permissions, and handoffs actually carry over. This is an implication drawn from the talk’s distinction between the layers.

### Evidence s01

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Overview · lines 21–21

> Browne separates the interface a person uses, the model that requests actions, and the harness that executes them. He uses T3 Code to illustrate why a shared front end can make different runtimes feel similar while their underlying behavior differs.

### Evidence s02

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Key concepts and mechanisms · lines 25–25

> - The harness advertises capabilities, interprets structured tool requests, executes tools, and returns results. One product can package both the interface and the runtime.

### Evidence s03

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Key concepts and mechanisms · lines 26–26

> - Built-in tools and MCP integrations differ in ownership. An MCP server can expose a shared capability to several runtimes, whether it runs as a local subprocess or is reached over HTTP.

### Evidence s04

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Key concepts and mechanisms · lines 27–27

> - Switching the model inside a shared interface may switch the runtime and its skills, tools, settings, and permissions. Portability across those boundaries takes explicit integration.

### Evidence s05

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Evidence and examples · lines 31–31

> - Browne describes users expecting Claude Code skills to carry over after selecting Codex in T3 Code. The interface stayed familiar while the runtime configuration changed.

### Evidence s06

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Evidence and examples · lines 32–32

> - T3 Code describes itself as an agentic development environment. Browne’s companion article gives cross-runtime subagent tools as an example of functionality the application can expose through MCP.

### Evidence s07

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Practical implications · lines 36–36

> Record the interface, model, and runtime separately in comparisons. Check whether the same tools, permissions, skills, and handoffs work on a representative task.

### Evidence s08

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Source note]] · Evidence limits · lines 40–40

> The architecture is grounded in Browne’s companion article. Runtime invisibility and tighter model–harness coupling are his predictions. The complete captions were unavailable and the video seek points are approximate.

<!-- kg-data
{
  "id": "browne-ai-harnesses-2026",
  "raw": "My Last Video About AI Harnesses — Theo Browne, t3.gg.md",
  "title": "My Last Video About AI Harnesses",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=ebILGCoN4UU",
  "published": "2026-10-30",
  "entities": {
    "theo-browne": [
      "Theo Browne",
      "person",
      "Speaker discussing model, interface, and harness boundaries."
    ],
    "agent-ui": [
      "Agent interface",
      "artifact",
      "Human-facing surface that displays agent work and accepts requests."
    ],
    "model-tool-request": [
      "Model tool request",
      "artifact",
      "Structured action request emitted by the model for the harness to handle."
    ],
    "agent-tool-dispatch": [
      "Agent tool dispatch",
      "process",
      "Interpret a model's action request, run the tool, and pass the result back into model context."
    ],
    "dispatch-read-request": [
      "Read structured action request",
      "step",
      "Parse the model's structured request and identify the requested tool."
    ],
    "dispatch-run-tool": [
      "Execute the requested tool",
      "step",
      "Run the exposed tool under the harness's controls."
    ],
    "dispatch-return-result": [
      "Return tool result to model",
      "step",
      "Feed the tool outcome into the next model context."
    ],
    "claude-code": [
      "Claude Code",
      "implementation",
      "Anthropic's coding-agent product and harness."
    ],
    "codex-harness": [
      "Codex harness",
      "implementation",
      "OpenAI's coding-agent harness used across multiple interfaces and runtimes."
    ],
    "t3-code": [
      "T3 Code",
      "implementation",
      "A developer interface that connects to existing coding-agent runtimes."
    ],
    "t3-shared-mcp-server": [
      "T3 Code shared MCP server",
      "implementation",
      "Server exposing reusable cross-runtime capabilities."
    ],
    "mcp-transport": [
      "MCP transport",
      "technology",
      "Protocol transport such as local stdio or remote HTTP."
    ],
    "runtime-portability": [
      "Agent runtime portability",
      "concept",
      "The degree to which tools, permissions, instructions and behavior carry between execution stacks."
    ],
    "t3-runtime-switch": [
      "T3 Code runtime switch example",
      "event",
      "Users changed from Claude Code to Codex in a familiar UI and expected configured skills to transfer."
    ],
    "task-harness-comparison": [
      "Task-matched harness comparison",
      "experiment",
      "Run representative tasks while tracking the interface, model, harness and their settings."
    ]
  },
  "claims": [
    [
      "theo-browne",
      "proposes",
      "agent-tool-dispatch",
      "definition",
      [
        "r04",
        "r05",
        "s01"
      ]
    ],
    [
      "agent-ui",
      "exposes",
      "agent-harness",
      "description",
      [
        "r04",
        "r06",
        "s01",
        "s02"
      ],
      {
        "boundary": "The interface presents workflow to human; the harness implements tool behavior."
      }
    ],
    [
      "agent-harness",
      "consumes",
      "model-tool-request",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "agent-harness",
      "implements",
      "agent-tool-dispatch",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "agent-tool-dispatch",
      "has_step",
      "dispatch-read-request",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "agent-tool-dispatch",
      "has_step",
      "dispatch-run-tool",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "agent-tool-dispatch",
      "has_step",
      "dispatch-return-result",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "dispatch-read-request",
      "consumes",
      "model-tool-request",
      "definition",
      [
        "r05"
      ]
    ],
    [
      "dispatch-read-request",
      "precedes",
      "dispatch-run-tool",
      "definition",
      [
        "r05"
      ],
      {
        "workflow": "agent-tool-dispatch"
      }
    ],
    [
      "dispatch-run-tool",
      "precedes",
      "dispatch-return-result",
      "definition",
      [
        "r05"
      ],
      {
        "workflow": "agent-tool-dispatch"
      }
    ],
    [
      "t3-code",
      "uses",
      "claude-code",
      "description",
      [
        "r06",
        "r09",
        "s05"
      ]
    ],
    [
      "t3-code",
      "uses",
      "codex-harness",
      "description",
      [
        "r06",
        "r09",
        "s05"
      ]
    ],
    [
      "t3-code",
      "uses",
      "t3-shared-mcp-server",
      "description",
      [
        "r07",
        "s06"
      ],
      {
        "example": "Cross-runtime subagent tools."
      }
    ],
    [
      "t3-shared-mcp-server",
      "implements",
      "model-context-protocol",
      "description",
      [
        "r07",
        "s03"
      ]
    ],
    [
      "model-context-protocol",
      "uses",
      "mcp-transport",
      "description",
      [
        "r08",
        "s03"
      ],
      {
        "examples": "Local subprocess over stdio or HTTP endpoint."
      }
    ],
    [
      "t3-runtime-switch",
      "has_outcome",
      "runtime-portability",
      "reported",
      [
        "r09",
        "s04",
        "s05"
      ],
      {
        "polarity": "negative",
        "scope": "Skills configured for Claude Code did not automatically transfer to Codex through the same interface."
      }
    ],
    [
      "runtime-portability",
      "requires",
      "agent-harness",
      "description",
      [
        "r04",
        "r09",
        "s04"
      ],
      {
        "constraint": "Explicit integration of the skills, tools, permissions and configuration of each runtime."
      }
    ],
    [
      "theo-browne",
      "proposes",
      "runtime-portability",
      "forecast",
      [
        "r04",
        "r10",
        "s08"
      ],
      {
        "claim": "Models and vendor runtimes may be co-optimized and the interface can hide differences with integration.",
        "evidence_limit": "Prediction without controlled benchmark; full captions unavailable and timestamps approximate."
      }
    ],
    [
      "task-harness-comparison",
      "evaluates",
      "runtime-portability",
      "recommendation",
      [
        "r11",
        "s07"
      ],
      {
        "controls": "Record interface, model and harness version; compare skills, tools, permissions and handoffs on the same representative task."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification, publication and secondary evidence are retained in the source."
    ],
    "r02": [
      "metadata",
      "Classification, publication and secondary evidence are retained in the source."
    ],
    "r03": [
      "metadata",
      "Classification, publication and secondary evidence are retained in the source."
    ],
    "s11": [
      "metadata",
      "Classification, publication and secondary evidence are retained in the source."
    ],
    "s09": [
      "navigation",
      "Topic index links."
    ],
    "s10": [
      "navigation",
      "Topic index links."
    ]
  },
  "raw_sha256": "e12f51dff964704d3326e89320eef73016fa5271b9f92a0d5f2abc2a2b5b46e3",
  "summary_sha256": "b50b3bd7f710d7735a85f09621935f70d1b5513d20b0d82e49ba143bda6bbea3"
}
-->
