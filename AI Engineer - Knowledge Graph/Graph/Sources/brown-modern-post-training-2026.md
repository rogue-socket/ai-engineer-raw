---
type: kg-source
kg_id: brown-modern-post-training-2026
document_key: "youtube:V-EDrhIhHzQ"
raw_sha256: 75000d48bd80ab195c5763833103a20bfc21d2b1cf11cb1d763d57ce31c4b620
summary_sha256: e1dcbc3303112c72c4f2cacda989b950437d03abedb1bea22a458317e4baf0a5
source_kind: talk
tags: ["kg/source", "source/talk", "topic/post-training", "topic/reinforcement-learning"]
source_url: "https://www.youtube.com/watch?v=V-EDrhIhHzQ"
published: "2026-07-13"
---
# Modern Post-Training

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Raw note]] · [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Structured note]]

[Published source](https://www.youtube.com/watch?v=V-EDrhIhHzQ)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-v1|Verifiers V1]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers|Verifiers]] · description · scope = Architecture and capability at the time of the workshop · [[#Evidence r02|r02]] [[#Evidence r04|r04]] [[#Evidence s09|s09]] ^a-2907ce1f715f
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-v1|Verifiers V1]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/task-set|Task set]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-5d0832e62bae
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-v1|Verifiers V1]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-6945bc3e26c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-v1|Verifiers V1]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime|Agent runtime]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-41a9afba30e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-set|Task set]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/scored-environment-task|Scored environment task]] · description · [[#Evidence r04|r04]] ^a-8416882d6f7c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime|Agent runtime]] · description · [[#Evidence r04|r04]] ^a-854ebc19c121
- [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-5ae03ae96a95
- [[AI Engineer - Knowledge Graph/Graph/Entities/shortest-correct-reward|Shortest-correct bonus]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/grouped-rollouts|Grouped rollouts]] · illustration · criterion = Among correct attempts at the same task, give a relative length bonus. · [[#Evidence r04|r04]] [[#Evidence s07|s07]] ^a-962cd903b7fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] · description · [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-c0e94e1d115e
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-api-adapter|Model API adapter]] · description · [[#Evidence r05|r05]] ^a-e08896684458
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/evaluation-client|Evaluation client]] · description · [[#Evidence r05|r05]] ^a-d443957362b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/training-client|Training client]] · description · [[#Evidence r05|r05]] ^a-a64f3def5d20
- [[AI Engineer - Knowledge Graph/Graph/Entities/training-client|Training client]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/sampled-token-ids|Sampled token IDs]] · description · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-d7802db2f577
- [[AI Engineer - Knowledge Graph/Graph/Entities/training-client|Training client]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/token-log-probability|Token log probability]] · description · [[#Evidence r05|r05]] ^a-609041e0c4df
- [[AI Engineer - Knowledge Graph/Graph/Entities/branching-message-trace|Branching message trace]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-67f4ec6701c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/renderers|Renderers]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/token-prefix-continuity|Token-prefix continuity]] · description · condition = Continuing the same interaction; material at tool-response or truncation boundaries. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] [[#Evidence s08|s08]] ^a-52c8b9c1765e
- [[AI Engineer - Knowledge Graph/Graph/Entities/token-prefix-continuity|Token-prefix continuity]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/sampled-token-ids|Sampled token IDs]] · description · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-9f24ca336c91
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] · description · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-c235aabc7d62
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-generate-rollout|Generate rollout asynchronously]] · description · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-e1980a62dc3b
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-collect-rollouts|Collect completed rollouts]] · description · [[#Evidence r07|r07]] ^a-004e1f86bd0d
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-update-weights|Update weights from available batches]] · description · [[#Evidence r07|r07]] ^a-fcde29a8ba70
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-generate-rollout|Generate rollout asynchronously]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/inference-serving|Inference serving]] · description · [[#Evidence r07|r07]] ^a-7b26b167cdf5
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-collect-rollouts|Collect completed rollouts]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-orchestration|Rollout orchestration]] · description · [[#Evidence r07|r07]] ^a-db52af9f9680
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-collect-rollouts|Collect completed rollouts]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/async-update-weights|Update weights from available batches]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] · condition = For an individual training batch; other generation can run concurrently. · [[#Evidence r07|r07]] ^a-4c7eec7fc0af
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-update-weights|Update weights from available batches]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-weight-update|Model-weight update]] · description · [[#Evidence r07|r07]] ^a-b94af3680626
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-generate-rollout|Generate rollout asynchronously]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/weight-version|Model weight version]] · recommendation · purpose = Quantify data age alongside throughput. · [[#Evidence s04|s04]] ^a-6de34652e513
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/weight-version|Model weight version]] · description · tradeoff = Some attempts were generated with earlier weights; accepting them reduces waiting on slow attempts. · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-fb55be915963
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-algorithm|Training algorithm]] · description · selection scope = Algorithms can differ by environment. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-32fd76749097
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-loss|Training loss]] · description · separation = Loss applies the learning signal provided by rollout preparation. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-03de72c62970
- [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-token-likelihood|Reference-token likelihood]] · definition · sequence source = Teacher or existing demonstrations · [[#Evidence s06|s06]] ^a-046781afdc59
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-distillation|On-policy distillation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/teacher-referenced-token-score|Teacher-referenced token score]] · definition · sequence source = Student · [[#Evidence r08|r08]] [[#Evidence s06|s06]] ^a-1dcc49bb2f56
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-distillation|On-policy distillation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] · definition · [[#Evidence r08|r08]] [[#Evidence s06|s06]] ^a-c132c8a9e06c
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-derived-advantage|Reward-derived advantage]] · definition · sequence source = Current or recent policy · [[#Evidence r08|r08]] [[#Evidence s06|s06]] ^a-81262cddfaf1
- [[AI Engineer - Knowledge Graph/Graph/Entities/reward-derived-advantage|Reward-derived advantage]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · definition · [[#Evidence r08|r08]] [[#Evidence s06|s06]] ^a-487cfaa6d996
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-intellect-lab|Prime Intellect Lab]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · scope = Hosted workflow shown at workshop date. · [[#Evidence r08|r08]] [[#Evidence s09|s09]] ^a-5f4e5fb93c74
- [[AI Engineer - Knowledge Graph/Graph/Entities/glm-5-rental-estimate|Brown’s GLM-5 compute estimate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/glm-5|GLM-5]] · reported · [[#Evidence r07|r07]] [[#Evidence s07|s07]] [[#Evidence s09|s09]] ^a-e4a09dc2d6a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/glm-5-rental-estimate|Brown’s GLM-5 compute estimate]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/will-brown|Will Brown]] · reported · [[#Evidence r02|r02]] [[#Evidence r07|r07]] ^a-7a54b6236f46
- [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · recommendation · control = Keep tasks and scoring fixed; vary one component at a time. · [[#Evidence s02|s02]] [[#Evidence s08|s08]] ^a-0b9398f18d8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-inspection|Rollout inspection]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/token-prefix-continuity|Token-prefix continuity]] · recommendation · [[#Evidence s03|s03]] [[#Evidence s08|s08]] ^a-48f6da20ccd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/glm-5-rental-estimate|Brown’s GLM-5 compute estimate]] **has value** 50000 USD · reported · approximate = True · run = 1,000 steps on 28 nodes over roughly three days at rented compute prices · [[#Evidence r07|r07]] [[#Evidence s07|s07]] [[#Evidence s09|s09]] ^a-b59bd076245b
- [[AI Engineer - Knowledge Graph/Graph/Entities/glm-5-rental-estimate|Brown’s GLM-5 compute estimate]] **has value** 1000 model update steps · reported · condition = Setup for the rental-cost estimate · nodes = 28 · elapsed days = 3 · elapsed approximate = True · [[#Evidence r07|r07]] ^a-69bc83cf5610

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Source references or classification retained in the note.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-2907ce1f715f|a-2907ce1f715f]] [[#^a-7a54b6236f46|a-7a54b6236f46]]
- r03 · Raw 5–5 · Opening · metadata · Source references or classification retained in the note.
- r04 · Raw 9–9 · 1. Compose the environment and start with evaluation · [[#Evidence r04|evidence]] for [[#^a-2907ce1f715f|a-2907ce1f715f]] [[#^a-5d0832e62bae|a-5d0832e62bae]] [[#^a-6945bc3e26c9|a-6945bc3e26c9]] [[#^a-41a9afba30e6|a-41a9afba30e6]] [[#^a-8416882d6f7c|a-8416882d6f7c]] [[#^a-854ebc19c121|a-854ebc19c121]] [[#^a-5ae03ae96a95|a-5ae03ae96a95]] [[#^a-962cd903b7fa|a-962cd903b7fa]]
- r05 · Raw 13–13 · 2. Route model calls through an interception server · [[#Evidence r05|evidence]] for [[#^a-c0e94e1d115e|a-c0e94e1d115e]] [[#^a-e08896684458|a-e08896684458]] [[#^a-d443957362b7|a-d443957362b7]] [[#^a-a64f3def5d20|a-a64f3def5d20]] [[#^a-d7802db2f577|a-d7802db2f577]] [[#^a-609041e0c4df|a-609041e0c4df]]
- r06 · Raw 17–17 · 3. Keep the exact token history · [[#Evidence r06|evidence]] for [[#^a-d7802db2f577|a-d7802db2f577]] [[#^a-67f4ec6701c3|a-67f4ec6701c3]] [[#^a-52c8b9c1765e|a-52c8b9c1765e]] [[#^a-9f24ca336c91|a-9f24ca336c91]]
- r07 · Raw 21–21 · 4. Overlap inference and training · [[#Evidence r07|evidence]] for [[#^a-c235aabc7d62|a-c235aabc7d62]] [[#^a-e1980a62dc3b|a-e1980a62dc3b]] [[#^a-004e1f86bd0d|a-004e1f86bd0d]] [[#^a-fcde29a8ba70|a-fcde29a8ba70]] [[#^a-7b26b167cdf5|a-7b26b167cdf5]] [[#^a-db52af9f9680|a-db52af9f9680]] [[#^a-4c7eec7fc0af|a-4c7eec7fc0af]] [[#^a-b94af3680626|a-b94af3680626]] [[#^a-fb55be915963|a-fb55be915963]] [[#^a-e4a09dc2d6a6|a-e4a09dc2d6a6]] [[#^a-7a54b6236f46|a-7a54b6236f46]] [[#^a-b59bd076245b|a-b59bd076245b]] [[#^a-69bc83cf5610|a-69bc83cf5610]]
- r08 · Raw 25–25 · 5. Configure how the rollout becomes a training signal · [[#Evidence r08|evidence]] for [[#^a-32fd76749097|a-32fd76749097]] [[#^a-03de72c62970|a-03de72c62970]] [[#^a-1dcc49bb2f56|a-1dcc49bb2f56]] [[#^a-c132c8a9e06c|a-c132c8a9e06c]] [[#^a-81262cddfaf1|a-81262cddfaf1]] [[#^a-487cfaa6d996|a-487cfaa6d996]] [[#^a-5f4e5fb93c74|a-5f4e5fb93c74]]
- s01 · Structured 22–22 · Overview · [[#Evidence s01|evidence]] for [[#^a-5d0832e62bae|a-5d0832e62bae]] [[#^a-c0e94e1d115e|a-c0e94e1d115e]]
- s02 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-5d0832e62bae|a-5d0832e62bae]] [[#^a-6945bc3e26c9|a-6945bc3e26c9]] [[#^a-41a9afba30e6|a-41a9afba30e6]] [[#^a-5ae03ae96a95|a-5ae03ae96a95]] [[#^a-0b9398f18d8c|a-0b9398f18d8c]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-67f4ec6701c3|a-67f4ec6701c3]] [[#^a-52c8b9c1765e|a-52c8b9c1765e]] [[#^a-9f24ca336c91|a-9f24ca336c91]] [[#^a-48f6da20ccd6|a-48f6da20ccd6]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-c235aabc7d62|a-c235aabc7d62]] [[#^a-e1980a62dc3b|a-e1980a62dc3b]] [[#^a-6de34652e513|a-6de34652e513]] [[#^a-fb55be915963|a-fb55be915963]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-32fd76749097|a-32fd76749097]] [[#^a-03de72c62970|a-03de72c62970]]
- s06 · Structured 31–35 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-046781afdc59|a-046781afdc59]] [[#^a-1dcc49bb2f56|a-1dcc49bb2f56]] [[#^a-c132c8a9e06c|a-c132c8a9e06c]] [[#^a-81262cddfaf1|a-81262cddfaf1]] [[#^a-487cfaa6d996|a-487cfaa6d996]]
- s07 · Structured 39–39 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-962cd903b7fa|a-962cd903b7fa]] [[#^a-e4a09dc2d6a6|a-e4a09dc2d6a6]] [[#^a-b59bd076245b|a-b59bd076245b]]
- s08 · Structured 43–43 · Practical implications · [[#Evidence s08|evidence]] for [[#^a-52c8b9c1765e|a-52c8b9c1765e]] [[#^a-0b9398f18d8c|a-0b9398f18d8c]] [[#^a-48f6da20ccd6|a-48f6da20ccd6]]
- s09 · Structured 47–47 · Evidence limits · [[#Evidence s09|evidence]] for [[#^a-2907ce1f715f|a-2907ce1f715f]] [[#^a-5f4e5fb93c74|a-5f4e5fb93c74]] [[#^a-e4a09dc2d6a6|a-e4a09dc2d6a6]] [[#^a-b59bd076245b|a-b59bd076245b]]
- s10 · Structured 51–51 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s11 · Structured 52–52 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s12 · Structured 53–53 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s13 · Structured 54–54 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s14 · Structured 55–55 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s15 · Structured 59–59 · Source · metadata · Source references or classification retained in the note.

### Evidence r02

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Opening · lines 3–3

> **Source** — [Modern Post-Training: A Deep Dive](https://www.youtube.com/watch?v=V-EDrhIhHzQ), presented by Will Brown (Prime Intellect) at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-07-13 (46m 52s).

### Evidence r04

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · 1. Compose the environment and start with evaluation · lines 9–9

> Verifiers V1 loads the task set, harness, and runtime independently. The task set supplies work and scoring rules. The harness runs the agent. The runtime supplies the process or sandbox where it executes. The same task package can support evaluation, data generation, and training. Brown demonstrates group-level scoring with a bonus for the shortest correct attempt in a group. [05:47](https://youtu.be/V-EDrhIhHzQ?t=347) · [12:45](https://youtu.be/V-EDrhIhHzQ?t=765) · [17:24](https://youtu.be/V-EDrhIhHzQ?t=1044)

### Evidence r05

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · 2. Route model calls through an interception server · lines 13–13

> The harness makes its normal model requests to a Verifiers-managed endpoint. Adapters translate between supported API formats. The endpoint routes calls to an evaluation or training client, which can capture the sampled token IDs and log probabilities needed for training. [22:00](https://youtu.be/V-EDrhIhHzQ?t=1320) · [Verifiers V1](https://www.primeintellect.ai/blog/verifiers-v1)

### Evidence r06

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · 3. Keep the exact token history · lines 17–17

> A message trace describes the interactions, including branches from subagents or parallel calls. Training also needs the tokens the model actually sampled. Decoding to text and tokenizing again can change them. Renderers extend the existing token prefix when an interaction continues and handle model-specific chat framing. [24:12](https://youtu.be/V-EDrhIhHzQ?t=1452) · [Renderers](https://www.primeintellect.ai/blog/renderers)

### Evidence r07

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · 4. Overlap inference and training · lines 21–21

> PrimeRL runs inference and model updates separately. The orchestrator collects completed rollouts into training batches while inference workers keep serving, so a few long attempts cause less waiting. This allows some rollouts generated with earlier weights into the training data. Brown estimates about $50,000 at rental prices for 1,000 steps in roughly three days on one 28-node GLM-5 coding setup. [29:34](https://youtu.be/V-EDrhIhHzQ?t=1774) · [31:49](https://youtu.be/V-EDrhIhHzQ?t=1909)

### Evidence r08

[[AI Engineer - Raw/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · 5. Configure how the rollout becomes a training signal · lines 25–25

> PrimeRL separates rollout scoring and credit assignment from the trainer’s loss. On-policy distillation scores student-generated tokens with a teacher. Reinforcement learning derives its signal from task rewards. Brown closes with Lab’s hosted training workflow. [38:01](https://youtu.be/V-EDrhIhHzQ?t=2281) · [41:09](https://youtu.be/V-EDrhIhHzQ?t=2469) · [42:25](https://youtu.be/V-EDrhIhHzQ?t=2545)

### Evidence s01

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Overview · lines 22–22

> Brown presents the systems behind modern agent post-training. A reusable environment controls the work and measures outcomes. An interception layer connects the harness to inference. PrimeRL turns the resulting traces into training batches and updates the model.

### Evidence s02

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Task set, harness, and runtime.** Fix the tasks and scoring while changing the agent implementation or execution backend. Use the same task package to establish an evaluation baseline before training. [Verifiers V1](https://www.primeintellect.ai/blog/verifiers-v1)

### Evidence s03

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Trace fidelity.** Preserve message branches for inspection and the actual sampled token sequences for learning. Compare the next-turn inference prefix with the recorded tokens, especially around tool responses and truncated turns. [Renderers](https://www.primeintellect.ai/blog/renderers)

### Evidence s04

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Asynchronous rollouts.** Let inference and training overlap to reduce the impact of slow attempts. Track the weight version used for each rollout so throughput gains can be assessed alongside the age of the training data. [29:34](https://youtu.be/V-EDrhIhHzQ?t=1774)

### Evidence s05

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Algorithm and loss.** Rollout preparation determines the learning signal. The trainer applies the chosen loss. PrimeRL can select different algorithms per environment. [Algorithms layer](https://www.primeintellect.ai/blog/algorithms-layer)

### Evidence s06

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 31–35

> | Method | Who produces the sequence | Learning signal |
> | --- | --- | --- |
> | Supervised fine-tuning | A teacher or existing demonstrations | Likelihood of the reference tokens |
> | On-policy distillation | The student | Teacher log probabilities on the student’s tokens |
> | Reinforcement learning | The current or recent policy | An advantage derived from the task reward |

### Evidence s07

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Evidence and examples · lines 39–39

> Brown uses a shortest-correct bonus to show why some rewards need multiple attempts at the same task. The correctness score and the relative length bonus capture different goals. His GLM-5 example illustrates the infrastructure cost of long-horizon runs. [17:24](https://youtu.be/V-EDrhIhHzQ?t=1044) · [31:49](https://youtu.be/V-EDrhIhHzQ?t=1909)

### Evidence s08

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Practical implications · lines 43–43

> Start with a representative evaluation. Switch one component at a time to tell whether a result came from the harness, the model, or both. Inspect rollout traces and verify token continuity before interpreting changes in the training reward.

### Evidence s09

[[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Source note]] · Evidence limits · lines 47–47

> Brown’s estimate of about $50,000 covers a specific GLM-5 training setup at rented compute prices. The Verifiers interface and Lab capabilities describe their status at the time of the workshop. [Conference transcript](https://ai.engineer/talks/V-EDrhIhHzQ-modern-post-training-deep-dive)

<!-- kg-data
{
  "id": "brown-modern-post-training-2026",
  "raw": "Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect.md",
  "title": "Modern Post-Training",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=V-EDrhIhHzQ",
  "published": "2026-07-13",
  "entities": {
    "verifiers-v1": [
      "Verifiers V1",
      "implementation",
      "Verifiers architecture loading task set, harness, and runtime independently."
    ],
    "agent-runtime": [
      "Agent runtime",
      "environment",
      "The execution substrate in which a harness and its agent work run."
    ],
    "task-set": [
      "Task set",
      "artifact",
      "An identified collection of tasks and their scoring criteria."
    ],
    "verifiers-interception-server": [
      "Verifiers interception server",
      "implementation",
      "A managed endpoint routing harness API requests into evaluation or training clients."
    ],
    "model-api-adapter": [
      "Model API adapter",
      "implementation",
      "A component translating between supported model request and response formats."
    ],
    "evaluation-client": [
      "Evaluation client",
      "implementation",
      "The interception client that forwards requests and records evidence for evaluation."
    ],
    "training-client": [
      "Training client",
      "implementation",
      "The interception client that retains token-level metadata for training."
    ],
    "sampled-token-ids": [
      "Sampled token IDs",
      "artifact",
      "The precise token IDs emitted by inference during generation."
    ],
    "token-log-probability": [
      "Token log probability",
      "metric",
      "Logarithm of the probability assigned to a particular token in its context."
    ],
    "branching-message-trace": [
      "Branching message trace",
      "artifact",
      "The message-level interaction record including branches created by subagents and parallel calls."
    ],
    "renderers": [
      "Renderers",
      "implementation",
      "Prime Intellect's library that retains token-prefix fidelity across continued interactions."
    ],
    "token-prefix-continuity": [
      "Token-prefix continuity",
      "rule",
      "The next-turn input retains the relevant original sampled token sequence exactly."
    ],
    "async-rl-loop": [
      "Asynchronous RL rollout loop",
      "process",
      "Overlap inference that gathers attempts with updates computed from previously completed attempts."
    ],
    "async-generate-rollout": [
      "Generate rollout asynchronously",
      "step",
      "Inference workers produce attempts as trainer updates proceed."
    ],
    "async-collect-rollouts": [
      "Collect completed rollouts",
      "step",
      "Orchestrator collects finished attempts into training batches."
    ],
    "async-update-weights": [
      "Update weights from available batches",
      "step",
      "The trainer updates model parameters from assembled batches."
    ],
    "weight-version": [
      "Model weight version",
      "artifact",
      "Identifier for the model parameter revision used to generate an attempt."
    ],
    "shortest-correct-reward": [
      "Shortest-correct bonus",
      "rule",
      "Reward the most concise correct attempt relative to other answers in its group."
    ],
    "grouped-rollouts": [
      "Grouped rollouts",
      "dataset",
      "Multiple independent attempts at a shared task used to compute relative feedback."
    ],
    "training-algorithm": [
      "Training algorithm",
      "method",
      "Rules and data preparation that assign a learning signal to sampled or supplied sequences."
    ],
    "training-loss": [
      "Training loss",
      "concept",
      "Objective applied during optimization to compute a model parameter update."
    ],
    "reference-token-likelihood": [
      "Reference-token likelihood",
      "metric",
      "Likelihood the trained model assigns to reference or demonstration tokens."
    ],
    "teacher-referenced-token-score": [
      "Teacher-referenced token score",
      "artifact",
      "Teacher-assigned log probabilities on tokens sampled by the student."
    ],
    "reinforcement-learning": [
      "Reinforcement learning",
      "method",
      "Improve a policy from rewards assigned to its interactions or outputs."
    ],
    "reward-derived-advantage": [
      "Reward-derived advantage",
      "result",
      "A relative learning signal derived from observed rewards."
    ],
    "prime-intellect-lab": [
      "Prime Intellect Lab",
      "system",
      "Hosted workflow for model evaluation and training presented by Brown."
    ],
    "glm-5": [
      "GLM-5",
      "model",
      "The model named GLM-5 used in Brown's illustrative coding setup."
    ],
    "glm-5-rental-estimate": [
      "Brown’s GLM-5 compute estimate",
      "result",
      "An estimate for 1,000 steps on one long-horizon 28-node GLM-5 coding setup at rented prices."
    ]
  },
  "claims": [
    [
      "verifiers-v1",
      "implements",
      "verifiers",
      "description",
      [
        "r02",
        "r04",
        "s09"
      ],
      {
        "scope": "Architecture and capability at the time of the workshop"
      }
    ],
    [
      "verifiers-v1",
      "has_part",
      "task-set",
      "description",
      [
        "r04",
        "s01",
        "s02"
      ]
    ],
    [
      "verifiers-v1",
      "has_part",
      "agent-harness",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "verifiers-v1",
      "has_part",
      "agent-runtime",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "task-set",
      "contains",
      "scored-environment-task",
      "description",
      [
        "r04"
      ]
    ],
    [
      "agent-harness",
      "runs_in",
      "agent-runtime",
      "description",
      [
        "r04"
      ]
    ],
    [
      "environment-package",
      "supports",
      "lifecycle-model-post-training",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "shortest-correct-reward",
      "consumes",
      "grouped-rollouts",
      "illustration",
      [
        "r04",
        "s07"
      ],
      {
        "criterion": "Among correct attempts at the same task, give a relative length bonus."
      }
    ],
    [
      "agent-harness",
      "uses",
      "verifiers-interception-server",
      "description",
      [
        "r05",
        "s01"
      ]
    ],
    [
      "verifiers-interception-server",
      "uses",
      "model-api-adapter",
      "description",
      [
        "r05"
      ]
    ],
    [
      "verifiers-interception-server",
      "exposes",
      "evaluation-client",
      "description",
      [
        "r05"
      ]
    ],
    [
      "verifiers-interception-server",
      "exposes",
      "training-client",
      "description",
      [
        "r05"
      ]
    ],
    [
      "training-client",
      "records",
      "sampled-token-ids",
      "description",
      [
        "r05",
        "r06"
      ]
    ],
    [
      "training-client",
      "records",
      "token-log-probability",
      "description",
      [
        "r05"
      ]
    ],
    [
      "branching-message-trace",
      "subtype_of",
      "execution-trace",
      "description",
      [
        "r06",
        "s03"
      ]
    ],
    [
      "renderers",
      "enforces",
      "token-prefix-continuity",
      "description",
      [
        "r06",
        "s03",
        "s08"
      ],
      {
        "condition": "Continuing the same interaction; material at tool-response or truncation boundaries."
      }
    ],
    [
      "token-prefix-continuity",
      "requires",
      "sampled-token-ids",
      "description",
      [
        "r06",
        "s03"
      ]
    ],
    [
      "prime-rl",
      "implements",
      "async-rl-loop",
      "description",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "async-rl-loop",
      "has_step",
      "async-generate-rollout",
      "description",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "async-rl-loop",
      "has_step",
      "async-collect-rollouts",
      "description",
      [
        "r07"
      ]
    ],
    [
      "async-rl-loop",
      "has_step",
      "async-update-weights",
      "description",
      [
        "r07"
      ]
    ],
    [
      "async-generate-rollout",
      "invokes",
      "inference-serving",
      "description",
      [
        "r07"
      ]
    ],
    [
      "async-collect-rollouts",
      "invokes",
      "rollout-orchestration",
      "description",
      [
        "r07"
      ]
    ],
    [
      "async-collect-rollouts",
      "precedes",
      "async-update-weights",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "async-rl-loop",
        "condition": "For an individual training batch; other generation can run concurrently."
      }
    ],
    [
      "async-update-weights",
      "invokes",
      "model-weight-update",
      "description",
      [
        "r07"
      ]
    ],
    [
      "async-generate-rollout",
      "records",
      "weight-version",
      "recommendation",
      [
        "s04"
      ],
      {
        "purpose": "Quantify data age alongside throughput."
      }
    ],
    [
      "async-rl-loop",
      "has_constraint",
      "weight-version",
      "description",
      [
        "r07",
        "s04"
      ],
      {
        "tradeoff": "Some attempts were generated with earlier weights; accepting them reduces waiting on slow attempts."
      }
    ],
    [
      "prime-rl",
      "uses",
      "training-algorithm",
      "description",
      [
        "r08",
        "s05"
      ],
      {
        "selection_scope": "Algorithms can differ by environment."
      }
    ],
    [
      "prime-rl",
      "uses",
      "training-loss",
      "description",
      [
        "r08",
        "s05"
      ],
      {
        "separation": "Loss applies the learning signal provided by rollout preparation."
      }
    ],
    [
      "supervised-fine-tuning",
      "uses",
      "reference-token-likelihood",
      "definition",
      [
        "s06"
      ],
      {
        "sequence_source": "Teacher or existing demonstrations"
      }
    ],
    [
      "on-policy-distillation",
      "uses",
      "teacher-referenced-token-score",
      "definition",
      [
        "r08",
        "s06"
      ],
      {
        "sequence_source": "Student"
      }
    ],
    [
      "on-policy-distillation",
      "subtype_of",
      "distillation",
      "definition",
      [
        "r08",
        "s06"
      ]
    ],
    [
      "reinforcement-learning",
      "uses",
      "reward-derived-advantage",
      "definition",
      [
        "r08",
        "s06"
      ],
      {
        "sequence_source": "Current or recent policy"
      }
    ],
    [
      "reward-derived-advantage",
      "consumes",
      "training-reward",
      "definition",
      [
        "r08",
        "s06"
      ]
    ],
    [
      "prime-intellect-lab",
      "exposes",
      "lifecycle-model-post-training",
      "description",
      [
        "r08",
        "s09"
      ],
      {
        "scope": "Hosted workflow shown at workshop date."
      }
    ],
    [
      "glm-5-rental-estimate",
      "uses",
      "glm-5",
      "reported",
      [
        "r07",
        "s07",
        "s09"
      ]
    ],
    [
      "glm-5-rental-estimate",
      "reported_by",
      "will-brown",
      "reported",
      [
        "r02",
        "r07"
      ]
    ],
    [
      "held-out-evaluation",
      "evaluates",
      "agent-harness",
      "recommendation",
      [
        "s02",
        "s08"
      ],
      {
        "control": "Keep tasks and scoring fixed; vary one component at a time."
      }
    ],
    [
      "rollout-inspection",
      "validates",
      "token-prefix-continuity",
      "recommendation",
      [
        "s03",
        "s08"
      ]
    ],
    [
      "glm-5-rental-estimate",
      "has_value",
      {
        "value": 50000,
        "unit": "USD",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "s07",
        "s09"
      ],
      {
        "approximate": true,
        "run": "1,000 steps on 28 nodes over roughly three days at rented compute prices"
      }
    ],
    [
      "glm-5-rental-estimate",
      "has_value",
      {
        "value": 1000,
        "unit": "model update steps",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "condition": "Setup for the rental-cost estimate",
        "nodes": 28,
        "elapsed_days": 3,
        "elapsed_approximate": true
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Source references or classification retained in the note."
    ],
    "r03": [
      "metadata",
      "Source references or classification retained in the note."
    ],
    "s15": [
      "metadata",
      "Source references or classification retained in the note."
    ],
    "s10": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s11": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s12": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s13": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s14": [
      "navigation",
      "Topical entry point or separately indexed source."
    ]
  },
  "raw_sha256": "75000d48bd80ab195c5763833103a20bfc21d2b1cf11cb1d763d57ce31c4b620",
  "summary_sha256": "e1dcbc3303112c72c4f2cacda989b950437d03abedb1bea22a458317e4baf0a5"
}
-->
