---
type: kg-source
kg_id: fiorucci-let-llms-wander-2026
document_key: "youtube:71V3fTaUp2Q"
raw_sha256: 92418e944c691653527957a75409d6ccaea050693a802eb75708d2063af08ea0
summary_sha256: f3213a4298792b157da013188d2d46d95155be57eb1465a7fbcfcf5dc9ec17b8
source_kind: talk
tags: ["kg/source", "source/talk", "topic/rl-environments", "topic/reinforcement-learning", "topic/evaluation"]
source_url: "https://www.youtube.com/watch?v=71V3fTaUp2Q"
published: "2026-04-08"
---
# Let LLMs Wander

[[AI Engineer - Raw/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Raw note]] · [[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Structured note]]

[Published source](https://www.youtube.com/watch?v=71V3fTaUp2Q)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers|Verifiers]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · implementation = Reusable Python packages for interaction and scoring · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-29b8dbb5e518
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-interface|Environment interface]] · description · [[#Evidence s02|s02]] ^a-808145f3f5d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-interface|Environment interface]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-termination|Rollout termination condition]] · description · also defines = Initial state, model observations, and permitted actions. · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-7fbeb9925fa1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · also used for = Evaluation · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-cd67932717dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-turn-rollout|Multi-turn rollout]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-8566071d9747
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence s01|s01]] ^a-843b2ff18d67
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-2e99e3b6eea6
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · description · [[#Evidence r05|r05]] ^a-ca9c636f6107
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-check-move|Validate tic-tac-toe move]] · description · [[#Evidence r05|r05]] ^a-0aeb006a0959
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-opponent-turn|Apply opponent move]] · description · [[#Evidence r05|r05]] ^a-eacd1077c75c
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] · description · [[#Evidence r05|r05]] [[#Evidence s04|s04]] ^a-f98b58db86ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-check-move|Validate tic-tac-toe move]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-move-legality|Tic-tac-toe move legality]] · description · [[#Evidence r05|r05]] [[#Evidence s04|s04]] ^a-9795c7c37c48
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-opponent-turn|Apply opponent move]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · description · [[#Evidence r05|r05]] ^a-427a620ed096
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-check-move|Validate tic-tac-toe move]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-opponent-turn|Apply opponent move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] · condition = The game can continue after the player's move. · [[#Evidence r05|r05]] ^a-6d43171af07d
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence r05|r05]] [[#Evidence s04|s04]] ^a-98e43930e74c
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-output-format-compliance|Tic-tac-toe output format compliance]] · recommendation · [[#Evidence s04|s04]] ^a-895d4141e74d
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-move-legality|Tic-tac-toe move legality]] · recommendation · [[#Evidence s04|s04]] ^a-403c896c4d75
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · description · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-94f0c2eb947e
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/stefano-fiorucci|Stefano Fiorucci]] · reported · [[#Evidence r02|r02]] [[#Evidence r05|r05]] ^a-6f6fb5041ff7
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lfm2-2-6b|LFM2-2.6B]] · description · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-40904cb4a582
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/lfm2-2-6b-mr-tictactoe|LFM2-2.6B Mr. Tic Tac Toe]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-29e5a3971562
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-supervised-warmup|Tic-tac-toe supervised warm-up]] · description · [[#Evidence r05|r05]] ^a-a50b4cf592bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-one|Tic-tac-toe RL round one]] · description · [[#Evidence r05|r05]] ^a-5bb7d62dcb39
- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-two|Tic-tac-toe RL round two]] · description · [[#Evidence r05|r05]] ^a-2522c0c62ac9
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-supervised-warmup|Tic-tac-toe supervised warm-up]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-81dcd6b45e89
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-supervised-warmup|Tic-tac-toe supervised warm-up]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-warmup-demonstrations|Tic-tac-toe warm-up demonstrations]] · description · [[#Evidence r05|r05]] ^a-70c0531e4886
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-warmup-demonstrations|Tic-tac-toe warm-up demonstrations]] **has value** 174 games · reported · selection = Non-losing games selected from 200 synthetic games · generator = [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-5-mini|GPT-5 mini]] · [[#Evidence r05|r05]] ^a-51e91d2300c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-one|Tic-tac-toe RL round one]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/cispo|CISPO]] · description · [[#Evidence r05|r05]] ^a-1b15d0ba6727
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-two|Tic-tac-toe RL round two]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/cispo|CISPO]] · description · condition = Stronger opponents, with some imperfect adversary play retained. · [[#Evidence r05|r05]] ^a-738b632c6329
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-supervised-warmup|Tic-tac-toe supervised warm-up]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-one|Tic-tac-toe RL round one]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] · [[#Evidence r05|r05]] ^a-f105ae74af75
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-one|Tic-tac-toe RL round one]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-two|Tic-tac-toe RL round two]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] · [[#Evidence r05|r05]] ^a-68a32d625123
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-minimax-opponent|Optimal minimax opponent]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-bed1c74e45e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-2d3da3f70cdb
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **has value** 11 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/lfm2-2-6b|LFM2-2.6B]] · games = 100 · condition = Model always moves first · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-54c2b80c050b
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **has value** 76 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-5-mini|GPT-5 mini]] · games = 100 · condition = Model always moves first · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-b9bd6edecec6
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **has value** 97 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/lfm2-2-6b-mr-tictactoe|LFM2-2.6B Mr. Tic Tac Toe]] · games = 100 · condition = Model always moves first · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-dfdaab49af99
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-random-opponent-experiment|Tic-tac-toe random opponent comparison]] **has value** 90 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-win-rate|Tic-tac-toe win rate]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-5-mini|GPT-5 mini]] · games = 100 · [[#Evidence s05|s05]] ^a-116aa895ce1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-random-opponent-experiment|Tic-tac-toe random opponent comparison]] **has value** 90 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-win-rate|Tic-tac-toe win rate]] · model = [[AI Engineer - Knowledge Graph/Graph/Entities/lfm2-2-6b-mr-tictactoe|LFM2-2.6B Mr. Tic Tac Toe]] · games = 100 · [[#Evidence s05|s05]] ^a-46e87bbf5d0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-minimax-opponent|Optimal minimax opponent]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-predictable-opponent|Deterministic minimax tie-break]] · observation · condition = Earlier opponent implementation used first optimal move as a tie-breaker. · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-331e3dcc80a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-manual-play|Manual tic-tac-toe play test]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-predictable-opponent|Deterministic minimax tie-break]] · observation · result = Found a brittle policy despite strong automated scores. · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-9802aabf101d
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-minimax-opponent|Optimal minimax opponent]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-predictable-opponent|Deterministic minimax tie-break]] · recommendation · condition = Vary which equally optimal move is chosen and inspect trajectories. · [[#Evidence s06|s06]] ^a-66496bbabb39
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-random-opponent-experiment|Tic-tac-toe random opponent comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-win-rate|Tic-tac-toe win rate]] · reported · [[#Evidence s05|s05]] ^a-97de102fcc62

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Category is represented in the article index.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-6f6fb5041ff7|a-6f6fb5041ff7]]
- r03 · Raw 5–5 · Opening · metadata · Companion materials are named in the note and referenced from evidence.
- r04 · Raw 9–9 · 1. Package the task and its scoring rules · [[#Evidence r04|evidence]] for [[#^a-29b8dbb5e518|a-29b8dbb5e518]] [[#^a-7fbeb9925fa1|a-7fbeb9925fa1]] [[#^a-cd67932717dd|a-cd67932717dd]] [[#^a-8566071d9747|a-8566071d9747]] [[#^a-2e99e3b6eea6|a-2e99e3b6eea6]]
- r05 · Raw 13–13 · 2. Train on a task with observable outcomes · [[#Evidence r05|evidence]] for [[#^a-2e99e3b6eea6|a-2e99e3b6eea6]] [[#^a-ca9c636f6107|a-ca9c636f6107]] [[#^a-0aeb006a0959|a-0aeb006a0959]] [[#^a-eacd1077c75c|a-eacd1077c75c]] [[#^a-f98b58db86ee|a-f98b58db86ee]] [[#^a-9795c7c37c48|a-9795c7c37c48]] [[#^a-427a620ed096|a-427a620ed096]] [[#^a-6d43171af07d|a-6d43171af07d]] [[#^a-98e43930e74c|a-98e43930e74c]] [[#^a-6f6fb5041ff7|a-6f6fb5041ff7]] [[#^a-a50b4cf592bb|a-a50b4cf592bb]] [[#^a-5bb7d62dcb39|a-5bb7d62dcb39]] [[#^a-2522c0c62ac9|a-2522c0c62ac9]] [[#^a-81dcd6b45e89|a-81dcd6b45e89]] [[#^a-70c0531e4886|a-70c0531e4886]] [[#^a-51e91d2300c2|a-51e91d2300c2]] [[#^a-1b15d0ba6727|a-1b15d0ba6727]] [[#^a-738b632c6329|a-738b632c6329]] [[#^a-f105ae74af75|a-f105ae74af75]] [[#^a-68a32d625123|a-68a32d625123]]
- r06 · Raw 17–17 · 3. Check what the policy learned · [[#Evidence r06|evidence]] for [[#^a-94f0c2eb947e|a-94f0c2eb947e]] [[#^a-40904cb4a582|a-40904cb4a582]] [[#^a-29e5a3971562|a-29e5a3971562]] [[#^a-bed1c74e45e4|a-bed1c74e45e4]] [[#^a-2d3da3f70cdb|a-2d3da3f70cdb]] [[#^a-54c2b80c050b|a-54c2b80c050b]] [[#^a-b9bd6edecec6|a-b9bd6edecec6]] [[#^a-dfdaab49af99|a-dfdaab49af99]] [[#^a-331e3dcc80a5|a-331e3dcc80a5]] [[#^a-9802aabf101d|a-9802aabf101d]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-29b8dbb5e518|a-29b8dbb5e518]] [[#^a-cd67932717dd|a-cd67932717dd]] [[#^a-8566071d9747|a-8566071d9747]] [[#^a-843b2ff18d67|a-843b2ff18d67]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-808145f3f5d3|a-808145f3f5d3]] [[#^a-7fbeb9925fa1|a-7fbeb9925fa1]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-81dcd6b45e89|a-81dcd6b45e89]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-f98b58db86ee|a-f98b58db86ee]] [[#^a-9795c7c37c48|a-9795c7c37c48]] [[#^a-98e43930e74c|a-98e43930e74c]] [[#^a-895d4141e74d|a-895d4141e74d]] [[#^a-403c896c4d75|a-403c896c4d75]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-94f0c2eb947e|a-94f0c2eb947e]] [[#^a-40904cb4a582|a-40904cb4a582]] [[#^a-29e5a3971562|a-29e5a3971562]] [[#^a-bed1c74e45e4|a-bed1c74e45e4]] [[#^a-2d3da3f70cdb|a-2d3da3f70cdb]] [[#^a-54c2b80c050b|a-54c2b80c050b]] [[#^a-b9bd6edecec6|a-b9bd6edecec6]] [[#^a-dfdaab49af99|a-dfdaab49af99]] [[#^a-116aa895ce1a|a-116aa895ce1a]] [[#^a-46e87bbf5d0c|a-46e87bbf5d0c]] [[#^a-97de102fcc62|a-97de102fcc62]]
- s06 · Structured 35–35 · Practical implications · [[#Evidence s06|evidence]] for [[#^a-331e3dcc80a5|a-331e3dcc80a5]] [[#^a-9802aabf101d|a-9802aabf101d]] [[#^a-66496bbabb39|a-66496bbabb39]]
- s07 · Structured 39–39 · Evidence limits · [[#Evidence s07|evidence]] for [[#^a-54c2b80c050b|a-54c2b80c050b]] [[#^a-b9bd6edecec6|a-b9bd6edecec6]] [[#^a-dfdaab49af99|a-dfdaab49af99]]
- s08 · Structured 43–43 · Knowledge graph · navigation · Legacy topic index link.
- s09 · Structured 44–44 · Knowledge graph · navigation · Legacy topic index link.
- s10 · Structured 45–45 · Knowledge graph · navigation · Cross-reference to Foody’s separately indexed source.
- s11 · Structured 49–49 · Source · metadata · Citation list and canonical video URL.

### Evidence r02

[[AI Engineer - Raw/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Opening · lines 3–3

> **Source** — [Let LLMs Wander: Engineering RL Environments](https://www.youtube.com/watch?v=71V3fTaUp2Q), presented by Stefano Fiorucci (deepset) at AI Engineer Europe 2026. AI Engineer published the recording on 2026-04-08 UTC (40m 35s).

### Evidence r04

[[AI Engineer - Raw/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · 1. Package the task and its scoring rules · lines 9–9

> Prime Intellect’s Verifiers packages interaction and scoring as reusable Python environments. The examples progress from a single response scored against a reference to a conversation that maintains state and knows when to stop. The same environment can evaluate a model or supply rewards for training. [10:19](https://youtu.be/71V3fTaUp2Q?t=619) · [14:34](https://youtu.be/71V3fTaUp2Q?t=874)

### Evidence r05

[[AI Engineer - Raw/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · 2. Train on a task with observable outcomes · lines 13–13

> In tic-tac-toe, the environment keeps the board, validates the model’s move, plays the opponent’s turn, and scores the result. A supervised warm-up uses 174 non-losing games retained from 200 generated by GPT-5 mini. Two CISPO reinforcement learning rounds follow. The second increases opponent difficulty while retaining some imperfect play so the model can still practice exploiting mistakes. [18:52](https://youtu.be/71V3fTaUp2Q?t=1132) · [32:32](https://youtu.be/71V3fTaUp2Q?t=1952) · [Model card](https://huggingface.co/anakin87/LFM2-2.6B-mr-tictactoe)

### Evidence r06

[[AI Engineer - Raw/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · 3. Check what the policy learned · lines 17–17

> The final LFM2-2.6B model drew 97 of 100 games against the optimal opponent, up from 11 for base LFM2 and compared with 76 for GPT-5 mini. Each model played first. An earlier minimax opponent always picked the first equally good move, and the trained model exploited that predictable behavior. The failure surfaced in manual play despite strong automated scores. [35:30](https://youtu.be/71V3fTaUp2Q?t=2130) · [Model card evaluation](https://huggingface.co/anakin87/LFM2-2.6B-mr-tictactoe#evaluation)

### Evidence s01

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Overview · lines 21–21

> Fiorucci demonstrates how to turn a task into a reusable reinforcement learning environment. The model acts over multiple turns, the environment updates its state, and the verifier scores the resulting trajectory. This makes the same task useful for evaluation and post-training.

### Evidence s02

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Key concepts and mechanisms · lines 25–25

> - **Environment interface.** Define the initial state, the observations the model receives, which actions are valid, and when a rollout ends. Keep response parsing and scoring explicit so both can be checked independently.

### Evidence s03

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Warm-up and training.** Supervised examples establish the response format. Reinforcement learning then rewards successful play. Changing the mix of opponent strengths changes which strategies the model has opportunities to practice.

### Evidence s04

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Verifier design.** Track formatting, legal moves, and actual game outcomes separately. Inspect complete games to find failures, such as a fork allowed several moves before the loss.

### Evidence s05

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Evidence and examples · lines 31–31

> In the speaker’s 100-game comparison against an optimal minimax opponent, base LFM2-2.6B drew 11%, GPT-5 mini drew 76%, and the post-trained LFM2 drew 97%. A draw is the best achievable outcome against optimal play. Against a random opponent, GPT-5 mini and the post-trained model both won 90%. [Model card evaluation](https://huggingface.co/anakin87/LFM2-2.6B-mr-tictactoe#evaluation)

### Evidence s06

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Practical implications · lines 35–35

> Check that an opponent with multiple equally good moves exercises those alternatives. Varying its behavior and inspecting representative trajectories can reveal whether a high score depends on a predictable move order.

### Evidence s07

[[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Source note]] · Evidence limits · lines 39–39

> The comparison covers one game, with the model always moving first. The companion course documents the historical trainer used in the demo separately from its current training workflow. [Model card](https://huggingface.co/anakin87/LFM2-2.6B-mr-tictactoe) · [Course’s training chapter](https://github.com/anakin87/llm-rl-environments-lil-course/blob/main/chapters/07.md)

<!-- kg-data
{
  "id": "fiorucci-let-llms-wander-2026",
  "raw": "Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset.md",
  "title": "Let LLMs Wander",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=71V3fTaUp2Q",
  "published": "2026-04-08",
  "entities": {
    "stefano-fiorucci": [
      "Stefano Fiorucci",
      "person",
      "Speaker who documented training a language model to play tic-tac-toe."
    ],
    "verifiers": [
      "Verifiers",
      "implementation",
      "Prime Intellect's library for packaging callable task environments and scoring."
    ],
    "rl-environment": [
      "Reinforcement learning environment",
      "environment",
      "A task setting that provides state, observations, permitted actions, termination, and feedback."
    ],
    "task-verifier": [
      "Task verifier",
      "role",
      "A component assigned to assess whether an agent attempt satisfies task criteria."
    ],
    "rl-environment-interface": [
      "Environment interface",
      "artifact",
      "The contract defining task state, observations, permitted actions, and termination."
    ],
    "supervised-fine-tuning": [
      "Supervised fine-tuning",
      "method",
      "Update model weights using target outputs from supervised demonstrations.",
      [
        "SFT"
      ]
    ],
    "cispo": [
      "CISPO",
      "method",
      "Clipped Importance Sampling Policy Optimization, the reinforcement learning method used for Fiorucci’s training rounds."
    ],
    "lifecycle-model-post-training": [
      "Model post-training",
      "process",
      "Adaptation applied to a pretrained model for additional behaviors or capabilities."
    ],
    "tic-tac-toe-environment": [
      "Fiorucci’s tic-tac-toe environment",
      "environment",
      "The experiment environment that keeps board state, plays opponent moves, validates actions and grades outcomes."
    ],
    "tic-tac-toe-board": [
      "Tic-tac-toe board",
      "state",
      "The current grid position used to validate and apply moves."
    ],
    "tic-tac-toe-training": [
      "Fiorucci’s tic-tac-toe training run",
      "experiment",
      "The supervised warm-up and two reinforcement learning rounds applied to LFM2-2.6B."
    ],
    "ttt-supervised-warmup": [
      "Tic-tac-toe supervised warm-up",
      "step",
      "Train the base model using non-losing demonstration games before RL."
    ],
    "ttt-rl-round-one": [
      "Tic-tac-toe RL round one",
      "step",
      "First round of CISPO training on tic-tac-toe."
    ],
    "ttt-rl-round-two": [
      "Tic-tac-toe RL round two",
      "step",
      "Second round of CISPO training on tic-tac-toe with stronger opponents."
    ],
    "ttt-warmup-demonstrations": [
      "Tic-tac-toe warm-up demonstrations",
      "dataset",
      "The non-losing subset of synthetic games used for supervised warm-up."
    ],
    "lfm2-2-6b": [
      "LFM2-2.6B",
      "model",
      "Liquid AI's base model used in Fiorucci's game-training comparison."
    ],
    "lfm2-2-6b-mr-tictactoe": [
      "LFM2-2.6B Mr. Tic Tac Toe",
      "model",
      "The specialization after supervised warm-up and two rounds of CISPO."
    ],
    "ttt-check-move": [
      "Validate tic-tac-toe move",
      "step",
      "Check the model’s proposed move against the state and game rules."
    ],
    "ttt-opponent-turn": [
      "Apply opponent move",
      "step",
      "Move the opponent and update the game state."
    ],
    "ttt-score-game": [
      "Score the tic-tac-toe rollout",
      "step",
      "Evaluate game outcome and behavior after an attempted game."
    ],
    "ttt-draw-rate": [
      "Tic-tac-toe draw rate",
      "metric",
      "Fraction of evaluation games that ended in draws."
    ],
    "ttt-win-rate": [
      "Tic-tac-toe win rate",
      "metric",
      "Fraction of evaluation games that ended in wins."
    ],
    "ttt-optimal-opponent-experiment": [
      "Tic-tac-toe optimal opponent comparison",
      "experiment",
      "The reported 100-game-per-setting first-mover evaluation against an optimal minimax opponent."
    ],
    "ttt-random-opponent-experiment": [
      "Tic-tac-toe random opponent comparison",
      "experiment",
      "The comparison of model play against a random opponent."
    ],
    "ttt-minimax-opponent": [
      "Optimal minimax opponent",
      "agent",
      "An opponent using minimax to choose optimal moves in the evaluated game."
    ],
    "ttt-predictable-opponent": [
      "Deterministic minimax tie-break",
      "problem",
      "Choosing the first of equally good moves permits learning a predictable move sequence."
    ],
    "ttt-manual-play": [
      "Manual tic-tac-toe play test",
      "activity",
      "Human play used to inspect behavior beyond automated game scores."
    ],
    "ttt-output-format-compliance": [
      "Tic-tac-toe output format compliance",
      "metric",
      "Whether the model's action is emitted in the expected format."
    ],
    "ttt-move-legality": [
      "Tic-tac-toe move legality",
      "metric",
      "Whether the action is legal under the current game state."
    ],
    "multi-turn-rollout": [
      "Multi-turn rollout",
      "process",
      "A task attempt with repeated exchanges between an agent and its environment."
    ],
    "rollout-termination": [
      "Rollout termination condition",
      "rule",
      "A condition that ends an attempt or episode."
    ]
  },
  "claims": [
    [
      "verifiers",
      "supports",
      "rl-environment",
      "description",
      [
        "r04",
        "s01"
      ],
      {
        "implementation": "Reusable Python packages for interaction and scoring"
      }
    ],
    [
      "rl-environment",
      "has_part",
      "rl-environment-interface",
      "description",
      [
        "s02"
      ]
    ],
    [
      "rl-environment-interface",
      "contains",
      "rollout-termination",
      "description",
      [
        "r04",
        "s02"
      ],
      {
        "also_defines": "Initial state, model observations, and permitted actions."
      }
    ],
    [
      "rl-environment",
      "supports",
      "lifecycle-model-post-training",
      "description",
      [
        "r04",
        "s01"
      ],
      {
        "also_used_for": "Evaluation"
      }
    ],
    [
      "rl-environment",
      "supports",
      "multi-turn-rollout",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "task-verifier",
      "performs",
      "score-rollout",
      "description",
      [
        "s01"
      ]
    ],
    [
      "tic-tac-toe-environment",
      "instance_of",
      "rl-environment",
      "description",
      [
        "r04",
        "r05"
      ]
    ],
    [
      "tic-tac-toe-environment",
      "records",
      "tic-tac-toe-board",
      "description",
      [
        "r05"
      ]
    ],
    [
      "tic-tac-toe-environment",
      "has_step",
      "ttt-check-move",
      "description",
      [
        "r05"
      ]
    ],
    [
      "tic-tac-toe-environment",
      "has_step",
      "ttt-opponent-turn",
      "description",
      [
        "r05"
      ]
    ],
    [
      "tic-tac-toe-environment",
      "has_step",
      "ttt-score-game",
      "description",
      [
        "r05",
        "s04"
      ]
    ],
    [
      "ttt-check-move",
      "validates",
      "ttt-move-legality",
      "description",
      [
        "r05",
        "s04"
      ]
    ],
    [
      "ttt-opponent-turn",
      "modifies",
      "tic-tac-toe-board",
      "description",
      [
        "r05"
      ]
    ],
    [
      "ttt-check-move",
      "precedes",
      "ttt-opponent-turn",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "tic-tac-toe-environment",
        "condition": "The game can continue after the player's move."
      }
    ],
    [
      "ttt-score-game",
      "invokes",
      "score-rollout",
      "description",
      [
        "r05",
        "s04"
      ]
    ],
    [
      "ttt-score-game",
      "has_metric",
      "ttt-output-format-compliance",
      "recommendation",
      [
        "s04"
      ]
    ],
    [
      "ttt-score-game",
      "has_metric",
      "ttt-move-legality",
      "recommendation",
      [
        "s04"
      ]
    ],
    [
      "ttt-score-game",
      "has_metric",
      "ttt-draw-rate",
      "description",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "reported_by",
      "stefano-fiorucci",
      "reported",
      [
        "r02",
        "r05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "uses",
      "lfm2-2-6b",
      "description",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "produces",
      "lfm2-2-6b-mr-tictactoe",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "has_step",
      "ttt-supervised-warmup",
      "description",
      [
        "r05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "has_step",
      "ttt-rl-round-one",
      "description",
      [
        "r05"
      ]
    ],
    [
      "tic-tac-toe-training",
      "has_step",
      "ttt-rl-round-two",
      "description",
      [
        "r05"
      ]
    ],
    [
      "ttt-supervised-warmup",
      "applies",
      "supervised-fine-tuning",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "ttt-supervised-warmup",
      "consumes",
      "ttt-warmup-demonstrations",
      "description",
      [
        "r05"
      ]
    ],
    [
      "ttt-warmup-demonstrations",
      "has_value",
      {
        "value": 174,
        "datatype": "integer",
        "unit": "games"
      },
      "reported",
      [
        "r05"
      ],
      {
        "selection": "Non-losing games selected from 200 synthetic games",
        "generator": "gpt-5-mini"
      }
    ],
    [
      "ttt-rl-round-one",
      "applies",
      "cispo",
      "description",
      [
        "r05"
      ]
    ],
    [
      "ttt-rl-round-two",
      "applies",
      "cispo",
      "description",
      [
        "r05"
      ],
      {
        "condition": "Stronger opponents, with some imperfect adversary play retained."
      }
    ],
    [
      "ttt-supervised-warmup",
      "precedes",
      "ttt-rl-round-one",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "tic-tac-toe-training"
      }
    ],
    [
      "ttt-rl-round-one",
      "precedes",
      "ttt-rl-round-two",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "tic-tac-toe-training"
      }
    ],
    [
      "ttt-optimal-opponent-experiment",
      "uses",
      "ttt-minimax-opponent",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "ttt-optimal-opponent-experiment",
      "has_metric",
      "ttt-draw-rate",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "ttt-optimal-opponent-experiment",
      "has_value",
      {
        "value": 11,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "r06",
        "s05",
        "s07"
      ],
      {
        "metric": "ttt-draw-rate",
        "model": "lfm2-2-6b",
        "games": 100,
        "condition": "Model always moves first"
      }
    ],
    [
      "ttt-optimal-opponent-experiment",
      "has_value",
      {
        "value": 76,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "r06",
        "s05",
        "s07"
      ],
      {
        "metric": "ttt-draw-rate",
        "model": "gpt-5-mini",
        "games": 100,
        "condition": "Model always moves first"
      }
    ],
    [
      "ttt-optimal-opponent-experiment",
      "has_value",
      {
        "value": 97,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "r06",
        "s05",
        "s07"
      ],
      {
        "metric": "ttt-draw-rate",
        "model": "lfm2-2-6b-mr-tictactoe",
        "games": 100,
        "condition": "Model always moves first"
      }
    ],
    [
      "ttt-random-opponent-experiment",
      "has_value",
      {
        "value": 90,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "s05"
      ],
      {
        "metric": "ttt-win-rate",
        "model": "gpt-5-mini",
        "games": 100
      }
    ],
    [
      "ttt-random-opponent-experiment",
      "has_value",
      {
        "value": 90,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "s05"
      ],
      {
        "metric": "ttt-win-rate",
        "model": "lfm2-2-6b-mr-tictactoe",
        "games": 100
      }
    ],
    [
      "ttt-minimax-opponent",
      "has_outcome",
      "ttt-predictable-opponent",
      "observation",
      [
        "r06",
        "s06"
      ],
      {
        "condition": "Earlier opponent implementation used first optimal move as a tie-breaker."
      }
    ],
    [
      "ttt-manual-play",
      "exposes",
      "ttt-predictable-opponent",
      "observation",
      [
        "r06",
        "s06"
      ],
      {
        "result": "Found a brittle policy despite strong automated scores."
      }
    ],
    [
      "ttt-minimax-opponent",
      "mitigates",
      "ttt-predictable-opponent",
      "recommendation",
      [
        "s06"
      ],
      {
        "condition": "Vary which equally optimal move is chosen and inspect trajectories."
      }
    ],
    [
      "ttt-random-opponent-experiment",
      "has_metric",
      "ttt-win-rate",
      "reported",
      [
        "s05"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Category is represented in the article index."
    ],
    "r03": [
      "metadata",
      "Companion materials are named in the note and referenced from evidence."
    ],
    "s08": [
      "navigation",
      "Legacy topic index link."
    ],
    "s09": [
      "navigation",
      "Legacy topic index link."
    ],
    "s10": [
      "navigation",
      "Cross-reference to Foody’s separately indexed source."
    ],
    "s11": [
      "metadata",
      "Citation list and canonical video URL."
    ]
  },
  "raw_sha256": "92418e944c691653527957a75409d6ccaea050693a802eb75708d2063af08ea0",
  "summary_sha256": "f3213a4298792b157da013188d2d46d95155be57eb1465a7fbcfcf5dc9ec17b8"
}
-->
