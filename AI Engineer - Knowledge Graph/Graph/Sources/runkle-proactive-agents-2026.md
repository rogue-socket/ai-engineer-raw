---
type: kg-source
kg_id: runkle-proactive-agents-2026
document_key: "youtube:cjiIvQqN5eI"
raw_sha256: f409608aa6eef6094b078641f11f8aceab6e82ac8e76b8d81d68ac2605d68dcf
summary_sha256: b9cbc1ed91b7ee3f0bce19481e6f2ec483ae074604a1cfc069eff0e02700a77a
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-memory", "topic/orchestration", "topic/human-judgment"]
source_url: "https://www.youtube.com/watch?v=cjiIvQqN5eI"
published: "2026-11-30"
---
# Proactive Agent Engineering

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Raw note]] · [[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Structured note]]

[Published source](https://www.youtube.com/watch?v=cjiIvQqN5eI)

- [LangChain companion article](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sydney-runkle|Sydney Runkle]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · proposal · thesis = Human attention and review speed constrain useful autonomy. · [[#Evidence r02|r02]] [[#Evidence r04|r04]] [[#Evidence r15|r15]] [[#Evidence s01|s01]] [[#Evidence s07|s07]] ^a-3f5edbec38f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/human-attention-budget|Human attention budget]] · hypothesis · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-c62152e43002
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-wake|Wake on trigger]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-a39e9ca9d6f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] · description · [[#Evidence r06|r06]] [[#Evidence r15|r15]] [[#Evidence s02|s02]] ^a-c36ca800969c
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] · recommendation · [[#Evidence r06|r06]] [[#Evidence r10|r10]] [[#Evidence r15|r15]] [[#Evidence s04|s04]] ^a-f7a2d928f874
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-review|Request human review near the evidence]] · recommendation · [[#Evidence r09|r09]] [[#Evidence r15|r15]] [[#Evidence s04|s04]] [[#Evidence s07|s07]] ^a-b6c1572f598c
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-stay-silent|Finish without interruption]] · recommendation · [[#Evidence r06|r06]] [[#Evidence r15|r15]] [[#Evidence s07|s07]] ^a-110cfe58ff65
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-wake|Wake on trigger]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trigger|Agent trigger]] · description · origins = External event, developer schedule, or a follow-up the agent schedules. · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-9f7d816d1255
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-wake|Wake on trigger]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · [[#Evidence r06|r06]] [[#Evidence s02|s02]] ^a-84af493f5d9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Useful contribution and already authorized. · [[#Evidence r06|r06]] [[#Evidence r10|r10]] [[#Evidence r15|r15]] ^a-b831ec2e7b5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-review|Request human review near the evidence]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Action is useful and needs human judgment. · [[#Evidence r09|r09]] [[#Evidence r15|r15]] [[#Evidence s04|s04]] ^a-29a214d4f690
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-stay-silent|Finish without interruption]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = No useful interruption is justified. · [[#Evidence r06|r06]] [[#Evidence r15|r15]] [[#Evidence s07|s07]] ^a-6cc2d523f709
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/useful-interruption-rate|Useful interruption rate]] · recommendation · measure = Track actions taken on check-ins and time to draft approval, alongside noise. · [[#Evidence r06|r06]] [[#Evidence r08|r08]] [[#Evidence r15|r15]] [[#Evidence s07|s07]] ^a-fc631977ad1d
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/missed-opportunity-rate|Missed opportunity rate]] · recommendation · [[#Evidence r06|r06]] [[#Evidence r15|r15]] [[#Evidence s07|s07]] ^a-0ba3ed899584
- [[AI Engineer - Knowledge Graph/Graph/Entities/robin-pr-agent|Robin]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · illustration · evidence scope = Companion article; captions were unavailable. · examples = New PR triggers, Slack contribution decision, short review summary with size and claim action. · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence s05|s05]] [[#Evidence s08|s08]] ^a-b2b6cc5005be
- [[AI Engineer - Knowledge Graph/Graph/Entities/langchain-gtm-agent|LangChain GTM agent]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · illustration · evidence scope = Companion article. · examples = User-requested daily brief and triage of conversations by response need. · [[#Evidence r05|r05]] [[#Evidence r09|r09]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-a491de944f77
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-seed|Seed memory from precedent]] · recommendation · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-4d1f485a7405
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-update|Update from corrections]] · recommendation · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-8503ce2fa5a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-observe|Observe results after action]] · recommendation · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-93696d7a5f99
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-seed|Seed memory from precedent]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-update|Update from corrections]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-97c0390f7a2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-update|Update from corrections]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-observe|Observe results after action]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-ef7a31fbb9b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · illustration · example = Email style from sent messages, draft edits refine it, replies reveal downstream effects. · [[#Evidence r07|r07]] [[#Evidence s03|s03]] ^a-2bff3f89955c
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · recommendation · schedule = Periodically revisit traces and update, merge or expire existing memories. · [[#Evidence r08|r08]] [[#Evidence s03|s03]] ^a-75086803000d
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-rule|Runtime rule]] · recommendation · scope = Execution layer checks access and approvals independent of stored preferences. · [[#Evidence r15|r15]] [[#Evidence s07|s07]] ^a-ac0ad5a97e72
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-autonomy-expansion|Earned autonomy expansion]] · illustration · example = Move from suggested times to booking when corrections consistently drop. · [[#Evidence r10|r10]] [[#Evidence s04|s04]] ^a-04940376f0e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sydney-runkle|Sydney Runkle]] **affiliated with** [[AI Engineer - Knowledge Graph/Graph/Entities/langchain|LangChain]] · reported · [[#Evidence r02|r02]] ^a-2b82741c36e3

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and evidence sources retained.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-3f5edbec38f3|a-3f5edbec38f3]] [[#^a-2b82741c36e3|a-2b82741c36e3]]
- r03 · Raw 5–5 · Opening · metadata · Classification and evidence sources retained.
- r04 · Raw 9–9 · High-Level Overview · [[#Evidence r04|evidence]] for [[#^a-3f5edbec38f3|a-3f5edbec38f3]] [[#^a-c62152e43002|a-c62152e43002]] [[#^a-a39e9ca9d6f4|a-a39e9ca9d6f4]]
- r05 · Raw 13–13 · 1. Trigger design and useful silence · [[#Evidence r05|evidence]] for [[#^a-a39e9ca9d6f4|a-a39e9ca9d6f4]] [[#^a-9f7d816d1255|a-9f7d816d1255]] [[#^a-b2b6cc5005be|a-b2b6cc5005be]] [[#^a-a491de944f77|a-a491de944f77]]
- r06 · Raw 14–14 · 1. Trigger design and useful silence · [[#Evidence r06|evidence]] for [[#^a-c36ca800969c|a-c36ca800969c]] [[#^a-f7a2d928f874|a-f7a2d928f874]] [[#^a-110cfe58ff65|a-110cfe58ff65]] [[#^a-84af493f5d9c|a-84af493f5d9c]] [[#^a-b831ec2e7b5e|a-b831ec2e7b5e]] [[#^a-6cc2d523f709|a-6cc2d523f709]] [[#^a-fc631977ad1d|a-fc631977ad1d]] [[#^a-0ba3ed899584|a-0ba3ed899584]] [[#^a-b2b6cc5005be|a-b2b6cc5005be]]
- r07 · Raw 18–18 · 2. Memory inputs and maintenance · [[#Evidence r07|evidence]] for [[#^a-4d1f485a7405|a-4d1f485a7405]] [[#^a-8503ce2fa5a1|a-8503ce2fa5a1]] [[#^a-93696d7a5f99|a-93696d7a5f99]] [[#^a-97c0390f7a2d|a-97c0390f7a2d]] [[#^a-ef7a31fbb9b1|a-ef7a31fbb9b1]] [[#^a-2bff3f89955c|a-2bff3f89955c]]
- r08 · Raw 19–19 · 2. Memory inputs and maintenance · [[#Evidence r08|evidence]] for [[#^a-fc631977ad1d|a-fc631977ad1d]] [[#^a-75086803000d|a-75086803000d]]
- r09 · Raw 23–23 · 3. Review and earned autonomy · [[#Evidence r09|evidence]] for [[#^a-b6c1572f598c|a-b6c1572f598c]] [[#^a-29a214d4f690|a-29a214d4f690]] [[#^a-b2b6cc5005be|a-b2b6cc5005be]] [[#^a-a491de944f77|a-a491de944f77]]
- r10 · Raw 24–24 · 3. Review and earned autonomy · [[#Evidence r10|evidence]] for [[#^a-f7a2d928f874|a-f7a2d928f874]] [[#^a-b831ec2e7b5e|a-b831ec2e7b5e]] [[#^a-04940376f0e3|a-04940376f0e3]]
- r11 · Raw 28–28 · 4. Q&A pointers · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- r12 · Raw 29–29 · 4. Q&A pointers · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- r13 · Raw 30–30 · 4. Q&A pointers · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- r14 · Raw 31–31 · 4. Q&A pointers · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- r15 · Raw 35–35 · Practical implications · [[#Evidence r15|evidence]] for [[#^a-3f5edbec38f3|a-3f5edbec38f3]] [[#^a-c36ca800969c|a-c36ca800969c]] [[#^a-f7a2d928f874|a-f7a2d928f874]] [[#^a-b6c1572f598c|a-b6c1572f598c]] [[#^a-110cfe58ff65|a-110cfe58ff65]] [[#^a-b831ec2e7b5e|a-b831ec2e7b5e]] [[#^a-29a214d4f690|a-29a214d4f690]] [[#^a-6cc2d523f709|a-6cc2d523f709]] [[#^a-fc631977ad1d|a-fc631977ad1d]] [[#^a-0ba3ed899584|a-0ba3ed899584]] [[#^a-ac0ad5a97e72|a-ac0ad5a97e72]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-3f5edbec38f3|a-3f5edbec38f3]] [[#^a-c62152e43002|a-c62152e43002]]
- s02 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-a39e9ca9d6f4|a-a39e9ca9d6f4]] [[#^a-c36ca800969c|a-c36ca800969c]] [[#^a-9f7d816d1255|a-9f7d816d1255]] [[#^a-84af493f5d9c|a-84af493f5d9c]]
- s03 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-4d1f485a7405|a-4d1f485a7405]] [[#^a-8503ce2fa5a1|a-8503ce2fa5a1]] [[#^a-93696d7a5f99|a-93696d7a5f99]] [[#^a-97c0390f7a2d|a-97c0390f7a2d]] [[#^a-ef7a31fbb9b1|a-ef7a31fbb9b1]] [[#^a-2bff3f89955c|a-2bff3f89955c]] [[#^a-75086803000d|a-75086803000d]]
- s04 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-f7a2d928f874|a-f7a2d928f874]] [[#^a-b6c1572f598c|a-b6c1572f598c]] [[#^a-29a214d4f690|a-29a214d4f690]] [[#^a-04940376f0e3|a-04940376f0e3]]
- s05 · Structured 30–30 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-b2b6cc5005be|a-b2b6cc5005be]]
- s06 · Structured 31–31 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-a491de944f77|a-a491de944f77]]
- s07 · Structured 35–35 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-3f5edbec38f3|a-3f5edbec38f3]] [[#^a-b6c1572f598c|a-b6c1572f598c]] [[#^a-110cfe58ff65|a-110cfe58ff65]] [[#^a-6cc2d523f709|a-6cc2d523f709]] [[#^a-fc631977ad1d|a-fc631977ad1d]] [[#^a-0ba3ed899584|a-0ba3ed899584]] [[#^a-ac0ad5a97e72|a-ac0ad5a97e72]]
- s08 · Structured 39–39 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-b2b6cc5005be|a-b2b6cc5005be]] [[#^a-a491de944f77|a-a491de944f77]]
- s09 · Structured 43–43 · Knowledge graph · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- s10 · Structured 44–44 · Knowledge graph · navigation · Chapter pointers and topic links; chapter markers alone do not support additional claims.
- s11 · Structured 48–48 · Source · metadata · Classification and evidence sources retained.

### Evidence r02

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Opening · lines 3–3

> **Source:** [Proactive Agent Engineering — Sydney Runkle, LangChain](https://www.youtube.com/watch?v=cjiIvQqN5eI), published by AI Engineer on 2026-11-30 (29m 31s).

### Evidence r04

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · High-Level Overview · lines 9–9

> Proactive agents work asynchronously toward ongoing goals. They can start when something changes or when a scheduled check is due. Runkle’s thesis is that human attention becomes the limiting resource as agents take on longer-running work. Memory helps the agent decide what matters, and the review interface helps the human respond quickly when judgment is needed. [1:18](https://youtu.be/cjiIvQqN5eI?t=78) · [6:18](https://youtu.be/cjiIvQqN5eI?t=378)

### Evidence r05

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 1. Trigger design and useful silence · lines 13–13

> - Triggers can come from an external event, a schedule set by the developer, or a follow-up the agent schedules. LangChain’s Robin reviews newly opened PRs, while its GTM agent can set up a daily brief after a user asks for one. [4:04](https://youtu.be/cjiIvQqN5eI?t=244) · [Companion article](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents)

### Evidence r06

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 1. Trigger design and useful silence · lines 14–14

> - A trigger creates an opportunity to act. The decision to interrupt is separate. Runkle’s framework distinguishes useful action, useful silence, noise, and missed opportunities. Robin uses a decision model to judge when it can contribute to a Slack conversation. [13:53](https://youtu.be/cjiIvQqN5eI?t=833)

### Evidence r07

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 2. Memory inputs and maintenance · lines 18–18

> - Start with precedent, learn from edits and rejections, then observe what happened after an action. For an email assistant, sent messages can establish style, draft revisions can refine it, and replies can show which approaches work. [8:04](https://youtu.be/cjiIvQqN5eI?t=484)

### Evidence r08

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 2. Memory inputs and maintenance · lines 19–19

> - A scheduled consolidation job, or “dreaming,” reviews recent traces and updates memory. The maintenance questions are what matters, what has expired, and whether the new information should update an existing memory. Track whether people act on check-ins or approve drafts faster. [12:09](https://youtu.be/cjiIvQqN5eI?t=729) · [26:57](https://youtu.be/cjiIvQqN5eI?t=1617)

### Evidence r09

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 3. Review and earned autonomy · lines 23–23

> - Put the decision and relevant evidence together in a review surface people already use. Robin’s PR review request in Slack includes a short summary, the change size, and a way to claim the review. The GTM agent’s interface distinguishes conversations that need a response from those that can wait or need no response. [15:03](https://youtu.be/cjiIvQqN5eI?t=903) · [18:29](https://youtu.be/cjiIvQqN5eI?t=1109)

### Evidence r10

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · 3. Review and earned autonomy · lines 24–24

> - Expand autonomy for specific actions as corrections become less frequent. Runkle’s example is moving from proposed meeting times to direct booking once the suggested times consistently match the user’s preferences. [16:58](https://youtu.be/cjiIvQqN5eI?t=1018)

### Evidence r15

[[AI Engineer - Raw/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Practical implications · lines 35–35

> Start with one event and three possible outcomes: act, ask, or stay silent. Track useful interruptions and missed events alongside task outcomes. Keep the approval decision close to the evidence so reviewers can correct the agent efficiently. Treat memory as a changing record of preferences and outcomes, while keeping permission checks in the execution layer. These are design implications drawn from the sources rather than measured results from the talk.

### Evidence s01

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Overview · lines 20–20

> Runkle describes agents that wake independently and pursue an ongoing goal across runs. As their ability to act increases, the quality of their interruptions and the speed of human review become constraints on useful autonomy.

### Evidence s02

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Key concepts and mechanisms · lines 24–24

> - Separate the event that wakes an agent from the decision to act or notify. Incoming events, operator schedules, and follow-ups scheduled by the agent can all trigger a run.

### Evidence s03

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Key concepts and mechanisms · lines 25–25

> - Seed memory from existing context, update it from feedback, and observe what happens after an action. A scheduled consolidation job can merge repeats, revisit importance, and expire stale context.

### Evidence s04

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Key concepts and mechanisms · lines 26–26

> - Design review requests that put a decision next to the evidence. Increase autonomy for individual actions as the agent demonstrates that it applies preferences reliably.

### Evidence s05

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Evidence and examples · lines 30–30

> - LangChain describes Robin starting PR reviews on new PRs and giving reviewers a compact Slack handoff with a summary and a way to take ownership.

### Evidence s06

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Evidence and examples · lines 31–31

> - Its GTM agent illustrates user-requested recurring briefs and a review surface that distinguishes conversations needing attention from those that can wait.

### Evidence s07

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Practical implications · lines 35–35

> Track useful interruptions and missed opportunities alongside task outcomes. A run can finish successfully without creating a notification. Permission and approval checks belong in the execution layer.

### Evidence s08

[[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Source note]] · Evidence limits · lines 39–39

> The publisher’s chapter markers locate the topics. The named product examples come from Runkle’s companion article. The full captions were unavailable.

<!-- kg-data
{
  "id": "runkle-proactive-agents-2026",
  "raw": "Proactive Agent Engineering — Sydney Runkle, LangChain.md",
  "title": "Proactive Agent Engineering",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=cjiIvQqN5eI",
  "published": "2026-11-30",
  "entities": {
    "sydney-runkle": [
      "Sydney Runkle",
      "person",
      "LangChain speaker and author discussing proactive agents."
    ],
    "langchain": [
      "LangChain",
      "organization",
      "Developer of Robin and GTM agent examples reported by Runkle."
    ],
    "proactive-agent-loop": [
      "Proactive agent loop",
      "process",
      "Wake on a relevant trigger, use cross-run context, decide whether to act or ask, and observe the outcome."
    ],
    "proactive-wake": [
      "Wake on trigger",
      "step",
      "Start a run from an external event, operator schedule or agent-scheduled follow-up."
    ],
    "proactive-decide": [
      "Decide whether to act or interrupt",
      "step",
      "Evaluate the contribution using context and choose action, review or silence."
    ],
    "proactive-act": [
      "Act within the earned permissions",
      "step",
      "Execute a bounded useful action when evidence and permissions allow."
    ],
    "proactive-review": [
      "Request human review near the evidence",
      "step",
      "Present decision, evidence and ownership handoff in the user's working interface."
    ],
    "proactive-stay-silent": [
      "Finish without interruption",
      "step",
      "Do not notify when interruption would not add value."
    ],
    "agent-trigger": [
      "Agent trigger",
      "event",
      "External event, recurring operator schedule, or follow-up scheduled by the agent."
    ],
    "human-attention-budget": [
      "Human attention budget",
      "concept",
      "Scarce time and focus available for reviews and interruptions."
    ],
    "useful-interruption-rate": [
      "Useful interruption rate",
      "metric",
      "Frequency of agent check-ins that lead to useful user action or accepted work."
    ],
    "missed-opportunity-rate": [
      "Missed opportunity rate",
      "metric",
      "Frequency of relevant events that the agent failed to handle."
    ],
    "robin-pr-agent": [
      "Robin",
      "agent",
      "LangChain agent described as providing proactive pull-request and Slack assistance."
    ],
    "langchain-gtm-agent": [
      "LangChain GTM agent",
      "agent",
      "Agent showing scheduled briefs and conversation triage in the companion article."
    ],
    "proactive-memory-feedback": [
      "Proactive memory feedback",
      "process",
      "Seed from precedent, update from edits and rejections, then observe downstream outcomes."
    ],
    "proactive-memory-seed": [
      "Seed memory from precedent",
      "step",
      "Use existing records such as sent email as initial preference evidence."
    ],
    "proactive-memory-update": [
      "Update from corrections",
      "step",
      "Use edits or rejection as signals to refine memory."
    ],
    "proactive-memory-observe": [
      "Observe results after action",
      "step",
      "Check downstream outcomes such as replies and approvals."
    ],
    "proactive-autonomy-expansion": [
      "Earned autonomy expansion",
      "rule",
      "Expand an individual action's permissions when observed corrections stay low and behavior matches preference."
    ]
  },
  "claims": [
    [
      "sydney-runkle",
      "proposes",
      "proactive-agent-loop",
      "proposal",
      [
        "r02",
        "r04",
        "r15",
        "s01",
        "s07"
      ],
      {
        "thesis": "Human attention and review speed constrain useful autonomy."
      }
    ],
    [
      "proactive-agent-loop",
      "has_constraint",
      "human-attention-budget",
      "hypothesis",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "proactive-agent-loop",
      "has_step",
      "proactive-wake",
      "description",
      [
        "r04",
        "r05",
        "s02"
      ]
    ],
    [
      "proactive-agent-loop",
      "has_step",
      "proactive-decide",
      "description",
      [
        "r06",
        "r15",
        "s02"
      ]
    ],
    [
      "proactive-agent-loop",
      "has_step",
      "proactive-act",
      "recommendation",
      [
        "r06",
        "r10",
        "r15",
        "s04"
      ]
    ],
    [
      "proactive-agent-loop",
      "has_step",
      "proactive-review",
      "recommendation",
      [
        "r09",
        "r15",
        "s04",
        "s07"
      ]
    ],
    [
      "proactive-agent-loop",
      "has_step",
      "proactive-stay-silent",
      "recommendation",
      [
        "r06",
        "r15",
        "s07"
      ]
    ],
    [
      "proactive-wake",
      "consumes",
      "agent-trigger",
      "description",
      [
        "r05",
        "s02"
      ],
      {
        "origins": "External event, developer schedule, or a follow-up the agent schedules."
      }
    ],
    [
      "proactive-wake",
      "precedes",
      "proactive-decide",
      "description",
      [
        "r06",
        "s02"
      ],
      {
        "workflow": "proactive-agent-loop"
      }
    ],
    [
      "proactive-decide",
      "branches_to",
      "proactive-act",
      "recommendation",
      [
        "r06",
        "r10",
        "r15"
      ],
      {
        "workflow": "proactive-agent-loop",
        "condition": "Useful contribution and already authorized."
      }
    ],
    [
      "proactive-decide",
      "branches_to",
      "proactive-review",
      "recommendation",
      [
        "r09",
        "r15",
        "s04"
      ],
      {
        "workflow": "proactive-agent-loop",
        "condition": "Action is useful and needs human judgment."
      }
    ],
    [
      "proactive-decide",
      "branches_to",
      "proactive-stay-silent",
      "recommendation",
      [
        "r06",
        "r15",
        "s07"
      ],
      {
        "workflow": "proactive-agent-loop",
        "condition": "No useful interruption is justified."
      }
    ],
    [
      "proactive-agent-loop",
      "has_metric",
      "useful-interruption-rate",
      "recommendation",
      [
        "r06",
        "r08",
        "r15",
        "s07"
      ],
      {
        "measure": "Track actions taken on check-ins and time to draft approval, alongside noise."
      }
    ],
    [
      "proactive-agent-loop",
      "has_metric",
      "missed-opportunity-rate",
      "recommendation",
      [
        "r06",
        "r15",
        "s07"
      ]
    ],
    [
      "robin-pr-agent",
      "implements",
      "proactive-agent-loop",
      "illustration",
      [
        "r05",
        "r06",
        "r09",
        "s05",
        "s08"
      ],
      {
        "evidence_scope": "Companion article; captions were unavailable.",
        "examples": "New PR triggers, Slack contribution decision, short review summary with size and claim action."
      }
    ],
    [
      "langchain-gtm-agent",
      "implements",
      "proactive-agent-loop",
      "illustration",
      [
        "r05",
        "r09",
        "s06",
        "s08"
      ],
      {
        "evidence_scope": "Companion article.",
        "examples": "User-requested daily brief and triage of conversations by response need."
      }
    ],
    [
      "proactive-memory-feedback",
      "has_step",
      "proactive-memory-seed",
      "recommendation",
      [
        "r07",
        "s03"
      ]
    ],
    [
      "proactive-memory-feedback",
      "has_step",
      "proactive-memory-update",
      "recommendation",
      [
        "r07",
        "s03"
      ]
    ],
    [
      "proactive-memory-feedback",
      "has_step",
      "proactive-memory-observe",
      "recommendation",
      [
        "r07",
        "s03"
      ]
    ],
    [
      "proactive-memory-seed",
      "precedes",
      "proactive-memory-update",
      "recommendation",
      [
        "r07",
        "s03"
      ],
      {
        "workflow": "proactive-memory-feedback"
      }
    ],
    [
      "proactive-memory-update",
      "precedes",
      "proactive-memory-observe",
      "recommendation",
      [
        "r07",
        "s03"
      ],
      {
        "workflow": "proactive-memory-feedback"
      }
    ],
    [
      "proactive-memory-feedback",
      "uses",
      "agent-memory-note",
      "illustration",
      [
        "r07",
        "s03"
      ],
      {
        "example": "Email style from sent messages, draft edits refine it, replies reveal downstream effects."
      }
    ],
    [
      "proactive-agent-loop",
      "uses",
      "memory-consolidation",
      "recommendation",
      [
        "r08",
        "s03"
      ],
      {
        "schedule": "Periodically revisit traces and update, merge or expire existing memories."
      }
    ],
    [
      "proactive-act",
      "enforces",
      "runtime-rule",
      "recommendation",
      [
        "r15",
        "s07"
      ],
      {
        "scope": "Execution layer checks access and approvals independent of stored preferences."
      }
    ],
    [
      "proactive-act",
      "applies",
      "proactive-autonomy-expansion",
      "illustration",
      [
        "r10",
        "s04"
      ],
      {
        "example": "Move from suggested times to booking when corrections consistently drop."
      }
    ],
    [
      "sydney-runkle",
      "affiliated_with",
      "langchain",
      "reported",
      [
        "r02"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification and evidence sources retained."
    ],
    "r03": [
      "metadata",
      "Classification and evidence sources retained."
    ],
    "s11": [
      "metadata",
      "Classification and evidence sources retained."
    ],
    "r11": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ],
    "r12": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ],
    "r13": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ],
    "r14": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ],
    "s09": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ],
    "s10": [
      "navigation",
      "Chapter pointers and topic links; chapter markers alone do not support additional claims."
    ]
  },
  "related_sources": [
    {
      "title": "LangChain companion article",
      "url": "https://www.langchain.com/blog/what-weve-learned-building-proactive-agents"
    }
  ],
  "raw_sha256": "f409608aa6eef6094b078641f11f8aceab6e82ac8e76b8d81d68ac2605d68dcf",
  "summary_sha256": "b9cbc1ed91b7ee3f0bce19481e6f2ec483ae074604a1cfc069eff0e02700a77a"
}
-->
