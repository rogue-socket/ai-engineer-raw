---
type: kg-source
kg_id: foody-rl-environments-2026
document_key: "youtube:a00xIn5kwhM"
raw_sha256: 83019f3ba0856c17915e14b71803d3db71a8faad17619743b7b549193bc7dcd9
summary_sha256: b03f26a93fff6ffcea99871fa32125cc3227928d86b7fe468d5b29b922b6405d
source_kind: talk
tags: ["kg/source", "source/talk", "topic/rl-environments", "topic/evaluation", "topic/reinforcement-learning"]
source_url: "https://www.youtube.com/watch?v=a00xIn5kwhM"
published: "2026-08-12"
---
# RL Environments Explained

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Raw note]] · [[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Structured note]]

[Published source](https://www.youtube.com/watch?v=a00xIn5kwhM)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/environment-world|Environment world]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-4d0ad59c5d55
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/replica-application|Replica application]] · description · role = Exposes permitted actions · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-25d9230e2602
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/scored-environment-task|Scored environment task]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-3eeba6e9cb3f
- [[AI Engineer - Knowledge Graph/Graph/Entities/scored-environment-task|Scored environment task]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-9e00d5c9c4e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence r04|r04]] ^a-1aa86fbfae18
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · role = Training reward or evaluation measure depending on use · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-3ab691523124
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-environment|Mercor legal work environment]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-f1ccef1daf63
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-environment|Mercor legal work environment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/legal-data-room|Expert-designed legal data room]] · description · provenance = Designed by lawyers and populated with model assistance. · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-4d3cafa96610
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-environment|Mercor legal work environment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/google-workspace-replica|Google Workspace replica]] · description · [[#Evidence r05|r05]] [[#Evidence s05|s05]] ^a-cd68f2d3323a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-environment|Mercor legal work environment]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/estimate-legal-liability|Estimate liability from case materials]] · illustration · [[#Evidence s05|s05]] ^a-8a7b3997e785
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor|Mercor]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-fd26605993bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-score-sample|Score sampled attempts]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-e7db3cb6a07c
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-expert-review|Obtain expert assessment]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-6c5b923cb704
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-compare-judgments|Compare automated and expert judgments]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-4580574abf68
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-score-sample|Score sampled attempts]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-5aebfa38fe08
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-expert-review|Obtain expert assessment]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/expert-judgment|Domain-expert judgment]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-7bd418bf32a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-score-sample|Score sampled attempts]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-compare-judgments|Compare automated and expert judgments]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · [[#Evidence s03|s03]] ^a-7fb739fa312b
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-expert-review|Obtain expert assessment]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-compare-judgments|Compare automated and expert judgments]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · [[#Evidence s03|s03]] ^a-0f2257ed9d16
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-compare-judgments|Compare automated and expert judgments]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/expert-judgment|Domain-expert judgment]] · description · also consumes = Automated rubric scores from the same attempts. · [[#Evidence r05|r05]] [[#Evidence s07|s07]] ^a-a2181e11dafa
- [[AI Engineer - Knowledge Graph/Graph/Entities/environment-realism-test|Environment realism test]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/environment-world|Environment world]] · recommendation · independent of = Verifier calibration · [[#Evidence s03|s03]] [[#Evidence s07|s07]] ^a-1a2c52efbb2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/model-readiness-probe|Base-model readiness probe]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/pass-at-1|Pass@1]] · recommendation · [[#Evidence s04|s04]] ^a-88a6406ba6b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/model-readiness-probe|Base-model readiness probe]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/pass-at-16|Pass@16]] · recommendation · reason = Occasional success can supply useful trajectories for training. · [[#Evidence s04|s04]] ^a-afdc60f3c6d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/brendan-foody|Brendan Foody]] · reported · [[#Evidence r02|r02]] [[#Evidence r06|r06]] [[#Evidence s08|s08]] ^a-2fbb57d016bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/glm-4-7|GLM-4.7]] · reported · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-b7110c479bf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/applied-compute-small|Applied Compute: Small]] · reported · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-2ba66f31cf11
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/apex-agents-corporate-law|APEX-Agents corporate-law tasks]] · reported · [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-ed744f0cc04a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **has value** 4.7 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/pass-at-1|Pass@1]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/glm-4-7|GLM-4.7]] · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-016ef633a33a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **has value** 26.6 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/pass-at-1|Pass@1]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/applied-compute-small|Applied Compute: Small]] · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-3fdc2ccf8529
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **has value** 1800 tasks · reported · measurement = Training tasks · approximate = True · [[#Evidence r06|r06]] ^a-9d5ba3cd84a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **has value** 500000 USD · reported · measurement = Example compute cost · approximate = True · [[#Evidence r06|r06]] ^a-ff15b741c830
- [[AI Engineer - Knowledge Graph/Graph/Entities/mercor-legal-post-training|Mercor legal post-training comparison]] **has value** 4 × base-model tokens per run · reported · model = [[AI Engineer - Knowledge Graph/Graph/Entities/applied-compute-small|Applied Compute: Small]] · baseline = [[AI Engineer - Knowledge Graph/Graph/Entities/glm-4-7|GLM-4.7]] · approximate = True · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-21ced35c058d
- [[AI Engineer - Knowledge Graph/Graph/Entities/brendan-foody|Brendan Foody]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/long-horizon-agent-task|Long-horizon agent task]] · forecast · [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-fc7a6a932e83
- [[AI Engineer - Knowledge Graph/Graph/Entities/brendan-foody|Brendan Foody]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/simulated-coworker|Simulated coworker]] · forecast · purpose = Practice workplace collaboration and handoffs. · [[#Evidence r07|r07]] [[#Evidence s08|s08]] ^a-af3724e25503

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Publication, citations, or category retained in the source note.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-2fbb57d016bc|a-2fbb57d016bc]]
- r03 · Raw 5–5 · Opening · metadata · Publication, citations, or category retained in the source note.
- r04 · Raw 9–9 · 1. What the agent trains on · [[#Evidence r04|evidence]] for [[#^a-4d0ad59c5d55|a-4d0ad59c5d55]] [[#^a-25d9230e2602|a-25d9230e2602]] [[#^a-3eeba6e9cb3f|a-3eeba6e9cb3f]] [[#^a-9e00d5c9c4e8|a-9e00d5c9c4e8]] [[#^a-1aa86fbfae18|a-1aa86fbfae18]] [[#^a-3ab691523124|a-3ab691523124]] [[#^a-5aebfa38fe08|a-5aebfa38fe08]]
- r05 · Raw 13–13 · 2. How Mercor checks the verifier · [[#Evidence r05|evidence]] for [[#^a-f1ccef1daf63|a-f1ccef1daf63]] [[#^a-4d3cafa96610|a-4d3cafa96610]] [[#^a-cd68f2d3323a|a-cd68f2d3323a]] [[#^a-fd26605993bc|a-fd26605993bc]] [[#^a-e7db3cb6a07c|a-e7db3cb6a07c]] [[#^a-6c5b923cb704|a-6c5b923cb704]] [[#^a-4580574abf68|a-4580574abf68]] [[#^a-5aebfa38fe08|a-5aebfa38fe08]] [[#^a-7bd418bf32a5|a-7bd418bf32a5]] [[#^a-a2181e11dafa|a-a2181e11dafa]]
- r06 · Raw 17–17 · 3. What changed in post-training · [[#Evidence r06|evidence]] for [[#^a-2fbb57d016bc|a-2fbb57d016bc]] [[#^a-b7110c479bf6|a-b7110c479bf6]] [[#^a-2ba66f31cf11|a-2ba66f31cf11]] [[#^a-016ef633a33a|a-016ef633a33a]] [[#^a-3fdc2ccf8529|a-3fdc2ccf8529]] [[#^a-9d5ba3cd84a2|a-9d5ba3cd84a2]] [[#^a-ff15b741c830|a-ff15b741c830]] [[#^a-21ced35c058d|a-21ced35c058d]]
- r07 · Raw 21–21 · 4. What Foody expects next · [[#Evidence r07|evidence]] for [[#^a-fc7a6a932e83|a-fc7a6a932e83]] [[#^a-af3724e25503|a-af3724e25503]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-4d0ad59c5d55|a-4d0ad59c5d55]] [[#^a-3ab691523124|a-3ab691523124]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-4d0ad59c5d55|a-4d0ad59c5d55]] [[#^a-25d9230e2602|a-25d9230e2602]] [[#^a-3eeba6e9cb3f|a-3eeba6e9cb3f]] [[#^a-9e00d5c9c4e8|a-9e00d5c9c4e8]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-fd26605993bc|a-fd26605993bc]] [[#^a-e7db3cb6a07c|a-e7db3cb6a07c]] [[#^a-6c5b923cb704|a-6c5b923cb704]] [[#^a-4580574abf68|a-4580574abf68]] [[#^a-5aebfa38fe08|a-5aebfa38fe08]] [[#^a-7bd418bf32a5|a-7bd418bf32a5]] [[#^a-7fb739fa312b|a-7fb739fa312b]] [[#^a-0f2257ed9d16|a-0f2257ed9d16]] [[#^a-1a2c52efbb2d|a-1a2c52efbb2d]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-88a6406ba6b3|a-88a6406ba6b3]] [[#^a-afdc60f3c6d4|a-afdc60f3c6d4]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-f1ccef1daf63|a-f1ccef1daf63]] [[#^a-4d3cafa96610|a-4d3cafa96610]] [[#^a-cd68f2d3323a|a-cd68f2d3323a]] [[#^a-8a7b3997e785|a-8a7b3997e785]]
- s06 · Structured 32–32 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-b7110c479bf6|a-b7110c479bf6]] [[#^a-2ba66f31cf11|a-2ba66f31cf11]] [[#^a-ed744f0cc04a|a-ed744f0cc04a]] [[#^a-016ef633a33a|a-016ef633a33a]] [[#^a-3fdc2ccf8529|a-3fdc2ccf8529]] [[#^a-21ced35c058d|a-21ced35c058d]]
- s07 · Structured 36–36 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-a2181e11dafa|a-a2181e11dafa]] [[#^a-1a2c52efbb2d|a-1a2c52efbb2d]]
- s08 · Structured 40–40 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-2fbb57d016bc|a-2fbb57d016bc]] [[#^a-ed744f0cc04a|a-ed744f0cc04a]] [[#^a-fc7a6a932e83|a-fc7a6a932e83]] [[#^a-af3724e25503|a-af3724e25503]]
- s09 · Structured 44–44 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s10 · Structured 45–45 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s11 · Structured 49–49 · Source · metadata · Publication, citations, or category retained in the source note.

### Evidence r02

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Opening · lines 3–3

> **Source** — [RL Environments Explained: How AI Agents Learn Real-World Work](https://www.youtube.com/watch?v=a00xIn5kwhM), presented by Brendan Foody (Mercor) at Sequoia Capital’s Own Your Intelligence event, published 2026-08-12 (about 26 minutes).

### Evidence r04

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · 1. What the agent trains on · lines 9–9

> Foody divides a reinforcement learning environment into three pieces. The world supplies the initial state through project artifacts such as emails, spreadsheets, and documents. The apps expose actions through realistic software replicas. Each task pairs an instruction with a verifier that scores the result. The score can measure performance in an evaluation or serve as a reward during post-training. [03:09](https://youtu.be/a00xIn5kwhM?t=189)

### Evidence r05

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · 2. How Mercor checks the verifier · lines 13–13

> In the legal example, lawyers design a project scenario and outline its data room. Models help populate it, and the agent works through the resulting files in a Google Workspace replica. Mercor samples runs and reviews whether rubric scores agree with expert judgment across legitimate approaches and common errors. [07:01](https://youtu.be/a00xIn5kwhM?t=421) · [14:33](https://youtu.be/a00xIn5kwhM?t=873)

### Evidence r06

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · 3. What changed in post-training · lines 17–17

> Foody reports about 1,800 training tasks and roughly $500,000 in compute for the GLM-4.7 example. Its corporate-law pass@1 rose from 4.7% to 26.6%. Mercor’s write-up identifies Applied Compute: Small as the post-trained model and reports about four times the tokens per run versus the base model. [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)

### Evidence r07

[[AI Engineer - Raw/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · 4. What Foody expects next · lines 21–21

> Foody expects training tasks to cover longer projects and to include simulated coworkers, giving agents practice with collaboration and handoffs. [19:42](https://youtu.be/a00xIn5kwhM?t=1182)

### Evidence s01

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Overview · lines 21–21

> Foody describes how Mercor builds simulated work for agent evaluation and reinforcement learning. The environment supplies realistic context and tools, while expert-authored grading criteria turn the agent’s work into a score usable during post-training.

### Evidence s02

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Key concepts and mechanisms · lines 25–25

> - **World, apps, and task.** The world holds the project data, the apps govern the actions available to the agent, and the task couples a request with a verifier.

### Evidence s03

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Verifier calibration.** Score several attempts at the same task and compare the rubric’s judgments with expert review. Realistic work context and reliable scoring are separate design checks.

### Evidence s04

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Base-model fit.** Foody uses the gap between pass@1 and pass@16 as a heuristic. A model that occasionally succeeds across repeated attempts gives training successful trajectories to learn from. [23:51](https://youtu.be/a00xIn5kwhM?t=1431)

### Evidence s05

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Evidence and examples · lines 31–31

> - The legal environment uses an expert-designed data room inside a Google Workspace replica and asks the agent to estimate liability from the case materials. [07:01](https://youtu.be/a00xIn5kwhM?t=421)

### Evidence s06

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Evidence and examples · lines 32–32

> - On APEX-Agents corporate law, post-training lifted reported pass@1 from 4.7% to 26.6% for a GLM-4.7 derivative. The post-trained model used about four times as many tokens per run. [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)

### Evidence s07

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Practical implications · lines 36–36

> Test realism and verifier quality independently. Sample completed attempts and examine disagreements with expert reviewers before using the same scoring rules as a training reward.

### Evidence s08

[[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Source note]] · Evidence limits · lines 40–40

> The performance figures describe one provider-reported run on a benchmark subset. Foody’s suggestions about very long projects and simulated coworkers are forecasts.

<!-- kg-data
{
  "id": "foody-rl-environments-2026",
  "raw": "RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor.md",
  "title": "RL Environments Explained",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=a00xIn5kwhM",
  "published": "2026-08-12",
  "entities": {
    "brendan-foody": [
      "Brendan Foody",
      "person",
      "Mercor speaker describing expert-authored work environments and their evaluation."
    ],
    "mercor": [
      "Mercor",
      "organization",
      "Provider that develops and evaluates professional-work training environments."
    ],
    "environment-world": [
      "Environment world",
      "concept",
      "The initial project state exposed to an agent through domain artifacts."
    ],
    "replica-application": [
      "Replica application",
      "artifact",
      "An application simulator exposing realistic actions and data to an agent."
    ],
    "scored-environment-task": [
      "Scored environment task",
      "task",
      "An instruction and criteria used to score attempts within an environment."
    ],
    "verifier-calibration": [
      "Verifier calibration",
      "process",
      "Compare automated evaluations with judgments from a reference population on the same attempts."
    ],
    "calibration-score-sample": [
      "Score sampled attempts",
      "step",
      "Evaluate a sample of agent runs with the task rubric."
    ],
    "calibration-expert-review": [
      "Obtain expert assessment",
      "step",
      "Ask domain experts to review the same sampled attempts."
    ],
    "calibration-compare-judgments": [
      "Compare automated and expert judgments",
      "step",
      "Examine discrepancies across legitimate solutions and common errors."
    ],
    "expert-judgment": [
      "Domain-expert judgment",
      "artifact",
      "An assessment from a person with relevant task-domain expertise."
    ],
    "environment-realism-test": [
      "Environment realism test",
      "activity",
      "Check whether task context and available actions are representative of real work."
    ],
    "mercor-legal-environment": [
      "Mercor legal work environment",
      "environment",
      "The legal project simulation presented by Foody."
    ],
    "legal-data-room": [
      "Expert-designed legal data room",
      "artifact",
      "Project materials for the simulated liability task."
    ],
    "google-workspace-replica": [
      "Google Workspace replica",
      "implementation",
      "A Workspace-like tool environment for the simulated legal project."
    ],
    "estimate-legal-liability": [
      "Estimate liability from case materials",
      "task",
      "The legal work task illustrated by Foody."
    ],
    "pass-at-1": [
      "Pass@1",
      "metric",
      "Estimated probability of a correct response from one sampled attempt under an evaluation."
    ],
    "pass-at-16": [
      "Pass@16",
      "metric",
      "Estimated probability of at least one success in sixteen sampled attempts."
    ],
    "model-readiness-probe": [
      "Base-model readiness probe",
      "activity",
      "Compare one-attempt and repeated-attempt success to identify learnable behaviors."
    ],
    "apex-agents-corporate-law": [
      "APEX-Agents corporate-law tasks",
      "benchmark",
      "Corporate-law subset used for the provider-reported post-training comparison."
    ],
    "mercor-legal-post-training": [
      "Mercor legal post-training comparison",
      "experiment",
      "Reported comparison between GLM-4.7 and a derivative on corporate-law APEX-Agents tasks."
    ],
    "glm-4-7": [
      "GLM-4.7",
      "model",
      "The base checkpoint in Mercor's corporate-law example."
    ],
    "applied-compute-small": [
      "Applied Compute: Small",
      "model",
      "The post-trained GLM-4.7 derivative identified in Mercor's published account."
    ],
    "long-horizon-agent-task": [
      "Long-horizon agent task",
      "task",
      "Work requiring sustained agent execution across a longer project."
    ],
    "simulated-coworker": [
      "Simulated coworker",
      "agent",
      "A proposed environment actor that gives agents collaboration and handoff practice."
    ]
  },
  "claims": [
    [
      "rl-environment",
      "has_part",
      "environment-world",
      "description",
      [
        "r04",
        "s01",
        "s02"
      ]
    ],
    [
      "rl-environment",
      "has_part",
      "replica-application",
      "description",
      [
        "r04",
        "s02"
      ],
      {
        "role": "Exposes permitted actions"
      }
    ],
    [
      "rl-environment",
      "has_part",
      "scored-environment-task",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "scored-environment-task",
      "has_part",
      "task-verifier",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "task-verifier",
      "performs",
      "score-rollout",
      "description",
      [
        "r04"
      ]
    ],
    [
      "rollout-score",
      "supports",
      "lifecycle-model-post-training",
      "description",
      [
        "r04",
        "s01"
      ],
      {
        "role": "Training reward or evaluation measure depending on use"
      }
    ],
    [
      "mercor-legal-environment",
      "instance_of",
      "rl-environment",
      "description",
      [
        "r05",
        "s05"
      ]
    ],
    [
      "mercor-legal-environment",
      "uses",
      "legal-data-room",
      "description",
      [
        "r05",
        "s05"
      ],
      {
        "provenance": "Designed by lawyers and populated with model assistance."
      }
    ],
    [
      "mercor-legal-environment",
      "uses",
      "google-workspace-replica",
      "description",
      [
        "r05",
        "s05"
      ]
    ],
    [
      "mercor-legal-environment",
      "contains",
      "estimate-legal-liability",
      "illustration",
      [
        "s05"
      ]
    ],
    [
      "mercor",
      "performs",
      "verifier-calibration",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "verifier-calibration",
      "has_step",
      "calibration-score-sample",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "verifier-calibration",
      "has_step",
      "calibration-expert-review",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "verifier-calibration",
      "has_step",
      "calibration-compare-judgments",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "calibration-score-sample",
      "invokes",
      "score-rollout",
      "description",
      [
        "r04",
        "r05",
        "s03"
      ]
    ],
    [
      "calibration-expert-review",
      "produces",
      "expert-judgment",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "calibration-score-sample",
      "precedes",
      "calibration-compare-judgments",
      "description",
      [
        "s03"
      ],
      {
        "workflow": "verifier-calibration"
      }
    ],
    [
      "calibration-expert-review",
      "precedes",
      "calibration-compare-judgments",
      "description",
      [
        "s03"
      ],
      {
        "workflow": "verifier-calibration"
      }
    ],
    [
      "calibration-compare-judgments",
      "consumes",
      "expert-judgment",
      "description",
      [
        "r05",
        "s07"
      ],
      {
        "also_consumes": "Automated rubric scores from the same attempts."
      }
    ],
    [
      "environment-realism-test",
      "evaluates",
      "environment-world",
      "recommendation",
      [
        "s03",
        "s07"
      ],
      {
        "independent_of": "Verifier calibration"
      }
    ],
    [
      "model-readiness-probe",
      "has_metric",
      "pass-at-1",
      "recommendation",
      [
        "s04"
      ]
    ],
    [
      "model-readiness-probe",
      "has_metric",
      "pass-at-16",
      "recommendation",
      [
        "s04"
      ],
      {
        "reason": "Occasional success can supply useful trajectories for training."
      }
    ],
    [
      "mercor-legal-post-training",
      "reported_by",
      "brendan-foody",
      "reported",
      [
        "r02",
        "r06",
        "s08"
      ]
    ],
    [
      "mercor-legal-post-training",
      "compares",
      "glm-4-7",
      "reported",
      [
        "r06",
        "s06"
      ]
    ],
    [
      "mercor-legal-post-training",
      "compares",
      "applied-compute-small",
      "reported",
      [
        "r06",
        "s06"
      ]
    ],
    [
      "mercor-legal-post-training",
      "uses",
      "apex-agents-corporate-law",
      "reported",
      [
        "s06",
        "s08"
      ]
    ],
    [
      "mercor-legal-post-training",
      "has_value",
      {
        "value": 4.7,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r06",
        "s06"
      ],
      {
        "metric": "pass-at-1",
        "model": "glm-4-7"
      }
    ],
    [
      "mercor-legal-post-training",
      "has_value",
      {
        "value": 26.6,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r06",
        "s06"
      ],
      {
        "metric": "pass-at-1",
        "model": "applied-compute-small"
      }
    ],
    [
      "mercor-legal-post-training",
      "has_value",
      {
        "value": 1800,
        "unit": "tasks",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "measurement": "Training tasks",
        "approximate": true
      }
    ],
    [
      "mercor-legal-post-training",
      "has_value",
      {
        "value": 500000,
        "unit": "USD",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "measurement": "Example compute cost",
        "approximate": true
      }
    ],
    [
      "mercor-legal-post-training",
      "has_value",
      {
        "value": 4,
        "unit": "× base-model tokens per run",
        "datatype": "integer"
      },
      "reported",
      [
        "r06",
        "s06"
      ],
      {
        "model": "applied-compute-small",
        "baseline": "glm-4-7",
        "approximate": true
      }
    ],
    [
      "brendan-foody",
      "proposes",
      "long-horizon-agent-task",
      "forecast",
      [
        "r07",
        "s08"
      ]
    ],
    [
      "brendan-foody",
      "proposes",
      "simulated-coworker",
      "forecast",
      [
        "r07",
        "s08"
      ],
      {
        "purpose": "Practice workplace collaboration and handoffs."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Publication, citations, or category retained in the source note."
    ],
    "r03": [
      "metadata",
      "Publication, citations, or category retained in the source note."
    ],
    "s11": [
      "metadata",
      "Publication, citations, or category retained in the source note."
    ],
    "s09": [
      "navigation",
      "Existing topical or source cross-reference."
    ],
    "s10": [
      "navigation",
      "Existing topical or source cross-reference."
    ]
  },
  "raw_sha256": "83019f3ba0856c17915e14b71803d3db71a8faad17619743b7b549193bc7dcd9",
  "summary_sha256": "b03f26a93fff6ffcea99871fa32125cc3227928d86b7fe468d5b29b922b6405d"
}
-->
