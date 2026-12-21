---
type: kg-source
kg_id: brown-rl-environments-scale-2025
document_key: "youtube:_IzZWeuTx7I"
raw_sha256: ad8190941a88585c7ee75854b20cd679118151086c78b16608e4f4b9cd272100
summary_sha256: b7663571ff9fb7ce0c77918b8fc47455dcb8d7b7aeed8cbaf27c2e07c80ad759
source_kind: talk
tags: ["kg/source", "source/talk", "topic/rl-environments", "topic/reinforcement-learning", "topic/evaluation"]
source_url: "https://www.youtube.com/watch?v=_IzZWeuTx7I"
published: "2025-12-09"
---
# RL Environments at Scale

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Raw note]] · [[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Structured note]]

[Published source](https://www.youtube.com/watch?v=_IzZWeuTx7I)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-74bd324e690c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/scored-environment-task|Scored environment task]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-e85432db2e87
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/task-verifier|Task verifier]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-394a422ea191
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-training-example|Synthetic training example]] · description · selection = Successful attempts for downstream learning. · [[#Evidence r04|r04]] ^a-d38f87cabd24
- [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-training-example|Synthetic training example]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[#Evidence r04|r04]] ^a-e4f2c8b4de85
- [[AI Engineer - Knowledge Graph/Graph/Entities/synthetic-training-example|Synthetic training example]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/distillation|Distillation]] · description · [[#Evidence r04|r04]] ^a-a3880504f124
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · [[#Evidence r04|r04]] ^a-92f0fc2549e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers|Verifiers]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] · description · mechanism = Reusable environment classes and packaging. · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-09a8974b9d97
- [[AI Engineer - Knowledge Graph/Graph/Entities/environments-hub|Environments Hub]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] · description · [[#Evidence r05|r05]] ^a-33d6f829c4dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/scored-environment-task|Scored environment task]] · recommendation · version scope = Version tasks, tools, and rubric together. · [[#Evidence r05|r05]] [[#Evidence s06|s06]] ^a-c854a54416a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/environment-package|Reusable environment package]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] · recommendation · scope = Reuse setup to measure model or prompt changes. · [[#Evidence r05|r05]] [[#Evidence s01|s01]] [[#Evidence s06|s06]] ^a-c3d87cb26038
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl-configuration|Prime RL training configuration]] · description · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-48454627ee6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl-configuration|Prime RL training configuration]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/inference-serving|Inference serving]] · description · [[#Evidence s04|s04]] ^a-269dd99b9699
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl-configuration|Prime RL training configuration]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-orchestration|Rollout orchestration]] · description · [[#Evidence s04|s04]] ^a-71195d446724
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl-configuration|Prime RL training configuration]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/model-weight-update|Model-weight update]] · description · [[#Evidence s04|s04]] ^a-a7d0113d3506
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-environment|WikiSearch environment]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[#Evidence r06|r06]] ^a-1b1ec7eecd6f
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-environment|WikiSearch environment]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/tool-call-count|Tool-call count]] · description · reward weight = 0 · purpose = Diagnostic measurement independent of optimization reward. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] [[#Evidence s06|s06]] ^a-74c0b4f44a83
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-environment|WikiSearch environment]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-42263a83556f
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · reported · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-f970cc86c437
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-4-1|GPT-4.1]] · reported · comparison scope = Speaker comparison on WikiSearch only; scoring and matched inference controls unspecified. · [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-4bb80ce2f94a
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-5-mini|GPT-5 mini]] · reported · comparison scope = Speaker comparison on WikiSearch only; scoring and matched inference controls unspecified. · [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-8aa88e9ef297
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **has value** 55 % · reported · model = [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · stage = Before RL · approximate = True · limit = Evaluation split, judge and matched inference budgets unspecified. · [[#Evidence r06|r06]] [[#Evidence s05|s05]] [[#Evidence s07|s07]] ^a-941645d7e688
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **has value** 89 % · reported · model = [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · stage = After RL · [[#Evidence r06|r06]] [[#Evidence s05|s05]] ^a-3b516d9a2061
- [[AI Engineer - Knowledge Graph/Graph/Entities/wikisearch-experiment|Qwen3-4B WikiSearch comparison]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/will-brown|Will Brown]] · reported · [[#Evidence r02|r02]] [[#Evidence r06|r06]] ^a-76c0991c0ede
- [[AI Engineer - Knowledge Graph/Graph/Entities/intellect-3|INTELLECT-3]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] · reported · scope = Training project, including SFT and RL · [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-54b55beb5fbf
- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-intellect|Prime Intellect]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/intellect-3|INTELLECT-3]] · reported · object scope = Release and training details. · [[#Evidence r07|r07]] ^a-1688d9883159

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Publication, citations, or category retained in the source note.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-76c0991c0ede|a-76c0991c0ede]]
- r03 · Raw 5–5 · Opening · metadata · Publication, citations, or category retained in the source note.
- r04 · Raw 9–9 · 1. Reuse the environment across evaluation and training · [[#Evidence r04|evidence]] for [[#^a-74bd324e690c|a-74bd324e690c]] [[#^a-e85432db2e87|a-e85432db2e87]] [[#^a-394a422ea191|a-394a422ea191]] [[#^a-d38f87cabd24|a-d38f87cabd24]] [[#^a-e4f2c8b4de85|a-e4f2c8b4de85]] [[#^a-a3880504f124|a-a3880504f124]] [[#^a-92f0fc2549e1|a-92f0fc2549e1]]
- r05 · Raw 13–13 · 2. Package experiments so others can run them · [[#Evidence r05|evidence]] for [[#^a-09a8974b9d97|a-09a8974b9d97]] [[#^a-33d6f829c4dd|a-33d6f829c4dd]] [[#^a-c854a54416a4|a-c854a54416a4]] [[#^a-c3d87cb26038|a-c3d87cb26038]]
- r06 · Raw 17–17 · 3. WikiSearch provides a concrete example · [[#Evidence r06|evidence]] for [[#^a-48454627ee6d|a-48454627ee6d]] [[#^a-1b1ec7eecd6f|a-1b1ec7eecd6f]] [[#^a-74c0b4f44a83|a-74c0b4f44a83]] [[#^a-42263a83556f|a-42263a83556f]] [[#^a-f970cc86c437|a-f970cc86c437]] [[#^a-941645d7e688|a-941645d7e688]] [[#^a-3b516d9a2061|a-3b516d9a2061]] [[#^a-76c0991c0ede|a-76c0991c0ede]]
- r07 · Raw 21–21 · 4. Test the same stack at larger scale · [[#Evidence r07|evidence]] for [[#^a-54b55beb5fbf|a-54b55beb5fbf]] [[#^a-1688d9883159|a-1688d9883159]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-74bd324e690c|a-74bd324e690c]] [[#^a-c3d87cb26038|a-c3d87cb26038]]
- s02 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-74bd324e690c|a-74bd324e690c]] [[#^a-e85432db2e87|a-e85432db2e87]] [[#^a-394a422ea191|a-394a422ea191]] [[#^a-09a8974b9d97|a-09a8974b9d97]]
- s03 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-74c0b4f44a83|a-74c0b4f44a83]]
- s04 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-48454627ee6d|a-48454627ee6d]] [[#^a-269dd99b9699|a-269dd99b9699]] [[#^a-71195d446724|a-71195d446724]] [[#^a-a7d0113d3506|a-a7d0113d3506]]
- s05 · Structured 31–31 · Evidence and examples · [[#Evidence s05|evidence]] for [[#^a-42263a83556f|a-42263a83556f]] [[#^a-f970cc86c437|a-f970cc86c437]] [[#^a-4bb80ce2f94a|a-4bb80ce2f94a]] [[#^a-8aa88e9ef297|a-8aa88e9ef297]] [[#^a-941645d7e688|a-941645d7e688]] [[#^a-3b516d9a2061|a-3b516d9a2061]] [[#^a-54b55beb5fbf|a-54b55beb5fbf]]
- s06 · Structured 35–35 · Practical implications · [[#Evidence s06|evidence]] for [[#^a-c854a54416a4|a-c854a54416a4]] [[#^a-c3d87cb26038|a-c3d87cb26038]] [[#^a-74c0b4f44a83|a-74c0b4f44a83]]
- s07 · Structured 39–39 · Evidence limits · [[#Evidence s07|evidence]] for [[#^a-4bb80ce2f94a|a-4bb80ce2f94a]] [[#^a-8aa88e9ef297|a-8aa88e9ef297]] [[#^a-941645d7e688|a-941645d7e688]]
- s08 · Structured 43–43 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s09 · Structured 44–44 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s10 · Structured 45–45 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s11 · Structured 46–46 · Knowledge graph · navigation · Existing topical or source cross-reference.
- s12 · Structured 50–50 · Source · metadata · Publication, citations, or category retained in the source note.

### Evidence r02

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Opening · lines 3–3

> **Source** — [RL Environments at Scale](https://www.youtube.com/watch?v=_IzZWeuTx7I), presented by Will Brown (Prime Intellect) at AI Engineer Code 2025. AI Engineer published the recording on 2025-12-09 (18m 30s).

### Evidence r04

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · 1. Reuse the environment across evaluation and training · lines 9–9

> Brown defines an environment by what the agent can do through its harness, the tasks it receives, and how its attempts are scored. Run it to compare models or prompts, collect successful attempts for supervised fine-tuning or distillation, or use scores as reinforcement learning rewards. [04:23](https://youtu.be/_IzZWeuTx7I?t=263)

### Evidence r05

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · 2. Package experiments so others can run them · lines 13–13

> Brown’s main scaling question is how more engineers can participate in model research. Verifiers supplies reusable environment classes, and the Environments Hub lets contributors publish installable tasks. A team can start with a narrow evaluation and reuse the package when it is ready to train. [08:04](https://youtu.be/_IzZWeuTx7I?t=484) · [Verifiers documentation](https://docs.primeintellect.ai/verifiers/environments)

### Evidence r06

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · 3. WikiSearch provides a concrete example · lines 17–17

> WikiSearch asks an agent to answer questions with Wikipedia tools. Its rubric can record tool-call counts without weighting them in the training reward. Brown reports Qwen3-4B moving from about 55% to 89% after reinforcement learning on this task. Prime RL keeps training configuration separate from the environment definition. [11:14](https://youtu.be/_IzZWeuTx7I?t=674) · [12:43](https://youtu.be/_IzZWeuTx7I?t=763)

### Evidence r07

[[AI Engineer - Raw/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · 4. Test the same stack at larger scale · lines 21–21

> Brown describes INTELLECT-3 as a larger test of Prime RL across supervised fine-tuning and reinforcement learning. Prime Intellect later published the training details. [14:14](https://youtu.be/_IzZWeuTx7I?t=854) · [INTELLECT-3 release](https://www.primeintellect.ai/blog/intellect-3)

### Evidence s01

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Overview · lines 21–21

> Brown presents the environment as a reusable interface between an agent and an experiment. Packaging the interaction and scoring together lets product engineers start with evaluation and carry the same task into model post-training.

### Evidence s02

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 25–25

> - **Harness, tasks, and rubric.** The harness defines tools and interactions, tasks define the work, and the rubric evaluates each attempt. Verifiers packages these pieces so an environment can be shared and run again.

### Evidence s03

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Diagnostics and reward.** A rubric can log measurements with zero reward weight. In WikiSearch, this lets engineers measure how often the agent calls search tools without rewarding it for making more calls.

### Evidence s04

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Training configuration.** Prime RL runs the environment with independently configured inference, rollout orchestration, and model updates. [WikiSearch example](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/examples/basic/wiki-search/README.md)

### Evidence s05

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Evidence and examples · lines 31–31

> Brown reports a rise from about 55% to 89% on WikiSearch after post-training Qwen3-4B. He compares the resulting score to GPT-4.1 and GPT-5 mini on that task. The larger INTELLECT-3 project exercised the same training stack. [12:43](https://youtu.be/_IzZWeuTx7I?t=763) · [INTELLECT-3 release](https://www.primeintellect.ai/blog/intellect-3)

### Evidence s06

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Practical implications · lines 35–35

> Version the tasks, tools, and rubric together so a prompt or model change can be measured against the same setup. Choose which observations should affect the reward and keep diagnostic measures available when inspecting rollouts.

### Evidence s07

[[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Source note]] · Evidence limits · lines 39–39

> The WikiSearch comparison is task-specific. The talk leaves the evaluation split, judge, and inference-budget controls unspecified. [AI Engineer transcript](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale)

<!-- kg-data
{
  "id": "brown-rl-environments-scale-2025",
  "raw": "RL Environments at Scale — Will Brown, Prime Intellect.md",
  "title": "RL Environments at Scale",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=_IzZWeuTx7I",
  "published": "2025-12-09",
  "entities": {
    "will-brown": [
      "Will Brown",
      "person",
      "Prime Intellect speaker on agent environments and post-training systems."
    ],
    "prime-intellect": [
      "Prime Intellect",
      "organization",
      "Organization maintaining Verifiers, Environments Hub, and Prime RL."
    ],
    "environment-package": [
      "Reusable environment package",
      "artifact",
      "Versioned task, harness, and scoring components packaged for reuse."
    ],
    "environments-hub": [
      "Environments Hub",
      "system",
      "Package and contribution hub for installable environments."
    ],
    "prime-rl": [
      "Prime RL",
      "implementation",
      "Prime Intellect's training stack for evaluating and post-training model policies."
    ],
    "prime-rl-configuration": [
      "Prime RL training configuration",
      "artifact",
      "Configuration coordinating runtime inference, rollouts, and model updates."
    ],
    "rollout-orchestration": [
      "Rollout orchestration",
      "activity",
      "Coordinate inference and environment execution to collect attempts."
    ],
    "inference-serving": [
      "Inference serving",
      "process",
      "Run a model to produce outputs or next actions during requests."
    ],
    "model-weight-update": [
      "Model-weight update",
      "activity",
      "Modify model parameters using a training objective."
    ],
    "synthetic-training-example": [
      "Synthetic training example",
      "artifact",
      "A generated example that can be used as input to later model adaptation."
    ],
    "on-policy-distillation": [
      "On-policy distillation",
      "method",
      "A student samples its own trajectories and is trained using reference signals from a teacher."
    ],
    "wikisearch-environment": [
      "WikiSearch environment",
      "environment",
      "Environment asking an agent to answer questions with Wikipedia search tools."
    ],
    "tool-call-count": [
      "Tool-call count",
      "metric",
      "Number of tool invocations over a specified attempt or run."
    ],
    "wikisearch-experiment": [
      "Qwen3-4B WikiSearch comparison",
      "experiment",
      "Brown's reported before-and-after RL evaluation on WikiSearch."
    ],
    "qwen3-4b": [
      "Qwen3-4B",
      "model",
      "Qwen3 family checkpoint of approximately four billion parameters."
    ],
    "gpt-4-1": [
      "GPT-4.1",
      "model",
      "The OpenAI model named GPT-4.1."
    ],
    "intellect-3": [
      "INTELLECT-3",
      "model",
      "Prime Intellect model whose training exercised Prime RL at larger scale."
    ],
    "training-reward": [
      "Training reward",
      "result",
      "Scalar task or behavior signal used to guide reinforcement learning."
    ],
    "distillation": [
      "Distillation",
      "method",
      "Transfer behavior from a reference model or reference outputs to another model."
    ]
  },
  "claims": [
    [
      "rl-environment",
      "has_part",
      "agent-harness",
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
      "scored-environment-task",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "rl-environment",
      "has_part",
      "task-verifier",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "rl-environment",
      "produces",
      "synthetic-training-example",
      "description",
      [
        "r04"
      ],
      {
        "selection": "Successful attempts for downstream learning."
      }
    ],
    [
      "synthetic-training-example",
      "supports",
      "supervised-fine-tuning",
      "description",
      [
        "r04"
      ]
    ],
    [
      "synthetic-training-example",
      "supports",
      "distillation",
      "description",
      [
        "r04"
      ]
    ],
    [
      "rollout-score",
      "supports",
      "training-reward",
      "description",
      [
        "r04"
      ]
    ],
    [
      "verifiers",
      "produces",
      "environment-package",
      "description",
      [
        "r05",
        "s02"
      ],
      {
        "mechanism": "Reusable environment classes and packaging."
      }
    ],
    [
      "environments-hub",
      "exposes",
      "environment-package",
      "description",
      [
        "r05"
      ]
    ],
    [
      "environment-package",
      "contains",
      "scored-environment-task",
      "recommendation",
      [
        "r05",
        "s06"
      ],
      {
        "version_scope": "Version tasks, tools, and rubric together."
      }
    ],
    [
      "environment-package",
      "supports",
      "held-out-evaluation",
      "recommendation",
      [
        "r05",
        "s01",
        "s06"
      ],
      {
        "scope": "Reuse setup to measure model or prompt changes."
      }
    ],
    [
      "prime-rl",
      "uses",
      "prime-rl-configuration",
      "description",
      [
        "r06",
        "s04"
      ]
    ],
    [
      "prime-rl-configuration",
      "contains",
      "inference-serving",
      "description",
      [
        "s04"
      ]
    ],
    [
      "prime-rl-configuration",
      "contains",
      "rollout-orchestration",
      "description",
      [
        "s04"
      ]
    ],
    [
      "prime-rl-configuration",
      "contains",
      "model-weight-update",
      "description",
      [
        "s04"
      ]
    ],
    [
      "wikisearch-environment",
      "instance_of",
      "rl-environment",
      "description",
      [
        "r06"
      ]
    ],
    [
      "wikisearch-environment",
      "records",
      "tool-call-count",
      "description",
      [
        "r06",
        "s03",
        "s06"
      ],
      {
        "reward_weight": 0,
        "purpose": "Diagnostic measurement independent of optimization reward."
      }
    ],
    [
      "wikisearch-experiment",
      "uses",
      "wikisearch-environment",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "wikisearch-experiment",
      "uses",
      "qwen3-4b",
      "reported",
      [
        "r06",
        "s05"
      ]
    ],
    [
      "wikisearch-experiment",
      "compares",
      "gpt-4-1",
      "reported",
      [
        "s05",
        "s07"
      ],
      {
        "comparison_scope": "Speaker comparison on WikiSearch only; scoring and matched inference controls unspecified."
      }
    ],
    [
      "wikisearch-experiment",
      "compares",
      "gpt-5-mini",
      "reported",
      [
        "s05",
        "s07"
      ],
      {
        "comparison_scope": "Speaker comparison on WikiSearch only; scoring and matched inference controls unspecified."
      }
    ],
    [
      "wikisearch-experiment",
      "has_value",
      {
        "value": 55,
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
        "model": "qwen3-4b",
        "stage": "Before RL",
        "approximate": true,
        "limit": "Evaluation split, judge and matched inference budgets unspecified."
      }
    ],
    [
      "wikisearch-experiment",
      "has_value",
      {
        "value": 89,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r06",
        "s05"
      ],
      {
        "model": "qwen3-4b",
        "stage": "After RL"
      }
    ],
    [
      "wikisearch-experiment",
      "reported_by",
      "will-brown",
      "reported",
      [
        "r02",
        "r06"
      ]
    ],
    [
      "intellect-3",
      "uses",
      "prime-rl",
      "reported",
      [
        "r07",
        "s05"
      ],
      {
        "scope": "Training project, including SFT and RL"
      }
    ],
    [
      "prime-intellect",
      "publishes",
      "intellect-3",
      "reported",
      [
        "r07"
      ],
      {
        "object_scope": "Release and training details."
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
  "raw_sha256": "ad8190941a88585c7ee75854b20cd679118151086c78b16608e4f4b9cd272100",
  "summary_sha256": "b7663571ff9fb7ce0c77918b8fc47455dcb8d7b7aeed8cbaf27c2e07c80ad759"
}
-->
