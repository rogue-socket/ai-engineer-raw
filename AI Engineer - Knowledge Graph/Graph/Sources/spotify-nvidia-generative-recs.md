---
type: kg-source
kg_id: spotify-nvidia-generative-recs
document_key: "engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm"
raw_sha256: 3bc4c2f601c2d29071466be90732acbec91305403f1ffe11cb307df75e95a568
summary_sha256: c579f69ba1956f5869627b0a31b4296e792db1eb7ab5c9b74f83c066c9df20cf
source_kind: article
tags: ["kg/source", "source/article", "topic/search-recommendations", "topic/model-serving", "topic/infrastructure"]
source_url: "https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm"
published: "2026-10-16"
---
# Advancing Generative Recommendation Inference

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Raw note]] · [[AI Engineer - Structured/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Structured note]]

[Published source](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify|Spotify]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-79cf0ba82ea4
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-personalized-lm|Spotify Large Personalized Language Model]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · [[#Evidence r03|r03]] [[#Evidence r14|r14]] [[#Evidence s01|s01]] ^a-78a25a401656
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-5f1ccb0a1a8f
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-personalized-lm|Spotify Large Personalized Language Model]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-6e3b86ebb208
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vllm|vLLM]] · reported · scope = Initial engine for Spotify podcast beam generation from January 2026. · [[#Evidence r04|r04]] [[#Evidence r07|r07]] ^a-61f42e8775f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/host-orchestrated-beam-cost|Host-side beam scheduling overhead]] · reported · [[#Evidence r04|r04]] ^a-c12a21fb4b0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/sglang|SGLang]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-item-candidate-masking|Multi-item candidate masking]] · reported · contribution = LinkedIn engineering contributed masking support. · [[#Evidence r05|r05]] ^a-5bf6c3aee428
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-item-candidate-masking|Multi-item candidate masking]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/candidate-log-probability-scoring|Candidate log-probability scoring]] · definition · request behavior = One request for multiple candidates. · compute scaling = Work remains linear in candidate count. · [[#Evidence r05|r05]] [[#Evidence r11|r11]] ^a-974662490ffc
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-personalized-lm|Spotify Large Personalized Language Model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-text-personalization|Text-history personalization]] · reported · scope = Sparingly, such as short recent activity. · [[#Evidence r06|r06]] ^a-44eb2fc0f5ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/user-history-semantic-token|User-history semantic token personalization]] · reported · scope = Exploration from PLUM. Promising and needs more work for production. · [[#Evidence r06|r06]] ^a-0bb860db7309
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · basis = Spotify Research Embedding to Prefix. · [[#Evidence r06|r06]] [[#Evidence r09|r09]] ^a-357506dcb737
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-project-embedding|Project a user embedding]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-user-embedding|Spotify user embedding]] · description · [[#Evidence r06|r06]] ^a-312a39ae8a29
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · [[#Evidence r06|r06]] ^a-b068dc608a6f
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/beam-search|Beam search]] · description · [[#Evidence r04|r04]] ^a-594b3e61fa7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · description · [[#Evidence r04|r04]] ^a-b3da2b9a547b
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-resolve-catalog-id|Resolve generated catalog identifier]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · description · [[#Evidence r04|r04]] ^a-496fb5da844b
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/beam-search|Beam search]] · description · [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-48af8ca9b257
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/candidate-log-probability-scoring|Candidate log-probability scoring]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r14|r14]] ^a-6dc3a78e9ffa
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · reported · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r14|r14]] ^a-f130fbbac573
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-multiple-beams|TensorRT LLM multiple beam sequences]] · reported · release = v1.2.0rc3 · [[#Evidence r08|r08]] ^a-8ab792ef336b
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-out-of-tree-models|TensorRT LLM external model support]] · reported · release = v1.2.0rc4 · [[#Evidence r08|r08]] ^a-b887826016b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-embedding-input|TensorRT LLM multimodal embedding input]] · reported · release = v1.3.0rc0 · [[#Evidence r08|r08]] ^a-9b1253dae103
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-score-api|TensorRT LLM multi-item score API]] · reported · release = v1.3.0rc20 · [[#Evidence r08|r08]] ^a-6b0dc93b8836
- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-pytorch-sampler|TensorRT LLM PyTorch sampler]] · description · [[#Evidence r09|r09]] ^a-d15cfaedb7a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-pytorch-sampler|TensorRT LLM PyTorch sampler]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/host-orchestrated-beam-cost|Host-side beam scheduling overhead]] · reported · mechanism = Beam logic in the sampler and scheduling overlap favor GPU utilization. · [[#Evidence r09|r09]] ^a-28aac0841785
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-qwen3-serving-plugin|Spotify Qwen3 TensorRT LLM plugin]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-out-of-tree-models|TensorRT LLM external model support]] · description · [[#Evidence r09|r09]] ^a-e54e7ef0bd6e
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-qwen3-serving-plugin|Spotify Qwen3 TensorRT LLM plugin]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-embedding-input|TensorRT LLM multimodal embedding input]] · description · [[#Evidence r09|r09]] ^a-20d79f53a600
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-qwen3-serving-plugin|Spotify Qwen3 TensorRT LLM plugin]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · [[#Evidence r09|r09]] ^a-a89091402196
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] · reported · [[#Evidence r10|r10]] ^a-645a9c1b624b
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-1-7b|Qwen3 1.7B]] · reported · [[#Evidence r10|r10]] ^a-0cf77d00e448
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/inference-cost|Inference cost]] · reported · [[#Evidence r10|r10]] ^a-ad86071d3f76
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify|Spotify]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/inference-cost|Inference cost]] · proposal · scope = Identifies quantization and Blackwell-specific methods as future work. · [[#Evidence r12|r12]] ^a-9100238d0f6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/ivo-senese|Ivo Senese]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-5e7a27ab5b68
- [[AI Engineer - Knowledge Graph/Graph/Entities/reid-wilbur|Reid Wilbur]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-51cc050a13c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/mark-vanmiddlesworth|Mark VanMiddlesworth]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-e3299560efba
- [[AI Engineer - Knowledge Graph/Graph/Entities/guy-stone|Guy Stone]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-e16f4d94710e
- [[AI Engineer - Knowledge Graph/Graph/Entities/marek-pikulski|Marek Pikulski]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-f7714fda2695
- [[AI Engineer - Knowledge Graph/Graph/Entities/stefan-niebler|Stefan Niebler]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-85f32c828600
- [[AI Engineer - Knowledge Graph/Graph/Entities/alexander-young|Alexander Young]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-inference-article|Advancing Generative Recommendation Inference]] · reported · [[#Evidence r02|r02]] ^a-4fd4922e0611
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-project-embedding|Project a user embedding]] · description · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-2d03e7b30363
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] · description · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-a1942df52c4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] · description · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-b815ddf893bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-resolve-catalog-id|Resolve generated catalog identifier]] · description · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-a0b91d9780ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-project-embedding|Project a user embedding]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[#Evidence r06|r06]] ^a-257791cc5aa3
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-25dcc6b85b0d
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-resolve-catalog-id|Resolve generated catalog identifier]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[#Evidence r04|r04]] ^a-03e8e4d3b27b
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **has value** 54 percent cost reduction · reported · metric = inference cost · scope = Spotify-reported measurements on Qwen3 1.7B after TensorRT LLM feature-parity work. · workload = Beam search · comparison = up to · [[#Evidence r10|r10]] ^a-3971dbc2cb30
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **has value** 7 percent cost reduction · reported · metric = inference cost · scope = Spotify-reported measurements on Qwen3 1.7B after TensorRT LLM feature-parity work. · workload = Candidate scoring · comparison = up to · [[#Evidence r10|r10]] ^a-b6c03cc811b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify|Spotify]] **collaborates with** [[AI Engineer - Knowledge Graph/Graph/Entities/nvidia|NVIDIA]] · reported · [[#Evidence r02|r02]] [[#Evidence r07|r07]] ^a-715159f472d6

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-79cf0ba82ea4|a-79cf0ba82ea4]] [[#^a-5e7a27ab5b68|a-5e7a27ab5b68]] [[#^a-51cc050a13c5|a-51cc050a13c5]] [[#^a-e3299560efba|a-e3299560efba]] [[#^a-e16f4d94710e|a-e16f4d94710e]] [[#^a-f7714fda2695|a-f7714fda2695]] [[#^a-85f32c828600|a-85f32c828600]] [[#^a-4fd4922e0611|a-4fd4922e0611]] [[#^a-715159f472d6|a-715159f472d6]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-78a25a401656|a-78a25a401656]] [[#^a-5f1ccb0a1a8f|a-5f1ccb0a1a8f]] [[#^a-6e3b86ebb208|a-6e3b86ebb208]]
- r04 · Raw 11–11 · 1. Spotify's Journey Into LLM-Powered Recommendations · [[#Evidence r04|evidence]] for [[#^a-5f1ccb0a1a8f|a-5f1ccb0a1a8f]] [[#^a-6e3b86ebb208|a-6e3b86ebb208]] [[#^a-61f42e8775f9|a-61f42e8775f9]] [[#^a-c12a21fb4b0c|a-c12a21fb4b0c]] [[#^a-594b3e61fa7f|a-594b3e61fa7f]] [[#^a-b3da2b9a547b|a-b3da2b9a547b]] [[#^a-496fb5da844b|a-496fb5da844b]] [[#^a-2d03e7b30363|a-2d03e7b30363]] [[#^a-a1942df52c4f|a-a1942df52c4f]] [[#^a-b815ddf893bc|a-b815ddf893bc]] [[#^a-a0b91d9780ce|a-a0b91d9780ce]] [[#^a-25dcc6b85b0d|a-25dcc6b85b0d]] [[#^a-03e8e4d3b27b|a-03e8e4d3b27b]]
- r05 · Raw 13–13 · 1. Spotify's Journey Into LLM-Powered Recommendations · [[#Evidence r05|evidence]] for [[#^a-5bf6c3aee428|a-5bf6c3aee428]] [[#^a-974662490ffc|a-974662490ffc]]
- r06 · Raw 15–15 · 1. Spotify's Journey Into LLM-Powered Recommendations · [[#Evidence r06|evidence]] for [[#^a-44eb2fc0f5ab|a-44eb2fc0f5ab]] [[#^a-0bb860db7309|a-0bb860db7309]] [[#^a-357506dcb737|a-357506dcb737]] [[#^a-312a39ae8a29|a-312a39ae8a29]] [[#^a-b068dc608a6f|a-b068dc608a6f]] [[#^a-2d03e7b30363|a-2d03e7b30363]] [[#^a-a1942df52c4f|a-a1942df52c4f]] [[#^a-b815ddf893bc|a-b815ddf893bc]] [[#^a-a0b91d9780ce|a-a0b91d9780ce]] [[#^a-257791cc5aa3|a-257791cc5aa3]] [[#^a-25dcc6b85b0d|a-25dcc6b85b0d]]
- r07 · Raw 20–20 · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · [[#Evidence r07|evidence]] for [[#^a-61f42e8775f9|a-61f42e8775f9]] [[#^a-48af8ca9b257|a-48af8ca9b257]] [[#^a-6dc3a78e9ffa|a-6dc3a78e9ffa]] [[#^a-f130fbbac573|a-f130fbbac573]] [[#^a-715159f472d6|a-715159f472d6]]
- r08 · Raw 22–22 · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · [[#Evidence r08|evidence]] for [[#^a-6dc3a78e9ffa|a-6dc3a78e9ffa]] [[#^a-f130fbbac573|a-f130fbbac573]] [[#^a-8ab792ef336b|a-8ab792ef336b]] [[#^a-b887826016b4|a-b887826016b4]] [[#^a-9b1253dae103|a-9b1253dae103]] [[#^a-6b0dc93b8836|a-6b0dc93b8836]]
- r09 · Raw 24–24 · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · [[#Evidence r09|evidence]] for [[#^a-357506dcb737|a-357506dcb737]] [[#^a-48af8ca9b257|a-48af8ca9b257]] [[#^a-f130fbbac573|a-f130fbbac573]] [[#^a-d15cfaedb7a1|a-d15cfaedb7a1]] [[#^a-28aac0841785|a-28aac0841785]] [[#^a-e54e7ef0bd6e|a-e54e7ef0bd6e]] [[#^a-20d79f53a600|a-20d79f53a600]] [[#^a-a89091402196|a-a89091402196]]
- r10 · Raw 29–29 · 3. Results: Up to 54% Cost Reduction · [[#Evidence r10|evidence]] for [[#^a-645a9c1b624b|a-645a9c1b624b]] [[#^a-0cf77d00e448|a-0cf77d00e448]] [[#^a-ad86071d3f76|a-ad86071d3f76]] [[#^a-3971dbc2cb30|a-3971dbc2cb30]] [[#^a-b6c03cc811b4|a-b6c03cc811b4]]
- r11 · Raw 31–31 · 3. Results: Up to 54% Cost Reduction · [[#Evidence r11|evidence]] for [[#^a-974662490ffc|a-974662490ffc]]
- r12 · Raw 36–36 · 4. The Road Ahead · [[#Evidence r12|evidence]] for [[#^a-9100238d0f6a|a-9100238d0f6a]]
- r13 · Raw 39–39 · 4. The Road Ahead · metadata · Vault classification and direct source link.
- r14 · Raw 41–41 · 4. The Road Ahead · [[#Evidence r14|evidence]] for [[#^a-78a25a401656|a-78a25a401656]] [[#^a-6dc3a78e9ffa|a-6dc3a78e9ffa]] [[#^a-f130fbbac573|a-f130fbbac573]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-78a25a401656|a-78a25a401656]]
- s02 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 25–25 · Knowledge graph · navigation · Section labels and topic links.
- s07 · Structured 26–26 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Advancing Generative Recommendation Inference: our collaboration with NVIDIA on TensorRT LLM** (`[https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)`), co-authored by **Spotify Engineering and NVIDIA Engineering** (Ivo Senese, Reid Wilbur, Mark VanMiddlesworth, Guy Stone, Marek Pikulski, Stefan Niebler, Alexander Young), published on **2026-10-16** on Spotify's engineering blog, focusing on LLM inference engineering, model serving architecture, and production cost optimization for generative recommendations.

### Evidence r03

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · High-Level Overview · lines 7–7

> Spotify has been moving podcast (and broader) recommendations from traditional multi-stage retrieval/ranking pipelines toward a **Large Personalized Language Model** that generates recommendations directly, using **semantic IDs** as the output vocabulary. This post covers the production engineering challenges of that shift — beam search, candidate scoring, and personalization — and a deep collaboration with NVIDIA to close feature gaps in **TensorRT LLM (TRT-LLM)** so Spotify could unify all three inference needs into a single engine, cutting beam-search costs by up to 54%.

### Evidence r04

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 1. Spotify's Journey Into LLM-Powered Recommendations · lines 11–11

> - **Beam search for candidate generation:** Since January 2026, Spotify's podcast recommendations use beam search over an LLM's output space to find high-probability token sequences — these sequences are semantic IDs that map back to catalog items. Their initial vLLM-based deployment had to use lower-tier accelerators because vLLM's beam search runs outside the core GPU engine, creating CPU-side bottlenecks and extra GPU work from recomputing partially filled KV blocks (*"Spotify's journey into LLM-powered recommendations"*).

### Evidence r05

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 1. Spotify's Journey Into LLM-Powered Recommendations · lines 13–13

> - **Candidate scoring via SGLang:** For ranking a fixed set of candidates by log-probability, a naive "fan-out" approach scores each candidate in a separate request. SGLang (with a contribution from LinkedIn's engineering team) offers an efficient candidate-masking technique that scores multiple candidates in a single request, which Spotify adopted (*"Spotify's journey into LLM-powered recommendations"*).

### Evidence r06

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 1. Spotify's Journey Into LLM-Powered Recommendations · lines 15–15

> - **Three personalization approaches tried:** (1) **Plain user text** — converting listening history to text in the prompt, which blows up prompt size/latency, so it's used sparingly for small cases like recent real-time streams; (2) **User semantic IDs** — extending model vocabulary with user-history tokens (per the PLUM paper), promising early results but needing more research before production; (3) **Soft tokens** — the most successful approach, projecting an existing user embedding into the LLM's embedding space as a single "soft token" inserted into the prompt before the first forward pass, using a method from Spotify Research's "Embedding to Prefix" white paper (*"Personalization"*).

### Evidence r07

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · lines 20–20

> - **The unification goal:** Beam search, candidate scoring, and soft-token personalization previously required three different inference setups (vLLM, SGLang, and a custom approach). TensorRT LLM offered superior hardware utilization for beam search but initially lacked a Score API (available via SGLang) and soft-token/multi-beam-sequence support (available via vLLM) (*"Partnering with NVIDIA: Building for Feature Parity"*).

### Evidence r08

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · lines 22–22

> - **Concrete engineering contributions landed in TRT-LLM:** support for returning multiple sequences in beam search (v1.2.0rc3); support for out-of-tree models in `trtllm-serve` (v1.2.0rc4); support for passing multi-modal embeddings via `image_embeds` (v1.3.0rc0); support for multi-item scoring via the Python API (v1.3.0rc20); plus general bug fixes and performance improvements (*"Partnering with NVIDIA: Building for Feature Parity"*).

### Evidence r09

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 2. Partnering With NVIDIA: Closing Feature Gaps in TensorRT LLM · lines 24–24

> - **Architectural changes that enabled this:** TRT-LLM implements beam search as part of the sampler (reducing host overhead) combined with overlap scheduling for GPU utilization, and replaced its C++-based sampler with a more flexible PyTorch-based design. Spotify used TRT-LLM's out-of-tree model support to build a customized Qwen3 extension plugin implementing their soft-token approach, passing user vectors via multi-modal request parameters (*"Partnering with NVIDIA: Building for Feature Parity"*).

### Evidence r10

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 3. Results: Up to 54% Cost Reduction · lines 29–29

> - **Measured cost savings on the 1.7B Qwen3 variant:** Up to **54% cost reduction** for beam-search workloads and up to **7% cost reduction** for scoring workloads, directly from the TRT-LLM feature-parity work (*"Partnering with NVIDIA: Building for Feature Parity"*).

### Evidence r11

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 3. Results: Up to 54% Cost Reduction · lines 31–31

> - **Why multi-item scoring matters architecturally:** It avoids the overhead of one request per candidate while keeping computational effort linear in the number of candidates — an important property as candidate sets grow (*"Partnering with NVIDIA: Building for Feature Parity"*).

### Evidence r12

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 4. The Road Ahead · lines 36–36

> - **Next optimization targets:** Quantization and NVIDIA Blackwell-specific techniques, aimed at supporting increasingly sophisticated personalization at scale while keeping latency and infrastructure cost under control (*"The Road Ahead"*).

### Evidence r14

[[AI Engineer - Raw/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · 4. The Road Ahead · lines 41–41

> This article directly covers Spotify and NVIDIA's joint engineering work closing feature gaps in TensorRT LLM — unifying beam search, candidate scoring, and soft-token personalization into a single inference engine for Spotify's generative recommendation models, cutting beam-search costs by up to 54%.

### Evidence s01

[[AI Engineer - Structured/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Source note]] · Overview · lines 14–14

> Spotify has been moving podcast (and broader) recommendations from traditional multi-stage retrieval/ranking pipelines toward a **Large Personalized Language Model** that generates recommendations directly, using **semantic IDs** as the output vocabulary. This post covers the production engineering challenges of that shift — beam search, candidate scoring, and personalization — and a deep collaboration with NVIDIA to close feature gaps in **TensorRT LLM (TRT-LLM)** so Spotify could unify all three inference needs into a single engine, cutting beam-search costs by up to 54%.

<!-- kg-data
{
  "id": "spotify-nvidia-generative-recs",
  "raw": "Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering.md",
  "title": "Advancing Generative Recommendation Inference",
  "source_kind": "article",
  "url": "https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm",
  "published": "2026-10-16",
  "entities": {
    "spotify": [
      "Spotify",
      "organization",
      "Music and podcast platform collaborating on recommendation inference."
    ],
    "nvidia": [
      "NVIDIA",
      "organization",
      "Accelerator and software supplier collaborating on TensorRT LLM."
    ],
    "spotify-inference-article": [
      "Advancing Generative Recommendation Inference",
      "artifact",
      "Engineering article documenting Spotify and NVIDIA feature-parity work."
    ],
    "generative-recommendation": [
      "Generative recommendation",
      "method",
      "A model generates candidate item identifiers or other recommendation artifacts in token space."
    ],
    "spotify-personalized-lm": [
      "Spotify Large Personalized Language Model",
      "model",
      "Model described for direct generation of recommendation candidates and personalized scores."
    ],
    "semantic-item-id": [
      "Semantic item identifier",
      "artifact",
      "Token-compatible code representing a catalog item or item semantics."
    ],
    "beam-search": [
      "Beam search",
      "method",
      "Keep multiple high-scoring partial sequences when decoding an output."
    ],
    "candidate-log-probability-scoring": [
      "Candidate log-probability scoring",
      "method",
      "Score specified candidates under the output distribution of a model."
    ],
    "multi-item-candidate-masking": [
      "Multi-item candidate masking",
      "method",
      "Score more than one fixed candidate in one request by restricting the candidate space."
    ],
    "sglang": [
      "SGLang",
      "implementation",
      "Inference engine Spotify used for multi-item candidate scoring."
    ],
    "tensorrt-llm": [
      "TensorRT LLM",
      "implementation",
      "NVIDIA serving engine receiving support for Spotify's beam search, scoring, and personalization."
    ],
    "soft-token-personalization": [
      "Soft-token personalization",
      "method",
      "Project a continuous user embedding into model input space and prepend it before the first forward pass."
    ],
    "prompt-text-personalization": [
      "Text-history personalization",
      "method",
      "Express a user's recent or historical activity as prompt text."
    ],
    "user-history-semantic-token": [
      "User-history semantic token personalization",
      "method",
      "Represent a user's history with vocabulary tokens."
    ],
    "spotify-user-embedding": [
      "Spotify user embedding",
      "artifact",
      "Existing continuous user vector projected into model space for personalization."
    ],
    "spotify-qwen3-serving-plugin": [
      "Spotify Qwen3 TensorRT LLM plugin",
      "implementation",
      "External Qwen3 extension accepts a user vector via multimodal parameters and implements soft tokens."
    ],
    "qwen3-1-7b": [
      "Qwen3 1.7B",
      "model",
      "Qwen3 size variant used for the reported Spotify cost comparison."
    ],
    "spotify-trtllm-cost-measurement": [
      "Spotify TensorRT LLM cost comparison",
      "experiment",
      "Cost comparison on Qwen3 1.7B with separate workload figures for candidate generation and scoring."
    ],
    "spotify-beam-workflow": [
      "Spotify personalized beam generation",
      "process",
      "Produce podcast catalog candidates from model-token beams conditioned on user context."
    ],
    "spotify-project-embedding": [
      "Project a user embedding",
      "step",
      "Construct a soft token in the model input space."
    ],
    "spotify-condition-forward-pass": [
      "Place soft token in model input",
      "step",
      "Pass the projected user representation before the forward pass."
    ],
    "spotify-decode-beams": [
      "Decode candidate token beams",
      "step",
      "Search high probability token sequences."
    ],
    "spotify-resolve-catalog-id": [
      "Resolve generated catalog identifier",
      "step",
      "Map the output token sequence to a catalog item."
    ],
    "trtllm-multiple-beams": [
      "TensorRT LLM multiple beam sequences",
      "implementation",
      "Return multiple sequences from beam generation."
    ],
    "trtllm-out-of-tree-models": [
      "TensorRT LLM external model support",
      "implementation",
      "Load out-of-tree models via trtllm-serve."
    ],
    "trtllm-embedding-input": [
      "TensorRT LLM multimodal embedding input",
      "implementation",
      "Pass embeddings through image_embeds."
    ],
    "trtllm-score-api": [
      "TensorRT LLM multi-item score API",
      "implementation",
      "Score multiple items through the Python interface."
    ],
    "trtllm-pytorch-sampler": [
      "TensorRT LLM PyTorch sampler",
      "implementation",
      "Sampler hosts GPU beam search with overlap scheduling."
    ],
    "host-orchestrated-beam-cost": [
      "Host-side beam scheduling overhead",
      "problem",
      "Host-side beam handling and recomputation of partially filled KV blocks can limit utilization."
    ],
    "inference-cost": [
      "Inference cost",
      "metric",
      "Infrastructure cost of a defined serving workload."
    ],
    "ivo-senese": [
      "Ivo Senese",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "reid-wilbur": [
      "Reid Wilbur",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "mark-vanmiddlesworth": [
      "Mark VanMiddlesworth",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "guy-stone": [
      "Guy Stone",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "marek-pikulski": [
      "Marek Pikulski",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "stefan-niebler": [
      "Stefan Niebler",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ],
    "alexander-young": [
      "Alexander Young",
      "person",
      "Listed co-author of Advancing Generative Recommendation Inference."
    ]
  },
  "claims": [
    [
      "spotify",
      "publishes",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "spotify-personalized-lm",
      "applies",
      "generative-recommendation",
      "description",
      [
        "r03",
        "r14",
        "s01"
      ]
    ],
    [
      "spotify-beam-workflow",
      "applies",
      "generative-recommendation",
      "description",
      [
        "r03",
        "r04"
      ]
    ],
    [
      "spotify-beam-workflow",
      "uses",
      "spotify-personalized-lm",
      "description",
      [
        "r03",
        "r04"
      ]
    ],
    [
      "spotify-beam-workflow",
      "uses",
      "vllm",
      "reported",
      [
        "r04",
        "r07"
      ],
      {
        "scope": "Initial engine for Spotify podcast beam generation from January 2026."
      }
    ],
    [
      "spotify-inference-article",
      "warns_about",
      "host-orchestrated-beam-cost",
      "reported",
      [
        "r04"
      ]
    ],
    [
      "sglang",
      "implements",
      "multi-item-candidate-masking",
      "reported",
      [
        "r05"
      ],
      {
        "contribution": "LinkedIn engineering contributed masking support."
      }
    ],
    [
      "multi-item-candidate-masking",
      "implements",
      "candidate-log-probability-scoring",
      "definition",
      [
        "r05",
        "r11"
      ],
      {
        "request_behavior": "One request for multiple candidates.",
        "compute_scaling": "Work remains linear in candidate count."
      }
    ],
    [
      "spotify-personalized-lm",
      "uses",
      "prompt-text-personalization",
      "reported",
      [
        "r06"
      ],
      {
        "scope": "Sparingly, such as short recent activity."
      }
    ],
    [
      "spotify-inference-article",
      "uses",
      "user-history-semantic-token",
      "reported",
      [
        "r06"
      ],
      {
        "scope": "Exploration from PLUM. Promising and needs more work for production."
      }
    ],
    [
      "spotify-beam-workflow",
      "uses",
      "soft-token-personalization",
      "description",
      [
        "r06",
        "r09"
      ],
      {
        "basis": "Spotify Research Embedding to Prefix."
      }
    ],
    [
      "spotify-project-embedding",
      "consumes",
      "spotify-user-embedding",
      "description",
      [
        "r06"
      ]
    ],
    [
      "spotify-condition-forward-pass",
      "applies",
      "soft-token-personalization",
      "description",
      [
        "r06"
      ]
    ],
    [
      "spotify-decode-beams",
      "applies",
      "beam-search",
      "description",
      [
        "r04"
      ]
    ],
    [
      "spotify-decode-beams",
      "produces",
      "semantic-item-id",
      "description",
      [
        "r04"
      ]
    ],
    [
      "spotify-resolve-catalog-id",
      "consumes",
      "semantic-item-id",
      "description",
      [
        "r04"
      ]
    ],
    [
      "tensorrt-llm",
      "implements",
      "beam-search",
      "description",
      [
        "r07",
        "r09"
      ]
    ],
    [
      "tensorrt-llm",
      "implements",
      "candidate-log-probability-scoring",
      "reported",
      [
        "r07",
        "r08",
        "r14"
      ]
    ],
    [
      "tensorrt-llm",
      "supports",
      "soft-token-personalization",
      "reported",
      [
        "r07",
        "r08",
        "r09",
        "r14"
      ]
    ],
    [
      "tensorrt-llm",
      "has_part",
      "trtllm-multiple-beams",
      "reported",
      [
        "r08"
      ],
      {
        "release": "v1.2.0rc3"
      }
    ],
    [
      "tensorrt-llm",
      "has_part",
      "trtllm-out-of-tree-models",
      "reported",
      [
        "r08"
      ],
      {
        "release": "v1.2.0rc4"
      }
    ],
    [
      "tensorrt-llm",
      "has_part",
      "trtllm-embedding-input",
      "reported",
      [
        "r08"
      ],
      {
        "release": "v1.3.0rc0"
      }
    ],
    [
      "tensorrt-llm",
      "has_part",
      "trtllm-score-api",
      "reported",
      [
        "r08"
      ],
      {
        "release": "v1.3.0rc20"
      }
    ],
    [
      "tensorrt-llm",
      "has_part",
      "trtllm-pytorch-sampler",
      "description",
      [
        "r09"
      ]
    ],
    [
      "trtllm-pytorch-sampler",
      "mitigates",
      "host-orchestrated-beam-cost",
      "reported",
      [
        "r09"
      ],
      {
        "mechanism": "Beam logic in the sampler and scheduling overlap favor GPU utilization."
      }
    ],
    [
      "spotify-qwen3-serving-plugin",
      "depends_on",
      "trtllm-out-of-tree-models",
      "description",
      [
        "r09"
      ]
    ],
    [
      "spotify-qwen3-serving-plugin",
      "uses",
      "trtllm-embedding-input",
      "description",
      [
        "r09"
      ]
    ],
    [
      "spotify-qwen3-serving-plugin",
      "implements",
      "soft-token-personalization",
      "description",
      [
        "r09"
      ]
    ],
    [
      "spotify-trtllm-cost-measurement",
      "evaluates",
      "tensorrt-llm",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "spotify-trtllm-cost-measurement",
      "uses",
      "qwen3-1-7b",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "spotify-trtllm-cost-measurement",
      "has_metric",
      "inference-cost",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "spotify",
      "optimizes",
      "inference-cost",
      "proposal",
      [
        "r12"
      ],
      {
        "scope": "Identifies quantization and Blackwell-specific methods as future work."
      }
    ],
    [
      "ivo-senese",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "reid-wilbur",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "mark-vanmiddlesworth",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "guy-stone",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "marek-pikulski",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "stefan-niebler",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "alexander-young",
      "author_of",
      "spotify-inference-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "spotify-beam-workflow",
      "has_step",
      "spotify-project-embedding",
      "description",
      [
        "r04",
        "r06"
      ]
    ],
    [
      "spotify-beam-workflow",
      "has_step",
      "spotify-condition-forward-pass",
      "description",
      [
        "r04",
        "r06"
      ]
    ],
    [
      "spotify-beam-workflow",
      "has_step",
      "spotify-decode-beams",
      "description",
      [
        "r04",
        "r06"
      ]
    ],
    [
      "spotify-beam-workflow",
      "has_step",
      "spotify-resolve-catalog-id",
      "description",
      [
        "r04",
        "r06"
      ]
    ],
    [
      "spotify-project-embedding",
      "precedes",
      "spotify-condition-forward-pass",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "spotify-beam-workflow"
      }
    ],
    [
      "spotify-condition-forward-pass",
      "precedes",
      "spotify-decode-beams",
      "description",
      [
        "r04",
        "r06"
      ],
      {
        "workflow": "spotify-beam-workflow"
      }
    ],
    [
      "spotify-decode-beams",
      "precedes",
      "spotify-resolve-catalog-id",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "spotify-beam-workflow"
      }
    ],
    [
      "spotify-trtllm-cost-measurement",
      "has_value",
      {
        "value": 54,
        "unit": "percent cost reduction",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "inference cost",
        "scope": "Spotify-reported measurements on Qwen3 1.7B after TensorRT LLM feature-parity work.",
        "workload": "Beam search",
        "comparison": "up to"
      }
    ],
    [
      "spotify-trtllm-cost-measurement",
      "has_value",
      {
        "value": 7,
        "unit": "percent cost reduction",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "inference cost",
        "scope": "Spotify-reported measurements on Qwen3 1.7B after TensorRT LLM feature-parity work.",
        "workload": "Candidate scoring",
        "comparison": "up to"
      }
    ],
    [
      "spotify",
      "collaborates_with",
      "nvidia",
      "reported",
      [
        "r02",
        "r07"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r13": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s02": [
      "navigation",
      "Section labels and topic links."
    ],
    "s03": [
      "navigation",
      "Section labels and topic links."
    ],
    "s04": [
      "navigation",
      "Section labels and topic links."
    ],
    "s05": [
      "navigation",
      "Section labels and topic links."
    ],
    "s06": [
      "navigation",
      "Section labels and topic links."
    ],
    "s07": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "3bc4c2f601c2d29071466be90732acbec91305403f1ffe11cb307df75e95a568",
  "summary_sha256": "c579f69ba1956f5869627b0a31b4296e792db1eb7ab5c9b74f83c066c9df20cf"
}
-->
