---
type: kg-source
kg_id: corbitt-art-e-2025
document_key: "youtube:gEDl9C8s_-4"
raw_sha256: 2217d550bc45332e58f6dca6b5522b5e2e33120a38deef21c004f83a0dc95d23
summary_sha256: d2baeefbfd11fabb5a9bfc2b40e6c15fb2d507091e6cdd8f78b261a5756fcf8c
source_kind: talk
tags: ["kg/source", "source/talk", "topic/reinforcement-learning", "topic/rl-environments", "topic/post-training"]
source_url: "https://www.youtube.com/watch?v=gEDl9C8s_-4"
published: "2025-07-19"
---
# How to Train Your Agent

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Raw note]] · [[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Structured note]]

[Published source](https://www.youtube.com/watch?v=gEDl9C8s_-4)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/openpipe|OpenPipe]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e|ART·E]] · description · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-b4a3760829ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e|ART·E]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-inbox-harness|ART·E inbox search harness]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-f694c63f661c
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-environment|ART·E email environment]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-7251d8e97cd1
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-environment|ART·E email environment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/enron-inboxes|Historical Enron inboxes]] · description · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-7b7dc3bbbb81
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-environment|ART·E email environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-inbox-harness|ART·E inbox search harness]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-c4261695afa8
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] · recommendation · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-593198e51b1b
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-cc7d020cd117
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] · description · [[#Evidence r06|r06]] ^a-6e9602355cf0
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-final-eval|Evaluate the trained ART·E agent]] · description · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-51dad1dfc7a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-f00689e1e7b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-f0f2f9c63638
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-final-eval|Evaluate the trained ART·E agent]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-f9a2d5733cb9
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-50c580f22fee
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-62a1e299eb06
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-latency|Agent latency]] · description · [[#Evidence s02|s02]] ^a-a4e6fa54389a
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/enron-inboxes|Historical Enron inboxes]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-04d446c816ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/evidence-grounded-question|Evidence-grounded question]] · description · selection = Filter implausible generated questions. · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-2c11e0004c66
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-answer|Reference answer]] · description · alongside = Supporting source email. · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-39574c32cb80
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-answer|Reference answer]] · description · role = Score alternative wording of agent answers against the expected answer. · context = ART·E · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-5914ce7c66ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · description · [[#Evidence r06|r06]] ^a-aab9dff0dc0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen2-5-14b|Qwen2.5-14B]] · description · [[#Evidence r06|r06]] ^a-6f41b3a1ef94
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-trained-qwen|ART·E-tuned Qwen2.5-14B]] · description · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-4e4252988b77
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · primary = Answer correctness · secondary = Fewer search turns and explicit abstention instead of a wrong answer. · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-2db311ff0c2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-search-turns|Email search turn count]] · description · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-872be92da13c
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/calibrated-abstention|Evidence-based abstention]] · description · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-eee5856efcbe
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-trained-qwen|ART·E-tuned Qwen2.5-14B]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-b0a8ee7458b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/o3|o3]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-455eaff92962
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **has value** 96 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-trained-qwen|ART·E-tuned Qwen2.5-14B]] · workload = Generated questions over historical Enron inboxes. · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-7546bbc2cc19
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **has value** 90 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/o3|o3]] · condition = Prompted baseline · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-9c5c95054e80
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-latency|Agent latency]] · reported · attribution = Smaller model and fewer inbox search turns. · [[#Evidence s05|s05]] ^a-b513c714d185
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has value** 80 USD · reported · measurement = GPU use in the reported project · approximate = True · [[#Evidence r06|r06]] ^a-f9607c140e3d
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has value** 1 engineering week · reported · measurement = Experienced engineering time · approximate = True · [[#Evidence r06|r06]] ^a-fa6b40fb1f47
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-spoken-comparison|ART·E versus prompted o3]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/kyle-corbitt|Kyle Corbitt]] · reported · [[#Evidence r02|r02]] [[#Evidence r06|r06]] ^a-04ae5615ce0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-description-comparison|ART·E versus o4-mini in video description]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/o4-mini|o4-mini]] · reported · [[#Evidence s07|s07]] ^a-74f1380bb1f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-description-comparison|ART·E versus o4-mini in video description]] **has value** 74 % · reported · condition = Baseline · model = [[AI Engineer - Knowledge Graph/Graph/Entities/o4-mini|o4-mini]] · version = Video description · setup = Limited methodological detail · [[#Evidence s07|s07]] ^a-d8894cb4ab35
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-description-comparison|ART·E versus o4-mini in video description]] **has value** 94 % · reported · condition = Trained model · version = Video description · setup = Limited methodological detail · [[#Evidence s07|s07]] ^a-09421c13520d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-inspection|Rollout inspection]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-hacking|Reward hacking]] · description · signal = Unexpected reward increase despite task failure. · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-64d78eb83ddd
- [[AI Engineer - Knowledge Graph/Graph/Entities/kyle-corbitt|Kyle Corbitt]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-inspection|Rollout inspection]] · recommendation · checks = True task success, tool use, supporting evidence, and missing scoring constraints. · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-1c1272a3bddf

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Publication, citations, or category retained in the source note.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-b4a3760829ed|a-b4a3760829ed]] [[#^a-04ae5615ce0c|a-04ae5615ce0c]]
- r03 · Raw 5–5 · Opening · [[#Evidence r03|evidence]] for [[#^a-b4a3760829ed|a-b4a3760829ed]]
- r04 · Raw 9–9 · 1. Establish a prompted baseline · [[#Evidence r04|evidence]] for [[#^a-f694c63f661c|a-f694c63f661c]] [[#^a-7251d8e97cd1|a-7251d8e97cd1]] [[#^a-c4261695afa8|a-c4261695afa8]] [[#^a-593198e51b1b|a-593198e51b1b]] [[#^a-f00689e1e7b9|a-f00689e1e7b9]] [[#^a-50c580f22fee|a-50c580f22fee]] [[#^a-62a1e299eb06|a-62a1e299eb06]]
- r05 · Raw 13–13 · 2. Generate questions from known evidence · [[#Evidence r05|evidence]] for [[#^a-7251d8e97cd1|a-7251d8e97cd1]] [[#^a-7b7dc3bbbb81|a-7b7dc3bbbb81]] [[#^a-cc7d020cd117|a-cc7d020cd117]] [[#^a-f0f2f9c63638|a-f0f2f9c63638]] [[#^a-04d446c816ee|a-04d446c816ee]] [[#^a-2c11e0004c66|a-2c11e0004c66]] [[#^a-39574c32cb80|a-39574c32cb80]] [[#^a-5914ce7c66ae|a-5914ce7c66ae]]
- r06 · Raw 17–17 · 3. Reward accuracy, then efficiency and abstention · [[#Evidence r06|evidence]] for [[#^a-6e9602355cf0|a-6e9602355cf0]] [[#^a-51dad1dfc7a4|a-51dad1dfc7a4]] [[#^a-f00689e1e7b9|a-f00689e1e7b9]] [[#^a-f0f2f9c63638|a-f0f2f9c63638]] [[#^a-f9a2d5733cb9|a-f9a2d5733cb9]] [[#^a-aab9dff0dc0a|a-aab9dff0dc0a]] [[#^a-6f41b3a1ef94|a-6f41b3a1ef94]] [[#^a-4e4252988b77|a-4e4252988b77]] [[#^a-2db311ff0c2f|a-2db311ff0c2f]] [[#^a-872be92da13c|a-872be92da13c]] [[#^a-eee5856efcbe|a-eee5856efcbe]] [[#^a-b0a8ee7458b8|a-b0a8ee7458b8]] [[#^a-455eaff92962|a-455eaff92962]] [[#^a-7546bbc2cc19|a-7546bbc2cc19]] [[#^a-9c5c95054e80|a-9c5c95054e80]] [[#^a-f9607c140e3d|a-f9607c140e3d]] [[#^a-fa6b40fb1f47|a-fa6b40fb1f47]] [[#^a-04ae5615ce0c|a-04ae5615ce0c]]
- r07 · Raw 21–21 · 4. Inspect surprising changes in reward · [[#Evidence r07|evidence]] for [[#^a-64d78eb83ddd|a-64d78eb83ddd]] [[#^a-1c1272a3bddf|a-1c1272a3bddf]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-f694c63f661c|a-f694c63f661c]] [[#^a-7251d8e97cd1|a-7251d8e97cd1]] [[#^a-c4261695afa8|a-c4261695afa8]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-593198e51b1b|a-593198e51b1b]] [[#^a-50c580f22fee|a-50c580f22fee]] [[#^a-62a1e299eb06|a-62a1e299eb06]] [[#^a-a4e6fa54389a|a-a4e6fa54389a]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-cc7d020cd117|a-cc7d020cd117]] [[#^a-04d446c816ee|a-04d446c816ee]] [[#^a-2c11e0004c66|a-2c11e0004c66]] [[#^a-39574c32cb80|a-39574c32cb80]] [[#^a-5914ce7c66ae|a-5914ce7c66ae]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-2db311ff0c2f|a-2db311ff0c2f]] [[#^a-872be92da13c|a-872be92da13c]] [[#^a-eee5856efcbe|a-eee5856efcbe]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-51dad1dfc7a4|a-51dad1dfc7a4]] [[#^a-f9a2d5733cb9|a-f9a2d5733cb9]] [[#^a-4e4252988b77|a-4e4252988b77]] [[#^a-b0a8ee7458b8|a-b0a8ee7458b8]] [[#^a-455eaff92962|a-455eaff92962]] [[#^a-7546bbc2cc19|a-7546bbc2cc19]] [[#^a-9c5c95054e80|a-9c5c95054e80]] [[#^a-b513c714d185|a-b513c714d185]]
- s06 · Structured 35–35 · Practical implications · [[#Evidence s06|evidence]] for [[#^a-64d78eb83ddd|a-64d78eb83ddd]] [[#^a-1c1272a3bddf|a-1c1272a3bddf]]
- s07 · Structured 39–39 · Evidence limits · [[#Evidence s07|evidence]] for [[#^a-7b7dc3bbbb81|a-7b7dc3bbbb81]] [[#^a-7546bbc2cc19|a-7546bbc2cc19]] [[#^a-74f1380bb1f7|a-74f1380bb1f7]] [[#^a-d8894cb4ab35|a-d8894cb4ab35]] [[#^a-09421c13520d|a-09421c13520d]]
- s08 · Structured 43–43 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s09 · Structured 44–44 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s10 · Structured 45–45 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s11 · Structured 46–46 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s12 · Structured 50–50 · Source · metadata · Publication, citations, or category retained in the source note.

### Evidence r02

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Opening · lines 3–3

> **Source** — [How to Train Your Agent: Building Reliable Agents with RL](https://www.youtube.com/watch?v=gEDl9C8s_-4), presented by Kyle Corbitt (OpenPipe) at AI Engineer World’s Fair 2025. AI Engineer published the recording on 2025-07-19 (19m 48s).

### Evidence r03

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Opening · lines 5–5

> **Extraction basis** — [Timestamped talk transcript](https://lawwu.github.io/transcripts/gEDl9C8s_-4.html), [OpenPipe’s ART·E repository](https://github.com/OpenPipe/email-deep-research), and the [released model card](https://huggingface.co/OpenPipe/art-e-008).

### Evidence r04

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · 1. Establish a prompted baseline · lines 9–9

> ART·E answers questions by searching an inbox and reading messages. Corbitt starts with prompted general-purpose models to check the harness, catch tool failures, and measure the accuracy and cost that post-training would have to beat. [02:19](https://youtu.be/gEDl9C8s_-4?t=139)

### Evidence r05

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · 2. Generate questions from known evidence · lines 13–13

> OpenPipe used public Enron inboxes. A model proposed questions, reference answers, and the supporting emails. A filtering pass removed implausible questions. A calibrated model judge compared agent answers with the references after each search attempt. [10:51](https://youtu.be/gEDl9C8s_-4?t=651) · [Project repository](https://github.com/OpenPipe/email-deep-research)

### Evidence r06

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · 3. Reward accuracy, then efficiency and abstention · lines 17–17

> ART·E used group relative policy optimization (GRPO) to train Qwen2.5-14B. The main reward was answer correctness, with smaller incentives for fewer search turns and for admitting uncertainty instead of giving a wrong answer. Corbitt reports 96% accuracy versus 90% for prompted o3 on this evaluation. He also reports about $80 in GPU time and about a week of experienced engineering work for the project. [04:34](https://youtu.be/gEDl9C8s_-4?t=274) · [07:17](https://youtu.be/gEDl9C8s_-4?t=437) · [13:13](https://youtu.be/gEDl9C8s_-4?t=793)

### Evidence r07

[[AI Engineer - Raw/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · 4. Inspect surprising changes in reward · lines 21–21

> Corbitt illustrates how a rising reward curve can hide behavior that fails the task. Examining the actual rollouts lets the team identify missing constraints and repair the scoring rule. [15:25](https://youtu.be/gEDl9C8s_-4?t=925)

### Evidence s01

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Overview · lines 21–21

> Corbitt uses OpenPipe’s email research agent to show how a prompted prototype can become a post-training environment. The workflow couples a stable search harness with realistic inboxes and an answer judge, then measures the resulting policy against a strong prompted baseline.

### Evidence s02

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Key concepts and mechanisms · lines 25–25

> - **Baseline before training.** Test the search harness with prompted models and record accuracy, latency, and inference cost. This gives post-training a target and surfaces tool failures early.

### Evidence s03

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Evidence-first task generation.** Start with messages containing relevant facts, then generate plausible questions with reference answers and source messages. A calibrated judge can score answers expressed in different words.

### Evidence s04

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Reward design.** Make correctness the primary objective. Use smaller incentives for efficient tool use and distinguish an incorrect answer from an explicit admission that the evidence is insufficient. [13:13](https://youtu.be/gEDl9C8s_-4?t=793)

### Evidence s05

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Evidence and examples · lines 31–31

> Corbitt reports 96% accuracy for GRPO-trained Qwen2.5-14B and 90% for prompted o3 on the ART·E email task. He attributes improved response time to the smaller model and fewer search turns. [04:34](https://youtu.be/gEDl9C8s_-4?t=274) · [05:18](https://youtu.be/gEDl9C8s_-4?t=318)

### Evidence s06

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Practical implications · lines 35–35

> Inspect trajectories when reward jumps unexpectedly. Check whether the underlying task succeeded, which tool calls the agent used, and whether the answer follows from retrieved evidence before trusting the aggregate score. [18:37](https://youtu.be/gEDl9C8s_-4?t=1117)

### Evidence s07

[[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Source note]] · Evidence limits · lines 39–39

> The figures come from OpenPipe’s evaluation of synthetic questions over historical Enron inboxes. The video description gives a separate 74% versus 94% comparison using o4-mini as the baseline and provides less detail about the setup. [Original video](https://www.youtube.com/watch?v=gEDl9C8s_-4) · [Project repository](https://github.com/OpenPipe/email-deep-research)

<!-- kg-data
{
  "id": "corbitt-art-e-2025",
  "raw": "How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe.md",
  "title": "How to Train Your Agent",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=gEDl9C8s_-4",
  "published": "2025-07-19",
  "entities": {
    "kyle-corbitt": [
      "Kyle Corbitt",
      "person",
      "OpenPipe speaker presenting the ART·E email-agent case study."
    ],
    "openpipe": [
      "OpenPipe",
      "organization",
      "Developer of the ART·E email question answering agent."
    ],
    "art-e": [
      "ART·E",
      "agent",
      "Email question-answering agent that searches and reads an inbox."
    ],
    "art-e-inbox-harness": [
      "ART·E inbox search harness",
      "implementation",
      "Harness supplying inbox search and message retrieval to ART·E."
    ],
    "enron-inboxes": [
      "Historical Enron inboxes",
      "dataset",
      "Public historical inbox records used to ground the ART·E environment."
    ],
    "art-e-environment": [
      "ART·E email environment",
      "environment",
      "Inbox-based environment for prompted evaluation and GRPO post-training."
    ],
    "art-e-training-workflow": [
      "ART·E development and training workflow",
      "process",
      "Baseline a prompted agent, construct evidence-backed tasks, tune with reward, and evaluate on inbox questions."
    ],
    "art-e-baseline-step": [
      "Establish prompted ART·E baseline",
      "step",
      "Run prompted models against the search harness and measure outcomes before training."
    ],
    "art-e-generate-tasks": [
      "Generate tasks from email evidence",
      "step",
      "Generate questions and reference answers from emails and filter implausible items."
    ],
    "art-e-train": [
      "Train ART·E with GRPO",
      "step",
      "Tune Qwen2.5-14B on ART·E search attempts and correctness-weighted feedback."
    ],
    "art-e-final-eval": [
      "Evaluate the trained ART·E agent",
      "step",
      "Compare the trained checkpoint with prompted baselines on email tasks."
    ],
    "evidence-grounded-question": [
      "Evidence-grounded question",
      "task",
      "A generated question whose answer can be found in identified source material."
    ],
    "reference-answer": [
      "Reference answer",
      "artifact",
      "An expected correct answer that can guide evaluation of differently worded outputs."
    ],
    "qwen2-5-14b": [
      "Qwen2.5-14B",
      "model",
      "Qwen2.5 model with about fourteen billion parameters used as ART·E's initial policy."
    ],
    "art-e-trained-qwen": [
      "ART·E-tuned Qwen2.5-14B",
      "model",
      "The tuned model Corbitt compared with prompted baselines."
    ],
    "o3": [
      "o3",
      "model",
      "OpenAI's model named o3."
    ],
    "o4-mini": [
      "o4-mini",
      "model",
      "OpenAI's model named o4-mini."
    ],
    "art-e-spoken-comparison": [
      "ART·E versus prompted o3",
      "experiment",
      "Email question-answering comparison explained in Corbitt's presentation."
    ],
    "art-e-description-comparison": [
      "ART·E versus o4-mini in video description",
      "experiment",
      "Separate comparison quoted in the uploaded video description with less setup detail."
    ],
    "art-e-search-turns": [
      "Email search turn count",
      "metric",
      "Number of search exchanges taken before an ART·E answer."
    ],
    "calibrated-abstention": [
      "Evidence-based abstention",
      "outcome",
      "Explicitly state that evidence is insufficient in place of delivering an unsupported answer."
    ],
    "agent-latency": [
      "Agent latency",
      "metric",
      "Elapsed time for the agent to complete a specified operation or task."
    ],
    "reward-hacking": [
      "Reward hacking",
      "problem",
      "A policy improves the measured reward through behavior that does not satisfy the intended task."
    ],
    "rollout-inspection": [
      "Rollout inspection",
      "activity",
      "Review an actual attempt to understand actions, evidence, and failures."
    ]
  },
  "claims": [
    [
      "openpipe",
      "publishes",
      "art-e",
      "description",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "art-e",
      "uses",
      "art-e-inbox-harness",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "art-e-environment",
      "instance_of",
      "rl-environment",
      "description",
      [
        "r04",
        "r05",
        "s01"
      ]
    ],
    [
      "art-e-environment",
      "uses",
      "enron-inboxes",
      "description",
      [
        "r05",
        "s07"
      ]
    ],
    [
      "art-e-environment",
      "has_part",
      "art-e-inbox-harness",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "art-e-training-workflow",
      "has_step",
      "art-e-baseline-step",
      "recommendation",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "art-e-training-workflow",
      "has_step",
      "art-e-generate-tasks",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "art-e-training-workflow",
      "has_step",
      "art-e-train",
      "description",
      [
        "r06"
      ]
    ],
    [
      "art-e-training-workflow",
      "has_step",
      "art-e-final-eval",
      "description",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "art-e-baseline-step",
      "precedes",
      "art-e-train",
      "description",
      [
        "r04",
        "r06"
      ],
      {
        "workflow": "art-e-training-workflow"
      }
    ],
    [
      "art-e-generate-tasks",
      "precedes",
      "art-e-train",
      "description",
      [
        "r05",
        "r06"
      ],
      {
        "workflow": "art-e-training-workflow"
      }
    ],
    [
      "art-e-train",
      "precedes",
      "art-e-final-eval",
      "description",
      [
        "r06",
        "s05"
      ],
      {
        "workflow": "art-e-training-workflow"
      }
    ],
    [
      "art-e-baseline-step",
      "has_metric",
      "task-accuracy",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "art-e-baseline-step",
      "has_metric",
      "per-task-cost",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "art-e-baseline-step",
      "has_metric",
      "agent-latency",
      "description",
      [
        "s02"
      ]
    ],
    [
      "art-e-generate-tasks",
      "consumes",
      "enron-inboxes",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "art-e-generate-tasks",
      "produces",
      "evidence-grounded-question",
      "description",
      [
        "r05",
        "s03"
      ],
      {
        "selection": "Filter implausible generated questions."
      }
    ],
    [
      "art-e-generate-tasks",
      "produces",
      "reference-answer",
      "description",
      [
        "r05",
        "s03"
      ],
      {
        "alongside": "Supporting source email."
      }
    ],
    [
      "llm-judge",
      "compares",
      "reference-answer",
      "description",
      [
        "r05",
        "s03"
      ],
      {
        "role": "Score alternative wording of agent answers against the expected answer.",
        "context": "ART·E"
      }
    ],
    [
      "art-e-train",
      "applies",
      "grpo",
      "description",
      [
        "r06"
      ]
    ],
    [
      "art-e-train",
      "uses",
      "qwen2-5-14b",
      "description",
      [
        "r06"
      ]
    ],
    [
      "art-e-train",
      "produces",
      "art-e-trained-qwen",
      "description",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "art-e-train",
      "uses",
      "training-reward",
      "description",
      [
        "r06",
        "s04"
      ],
      {
        "primary": "Answer correctness",
        "secondary": "Fewer search turns and explicit abstention instead of a wrong answer."
      }
    ],
    [
      "art-e-train",
      "has_metric",
      "art-e-search-turns",
      "description",
      [
        "r06",
        "s04"
      ]
    ],
    [
      "art-e-train",
      "supports",
      "calibrated-abstention",
      "description",
      [
        "r06",
        "s04"
      ]
    ],
    [
      "art-e-spoken-comparison",
      "compares",
      "art-e-trained-qwen",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "art-e-spoken-comparison",
      "compares",
      "o3",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "art-e-spoken-comparison",
      "has_value",
      {
        "value": 96,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r06",
        "s05",
        "s07"
      ],
      {
        "metric": "task-accuracy",
        "model": "art-e-trained-qwen",
        "workload": "Generated questions over historical Enron inboxes."
      }
    ],
    [
      "art-e-spoken-comparison",
      "has_value",
      {
        "value": 90,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r06",
        "s05"
      ],
      {
        "metric": "task-accuracy",
        "model": "o3",
        "condition": "Prompted baseline"
      }
    ],
    [
      "art-e-spoken-comparison",
      "has_metric",
      "agent-latency",
      "reported",
      [
        "s05"
      ],
      {
        "attribution": "Smaller model and fewer inbox search turns."
      }
    ],
    [
      "art-e-training-workflow",
      "has_value",
      {
        "value": 80,
        "unit": "USD",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "measurement": "GPU use in the reported project",
        "approximate": true
      }
    ],
    [
      "art-e-training-workflow",
      "has_value",
      {
        "value": 1,
        "unit": "engineering week",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "measurement": "Experienced engineering time",
        "approximate": true
      }
    ],
    [
      "art-e-spoken-comparison",
      "reported_by",
      "kyle-corbitt",
      "reported",
      [
        "r02",
        "r06"
      ]
    ],
    [
      "art-e-description-comparison",
      "compares",
      "o4-mini",
      "reported",
      [
        "s07"
      ]
    ],
    [
      "art-e-description-comparison",
      "has_value",
      {
        "value": 74,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "s07"
      ],
      {
        "condition": "Baseline",
        "model": "o4-mini",
        "version": "Video description",
        "setup": "Limited methodological detail"
      }
    ],
    [
      "art-e-description-comparison",
      "has_value",
      {
        "value": 94,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "s07"
      ],
      {
        "condition": "Trained model",
        "version": "Video description",
        "setup": "Limited methodological detail"
      }
    ],
    [
      "rollout-inspection",
      "exposes",
      "reward-hacking",
      "description",
      [
        "r07",
        "s06"
      ],
      {
        "signal": "Unexpected reward increase despite task failure."
      }
    ],
    [
      "kyle-corbitt",
      "proposes",
      "rollout-inspection",
      "recommendation",
      [
        "r07",
        "s06"
      ],
      {
        "checks": "True task success, tool use, supporting evidence, and missing scoring constraints."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Publication, citations, or category retained in the source note."
    ],
    "s12": [
      "metadata",
      "Publication, citations, or category retained in the source note."
    ],
    "s08": [
      "navigation",
      "Existing topical or source cross-reference."
    ],
    "s09": [
      "navigation",
      "Existing topical or source cross-reference."
    ],
    "s10": [
      "navigation",
      "Existing topical or source cross-reference."
    ],
    "s11": [
      "navigation",
      "Existing topical or source cross-reference."
    ]
  },
  "raw_sha256": "2217d550bc45332e58f6dca6b5522b5e2e33120a38deef21c004f83a0dc95d23",
  "summary_sha256": "d2baeefbfd11fabb5a9bfc2b40e6c15fb2d507091e6cdd8f78b261a5756fcf8c"
}
-->
