**Category** — AI Engineering

**Source** — [RL Environments at Scale](https://www.youtube.com/watch?v=_IzZWeuTx7I), presented by Will Brown (Prime Intellect) at AI Engineer Code 2025. AI Engineer published the recording on 2025-12-09 (18m 30s).

**Extraction basis** — [AI Engineer’s talk page and transcript](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale), [Prime Intellect’s Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments), and the [companion WikiSearch example](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/examples/basic/wiki-search/README.md).

### 1. Reuse the environment across evaluation and training

Brown defines an environment by what the agent can do through its harness, the tasks it receives, and how its attempts are scored. Run it to compare models or prompts, collect successful attempts for supervised fine-tuning or distillation, or use scores as reinforcement learning rewards. [04:23](https://youtu.be/_IzZWeuTx7I?t=263)

### 2. Package experiments so others can run them

Brown’s main scaling question is how more engineers can participate in model research. Verifiers supplies reusable environment classes, and the Environments Hub lets contributors publish installable tasks. A team can start with a narrow evaluation and reuse the package when it is ready to train. [08:04](https://youtu.be/_IzZWeuTx7I?t=484) · [Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments)

### 3. WikiSearch provides a concrete example

WikiSearch asks an agent to answer questions with Wikipedia tools. Its rubric can record tool-call counts without weighting them in the training reward. Brown reports Qwen3-4B moving from about 55% to 89% after reinforcement learning on this task. Prime RL keeps training configuration separate from the environment definition. [11:14](https://youtu.be/_IzZWeuTx7I?t=674) · [12:43](https://youtu.be/_IzZWeuTx7I?t=763)

### 4. Test the same stack at larger scale

Brown describes INTELLECT-3 as a larger test of Prime RL across supervised fine-tuning and reinforcement learning. Prime Intellect later published the training details. [14:14](https://youtu.be/_IzZWeuTx7I?t=854) · [INTELLECT-3 release](https://www.primeintellect.ai/blog/intellect-3)
