---
type: kg-source
kg_id: pocock-codebase-readiness
document_key: "youtube:uC44zFz7JSM"
raw_sha256: f3424e10659ae4a01e0422c155cb887c5932f4c10bcf27dc53ebbc014a686f9d
summary_sha256: e013e098a850ad47e39c86a6f1f30246fe3ac64ee120ef7921cfae03052f77e8
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-design", "topic/verification"]
source_url: "https://www.youtube.com/watch?v=uC44zFz7JSM"
published: "2026-02-26"
---
# Your Codebase Is Not Ready for AI

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Raw note]] · [[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Structured note]]

[Published source](https://www.youtube.com/watch?v=uC44zFz7JSM)

- [Video transcript](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf)
- [Companion article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock|Matt Pocock]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-readiness-talk|Your Codebase Is Not Ready for AI]] · reported · [[#Evidence r02|r02]] ^a-8eb798945c63
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-readiness-talk|Your Codebase Is Not Ready for AI]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-oriented-repository-layout|Domain-oriented repository layout]] · recommendation · example = Thumbnail editor, video editor and authentication have explicit domains and clear cross-module interfaces. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s05|s05]] ^a-944744d8e776
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-oriented-repository-layout|Domain-oriented repository layout]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-22d5fdb2e51b
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-software-module|Deep software module]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] · definition · influence = John Ousterhout, A Philosophy of Software Design. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] [[#Evidence s04|s04]] ^a-e65079301238
- [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] · recommendation · ownership = People own publicly observable guarantees, and agents can change implementations within them. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-bcf20b719036
- [[AI Engineer - Knowledge Graph/Graph/Entities/module-boundary-test|Module boundary behavior test]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] · recommendation · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-4216047d1f97
- [[AI Engineer - Knowledge Graph/Graph/Entities/product-requirements-document|Product requirements document]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/module-public-contract|Module public contract]] · recommendation · scope = Name modules, affected interfaces and verification steps in proposed changes. · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-276187fbad88
- [[AI Engineer - Knowledge Graph/Graph/Entities/typescript-effect|Effect for TypeScript]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/domain-oriented-repository-layout|Domain-oriented repository layout]] · illustration · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-0136476fe115
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-readiness-talk|Your Codebase Is Not Ready for AI]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] · inferred · reasoning = The vault note applies the video's module-boundary advice to one verifiable change. It labels the source a design argument and supplies no benchmark results. · [[#Evidence r08|r08]] [[#Evidence s07|s07]] [[#Evidence s08|s08]] ^a-948c63beb737
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-boundary-check|Add a behavior test through interface]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/module-boundary-test|Module boundary behavior test]] · recommendation · [[#Evidence r08|r08]] ^a-e3e3da6c7f72
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-delegate-change|Delegate bounded implementation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] · recommendation · measure = ['unrelated files explored', 'verification time'] · [[#Evidence r08|r08]] ^a-fa936aa690ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-identify-contract|Identify public operations]] · recommendation · [[#Evidence r08|r08]] ^a-c12407db074e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-boundary-check|Add a behavior test through interface]] · recommendation · [[#Evidence r08|r08]] ^a-7fad2416ed96
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-delegate-change|Delegate bounded implementation]] · recommendation · [[#Evidence r08|r08]] ^a-9bdcfc02a5e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-identify-contract|Identify public operations]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-boundary-check|Add a behavior test through interface]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] · [[#Evidence r08|r08]] ^a-5e6dbf068a98
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-boundary-check|Add a behavior test through interface]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-delegate-change|Delegate bounded implementation]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-module-bounded-change|Pocock bounded-module trial]] · [[#Evidence r08|r08]] ^a-8459ee1c7ddc

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-8eb798945c63|a-8eb798945c63]]
- r03 · Raw 5–5 · Opening · metadata · Vault classification and direct source link.
- r04 · Raw 9–9 · High-Level Overview · [[#Evidence r04|evidence]] for [[#^a-944744d8e776|a-944744d8e776]]
- r05 · Raw 13–13 · 1. Make the repository reflect the domain · [[#Evidence r05|evidence]] for [[#^a-944744d8e776|a-944744d8e776]] [[#^a-22d5fdb2e51b|a-22d5fdb2e51b]]
- r06 · Raw 17–17 · 2. Use deep modules as delegation boundaries · [[#Evidence r06|evidence]] for [[#^a-22d5fdb2e51b|a-22d5fdb2e51b]] [[#^a-e65079301238|a-e65079301238]] [[#^a-bcf20b719036|a-bcf20b719036]] [[#^a-4216047d1f97|a-4216047d1f97]]
- r07 · Raw 21–21 · 3. Carry those boundaries into planning and testing · [[#Evidence r07|evidence]] for [[#^a-bcf20b719036|a-bcf20b719036]] [[#^a-4216047d1f97|a-4216047d1f97]] [[#^a-276187fbad88|a-276187fbad88]] [[#^a-0136476fe115|a-0136476fe115]]
- r08 · Raw 25–25 · Practical implication · [[#Evidence r08|evidence]] for [[#^a-948c63beb737|a-948c63beb737]] [[#^a-e3e3da6c7f72|a-e3e3da6c7f72]] [[#^a-fa936aa690ec|a-fa936aa690ec]] [[#^a-c12407db074e|a-c12407db074e]] [[#^a-7fad2416ed96|a-7fad2416ed96]] [[#^a-9bdcfc02a5e7|a-9bdcfc02a5e7]] [[#^a-5e6dbf068a98|a-5e6dbf068a98]] [[#^a-8459ee1c7ddc|a-8459ee1c7ddc]]
- s01 · Structured 19–19 · Overview · [[#Evidence s01|evidence]] for [[#^a-944744d8e776|a-944744d8e776]]
- s02 · Structured 23–23 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-944744d8e776|a-944744d8e776]]
- s03 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-e65079301238|a-e65079301238]]
- s04 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-e65079301238|a-e65079301238]] [[#^a-4216047d1f97|a-4216047d1f97]]
- s05 · Structured 29–29 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-944744d8e776|a-944744d8e776]]
- s06 · Structured 30–30 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-276187fbad88|a-276187fbad88]] [[#^a-0136476fe115|a-0136476fe115]]
- s07 · Structured 34–34 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-948c63beb737|a-948c63beb737]]
- s08 · Structured 38–38 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-948c63beb737|a-948c63beb737]]
- s09 · Structured 42–42 · Knowledge graph · navigation · Section labels and topic links.
- s10 · Structured 43–43 · Knowledge graph · navigation · Section labels and topic links.
- s11 · Structured 47–47 · Source · metadata · Vault classification and direct source link.

### Evidence r02

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Opening · lines 3–3

> **Source:** [Your codebase is NOT ready for AI (here’s how to fix it)](https://www.youtube.com/watch?v=uC44zFz7JSM), published by Matt Pocock on 2026-02-26 (8m 50s).

### Evidence r04

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · High-Level Overview · lines 9–9

> Pocock argues that repository structure shapes an agent’s output more than prompt tweaks or extra rules in `AGENTS.md`. A fresh session has to reconstruct where responsibilities live and how to verify changes. Unclear boundaries and slow feedback make developers do that work repeatedly, too. [Transcript, pp. 1–2](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=1)

### Evidence r05

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · 1. Make the repository reflect the domain · lines 13–13

> Pocock sketches a codebase with features such as thumbnail editing, video editing, and authentication. The developer sees those groups, but unrestricted cross-imports and a jumbled file layout hide them from a newcomer. He recommends making the groupings visible in the repository and routing callers through clear public interfaces. [Transcript, p. 2](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=2)

### Evidence r06

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · 2. Use deep modules as delegation boundaries · lines 17–17

> A *deep module*, from John Ousterhout’s *A Philosophy of Software Design*, puts substantial behavior behind a small interface. An agent can read that interface and open the internals only when its task calls for them. Pocock treats the module as a *grey box*: the developer owns the public contract, tests specify observable behavior, and the agent can change the implementation within that boundary. Humans can still inspect the implementation when performance or design judgment matters. [Companion article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love)

### Evidence r07

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · 3. Carry those boundaries into planning and testing · lines 21–21

> Identify the affected modules, interface changes, and verification steps when writing a PRD or implementation issue. Fast boundary tests help a fresh agent see the effects of a change. Pocock mentions Effect as one way he implements these boundaries in TypeScript. [Transcript, p. 3](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=3)

### Evidence r08

[[AI Engineer - Raw/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Practical implication · lines 25–25

> Pick one feature that is hard to trace. Document its public operations, add a test that exercises one important behavior through that interface, then ask the agent to make a bounded change. Check how many unrelated files it needed to inspect and how quickly it could verify the result. This is an application of Pocock’s advice. The video presents a design argument, without benchmark results.

### Evidence s01

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Overview · lines 19–19

> Pocock argues that repository structure and test feedback shape how effectively a coding agent can navigate, change, and verify work. A fresh session needs to recover the boundaries that an experienced developer already sees.

### Evidence s02

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 23–23

> - Make the domain visible in the file layout. Group cohesive responsibilities and have callers use a small public interface.

### Evidence s03

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 24–24

> - A deep module carries substantial behavior behind a simple contract. Its interface gives an agent enough information to use it, with implementation details available when needed.

### Evidence s04

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 25–25

> - Keep interface design and important guarantees under human ownership. Test observable behavior at the boundary, then delegate implementation changes within that scope.

### Evidence s05

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Evidence and examples · lines 29–29

> - The video sketches an editor with separate thumbnail, video, and authentication responsibilities to show why a tangle of imports hides the domain map.

### Evidence s06

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Evidence and examples · lines 30–30

> - Pocock suggests naming the affected modules, interface changes, and relevant checks in specs and implementation issues. He mentions Effect as one way he implements module boundaries in TypeScript.

### Evidence s07

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Practical implications · lines 34–34

> Start with one area whose behavior is hard to trace. Compare how many files a fresh session needs and how quickly a boundary test can confirm the change.

### Evidence s08

[[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Source note]] · Evidence limits · lines 38–38

> This is a design argument without benchmark results. The companion article and published transcript support the extraction.

<!-- kg-data
{
  "id": "pocock-codebase-readiness",
  "raw": "Your Codebase Is Not Ready for AI — Matt Pocock.md",
  "title": "Your Codebase Is Not Ready for AI",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=uC44zFz7JSM",
  "published": "2026-02-26",
  "entities": {
    "pocock-codebase-readiness-talk": [
      "Your Codebase Is Not Ready for AI",
      "artifact",
      "Pocock's argument for domain-oriented file layout, deep modules and fast behavioral feedback."
    ],
    "domain-oriented-repository-layout": [
      "Domain-oriented repository layout",
      "method",
      "Place cohesive code near related behaviors and constrain cross-module calls through interfaces."
    ],
    "module-public-contract": [
      "Module public contract",
      "artifact",
      "Small interface and behavioral commitments retained by humans while delegating internals."
    ],
    "module-boundary-test": [
      "Module boundary behavior test",
      "method",
      "Exercise a module through public operations so tests verify behavior rather than coupling to internals."
    ],
    "typescript-effect": [
      "Effect for TypeScript",
      "implementation",
      "Library Pocock mentions for module and service boundaries."
    ],
    "pocock-module-bounded-change": [
      "Pocock bounded-module trial",
      "process",
      "Select a hard-to-trace domain component, define public operations and verification, then measure a bounded delegated change."
    ],
    "pocock-module-identify-contract": [
      "Identify public operations",
      "step",
      "Choose a cohesive feature and state its external behavior."
    ],
    "pocock-module-boundary-check": [
      "Add a behavior test through interface",
      "step",
      "Capture one significant external behavior using the module contract."
    ],
    "pocock-module-delegate-change": [
      "Delegate bounded implementation",
      "step",
      "Ask for a controlled change and inspect how much exploration and verification it needs."
    ]
  },
  "claims": [
    [
      "matt-pocock",
      "author_of",
      "pocock-codebase-readiness-talk",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "pocock-codebase-readiness-talk",
      "proposes",
      "domain-oriented-repository-layout",
      "recommendation",
      [
        "r04",
        "r05",
        "s01",
        "s02",
        "s05"
      ],
      {
        "example": "Thumbnail editor, video editor and authentication have explicit domains and clear cross-module interfaces."
      }
    ],
    [
      "domain-oriented-repository-layout",
      "uses",
      "module-public-contract",
      "recommendation",
      [
        "r05",
        "r06"
      ]
    ],
    [
      "deep-software-module",
      "has_part",
      "module-public-contract",
      "definition",
      [
        "r06",
        "s03",
        "s04"
      ],
      {
        "influence": "John Ousterhout, A Philosophy of Software Design."
      }
    ],
    [
      "module-public-contract",
      "applies",
      "architecture-boundary",
      "recommendation",
      [
        "r06",
        "r07"
      ],
      {
        "ownership": "People own publicly observable guarantees, and agents can change implementations within them."
      }
    ],
    [
      "module-boundary-test",
      "validates",
      "module-public-contract",
      "recommendation",
      [
        "r06",
        "r07",
        "s04"
      ]
    ],
    [
      "product-requirements-document",
      "records",
      "module-public-contract",
      "recommendation",
      [
        "r07",
        "s06"
      ],
      {
        "scope": "Name modules, affected interfaces and verification steps in proposed changes."
      }
    ],
    [
      "typescript-effect",
      "supports",
      "domain-oriented-repository-layout",
      "illustration",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "pocock-codebase-readiness-talk",
      "proposes",
      "pocock-module-bounded-change",
      "inferred",
      [
        "r08",
        "s07",
        "s08"
      ],
      {
        "reasoning": "The vault note applies the video's module-boundary advice to one verifiable change. It labels the source a design argument and supplies no benchmark results."
      }
    ],
    [
      "pocock-module-boundary-check",
      "uses",
      "module-boundary-test",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "pocock-module-delegate-change",
      "uses",
      "architecture-boundary",
      "recommendation",
      [
        "r08"
      ],
      {
        "measure": [
          "unrelated files explored",
          "verification time"
        ]
      }
    ],
    [
      "pocock-module-bounded-change",
      "has_step",
      "pocock-module-identify-contract",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "pocock-module-bounded-change",
      "has_step",
      "pocock-module-boundary-check",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "pocock-module-bounded-change",
      "has_step",
      "pocock-module-delegate-change",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "pocock-module-identify-contract",
      "precedes",
      "pocock-module-boundary-check",
      "recommendation",
      [
        "r08"
      ],
      {
        "workflow": "pocock-module-bounded-change"
      }
    ],
    [
      "pocock-module-boundary-check",
      "precedes",
      "pocock-module-delegate-change",
      "recommendation",
      [
        "r08"
      ],
      {
        "workflow": "pocock-module-bounded-change"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r03": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s11": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s09": [
      "navigation",
      "Section labels and topic links."
    ],
    "s10": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "related_sources": [
    {
      "title": "Video transcript",
      "url": "https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf"
    },
    {
      "title": "Companion article",
      "url": "https://www.aihero.dev/how-to-make-codebases-ai-agents-love"
    }
  ],
  "raw_sha256": "f3424e10659ae4a01e0422c155cb887c5932f4c10bcf27dc53ebbc014a686f9d",
  "summary_sha256": "e013e098a850ad47e39c86a6f1f30246fe3ac64ee120ef7921cfae03052f77e8"
}
-->
