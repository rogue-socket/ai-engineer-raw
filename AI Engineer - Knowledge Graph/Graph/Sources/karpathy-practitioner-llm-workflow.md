---
type: kg-source
kg_id: karpathy-practitioner-llm-workflow
document_key: "youtube:7YEHs2SMaVQ"
raw_sha256: 0ca8fe2965336c455ae3910545e4a149c63528352afbbd643c715fb67e0a820d
summary_sha256: 370935fd84ae3b9cd48da35e602dec9c502df37b9501c28f680aa51b876c095c
source_kind: talk
tags: ["kg/source", "source/talk", "topic/context-engineering", "topic/agent-harnesses"]
source_url: "https://www.youtube.com/watch?v=7YEHs2SMaVQ"
published: "2026-10-15"
---
# Andrej Karpathy: 99% Use AI & LLMs Wrong

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Raw note]] · [[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Structured note]]

[Published source](https://www.youtube.com/watch?v=7YEHs2SMaVQ)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/andrej-karpathy|Andrej Karpathy]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] · reported · role = Speaker. The vault note records an October 2026 re-upload. · [[#Evidence r01|r01]] ^a-621d01337fc0
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/compression-analogy-for-pretraining|Lossy-compression pretraining analogy]] · illustration · scope = Rough one-terabyte/trillion-parameter analogy. No literal recovery claim. · [[#Evidence r02|r02]] ^a-1d5c7b8ddc65
- [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[#Evidence r02|r02]] ^a-2abe53312758
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-context-reset|Manual clean-context reset]] · recommendation · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s03|s03]] [[#Evidence s10|s10]] [[#Evidence s11|s11]] ^a-68aa47196f4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-council|Multi-model cross-check]] · recommendation · scope = Observe actual used model and pricing tier; compare across providers. · [[#Evidence r04|r04]] [[#Evidence s05|s05]] ^a-416f2f3486b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-model|Reasoning model]] · description · scope = Karpathy describes math and code problems as contexts for learning backtracking and checks. · [[#Evidence r05|r05]] ^a-ae4512ccb954
- [[AI Engineer - Knowledge Graph/Graph/Entities/fast-then-reason-debugging|Fast-then-reasoning debugging]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · recommendation · escalation examples = ['o1', 'o3', 'DeepSeek R1'] · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-5da381bd92e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-gradient-check-example|Karpathy MLP gradient-check example]] · illustration · diagnosis = Parameter packing and unpacking mismatch in an MLP gradient check. · [[#Evidence r07|r07]] [[#Evidence s07|s07]] ^a-e00d4a100a47
- [[AI Engineer - Knowledge Graph/Graph/Entities/cursor-editor|Cursor]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-context|Repository context]] · description · scope = Local multi-file changes, command runs and commits. Inspect defaults and variables. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence s08|s08]] ^a-edd878c5911c
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-deep-research|Agent deep research]] · recommendation · examples = Web sources, Python execution and plots. Verify evidence before relying on results. · [[#Evidence r10|r10]] [[#Evidence s06|s06]] [[#Evidence r14|r14]] ^a-a9c44534aff6
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/few-shot-prompting|Few-shot prompting]] · recommendation · examples = Translation, vocabulary and OCR, sometimes with delimiters or reusable custom instructions. · [[#Evidence r11|r11]] [[#Evidence s09|s09]] ^a-cf7a643d3c8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/speech-conversion-interface|Speech conversion interface]] · description · example = Speak via dictation; cross-check image and voice input when details matter. · [[#Evidence r12|r12]] ^a-5ec2731ed67f
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-workflow-video|Andrej Karpathy LLM workflow video]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/native-audio-model-interface|Native audio model interface]] · description · example = Advanced Voice described as audio-native. · [[#Evidence r12|r12]] ^a-1637aaa0c20b
- [[AI Engineer - Knowledge Graph/Graph/Entities/fast-then-reason-debugging|Fast-then-reasoning debugging]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-debug-fast|Consult a fast model first]] · recommendation · [[#Evidence r06|r06]] ^a-6caedef9fb07
- [[AI Engineer - Knowledge Graph/Graph/Entities/fast-then-reason-debugging|Fast-then-reasoning debugging]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-debug-escalate|Escalate difficult diagnosis]] · recommendation · [[#Evidence r06|r06]] ^a-79ec2a151d26
- [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-debug-fast|Consult a fast model first]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/karpathy-debug-escalate|Escalate difficult diagnosis]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/fast-then-reason-debugging|Fast-then-reasoning debugging]] · condition = The problem is hard or the quick diagnosis did not resolve it. · [[#Evidence r06|r06]] ^a-8b9de33e4434

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-621d01337fc0|a-621d01337fc0]]
- r02 · Raw 7–7 · Mental Model: The "Lossy Zip File" & Context Window · [[#Evidence r02|evidence]] for [[#^a-1d5c7b8ddc65|a-1d5c7b8ddc65]] [[#^a-2abe53312758|a-2abe53312758]]
- r03 · Raw 9–9 · Mental Model: The "Lossy Zip File" & Context Window · [[#Evidence r03|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- r04 · Raw 11–11 · Mental Model: The "Lossy Zip File" & Context Window · [[#Evidence r04|evidence]] for [[#^a-416f2f3486b0|a-416f2f3486b0]]
- r05 · Raw 16–16 · Reasoning ("Thinking") Models & Coding Debugging · [[#Evidence r05|evidence]] for [[#^a-ae4512ccb954|a-ae4512ccb954]]
- r06 · Raw 18–18 · Reasoning ("Thinking") Models & Coding Debugging · [[#Evidence r06|evidence]] for [[#^a-5da381bd92e5|a-5da381bd92e5]] [[#^a-6caedef9fb07|a-6caedef9fb07]] [[#^a-79ec2a151d26|a-79ec2a151d26]] [[#^a-8b9de33e4434|a-8b9de33e4434]]
- r07 · Raw 20–20 · Reasoning ("Thinking") Models & Coding Debugging · [[#Evidence r07|evidence]] for [[#^a-e00d4a100a47|a-e00d4a100a47]]
- r08 · Raw 25–25 · Coding Agents, Editors, Harnesses & Scaffolding · [[#Evidence r08|evidence]] for [[#^a-edd878c5911c|a-edd878c5911c]]
- r09 · Raw 27–27 · Coding Agents, Editors, Harnesses & Scaffolding · [[#Evidence r09|evidence]] for [[#^a-edd878c5911c|a-edd878c5911c]]
- r10 · Raw 29–29 · Coding Agents, Editors, Harnesses & Scaffolding · [[#Evidence r10|evidence]] for [[#^a-a9c44534aff6|a-a9c44534aff6]]
- r11 · Raw 34–34 · Prompting, Custom Instructions, Voice & Multimodality · [[#Evidence r11|evidence]] for [[#^a-cf7a643d3c8d|a-cf7a643d3c8d]]
- r12 · Raw 36–36 · Prompting, Custom Instructions, Voice & Multimodality · [[#Evidence r12|evidence]] for [[#^a-5ec2731ed67f|a-5ec2731ed67f]] [[#^a-1637aaa0c20b|a-1637aaa0c20b]]
- r13 · Raw 39–39 · Prompting, Custom Instructions, Voice & Multimodality · metadata · Vault classification and direct source link.
- r14 · Raw 43–43 · Prompting, Custom Instructions, Voice & Multimodality · [[#Evidence r14|evidence]] for [[#^a-a9c44534aff6|a-a9c44534aff6]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-5da381bd92e5|a-5da381bd92e5]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-416f2f3486b0|a-416f2f3486b0]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-a9c44534aff6|a-a9c44534aff6]]
- s07 · Structured 35–35 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-e00d4a100a47|a-e00d4a100a47]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-edd878c5911c|a-edd878c5911c]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-cf7a643d3c8d|a-cf7a643d3c8d]]
- s10 · Structured 41–41 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- s11 · Structured 45–45 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-68aa47196f4f|a-68aa47196f4f]]
- s12 · Structured 49–49 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r01

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of the video **Andrej Karpathy: "99% Use AI & LLMs Wrong" (Here’s How He Does It)** (`[http://www.youtube.com/watch?v=7YEHs2SMaVQ](http://www.youtube.com/watch?v=7YEHs2SMaVQ)`), re-uploaded on **2026-10-15** by **hyperfixation on AI | beamnxw** (2h 05m 01s), focusing on coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Mental Model: The "Lossy Zip File" & Context Window · lines 7–7

> - **Pre-training and post-training:** Karpathy frames a base LLM as a lossy, probabilistic compression of internet text (roughly analogous to a ~1 TB zip file for ~1 trillion parameters) that gains a "gestalt" of knowledge up to its cutoff, followed by post-training (such as SFT/human preference data) that shapes assistant behavior [​[01:06](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=66)], [​[01:49](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=109)], [​[03:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=222)].

### Evidence r03

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Mental Model: The "Lossy Zip File" & Context Window · lines 9–9

> - **Context window as working memory:** Each new chat starts an empty token stream; keeping irrelevant tokens in the context window wastes compute, slows token generation, and can distract the model—so starting a fresh chat when switching topics is a core habit [​[00:05](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=5)], [​[09:30](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=570)], [​[10:00](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=600)].

### Evidence r04

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Mental Model: The "Lossy Zip File" & Context Window · lines 11–11

> - **Model selection & "LLM council":** Users should track which model and pricing tier they are actually running (e.g., smaller free models vs. flagship tiers) and cross-check ideas across multiple models/providers rather than treating all chat interfaces as identical [​[11:10](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=670)], [​[13:15](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=795)], [​[15:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=942)].

### Evidence r05

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Reasoning ("Thinking") Models & Coding Debugging · lines 16–16

> - **Reinforcement learning for reasoning:** Beyond pre-training and SFT, RL on math and code problems lets models learn multi-step problem-solving behaviors (trying approaches, backtracking, checking assumptions) [​[16:07](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=967)], [​[16:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=988)].

### Evidence r06

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Reasoning ("Thinking") Models & Coding Debugging · lines 18–18

> - **Practical workflow for hard bugs:** Karpathy's default is to try a fast non-thinking model first for speed, then switch to a reasoning/thinking model (such as OpenAI's `o1` / `o3` series or DeepSeek R1) when tackling tough math or coding bugs [​[18:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1118)], [​[20:07](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1207)], [​[21:49](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1309)], [​[23:18](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1398)].

### Evidence r07

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Reasoning ("Thinking") Models & Coding Debugging · lines 20–20

> - **Example from debugging:** When a standard non-thinking model gave generic guesses for a failing gradient check on an MLP, switching to a reasoning model (`o1 pro` / DeepSeek R1) diagnosed parameter packing/unpacking mismatches [​[18:44](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1124)], [​[20:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1220)], [​[22:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1348)].

### Evidence r08

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Coding Agents, Editors, Harnesses & Scaffolding · lines 25–25

> - **Beyond browser chat for real codebases:** While browser tools help with quick plots (e.g., Python / Advanced Data Analysis) or inline React UIs/diagrams (e.g., Claude Artifacts with React or Mermaid), professional coding requires local workspace context—such as **Cursor** (or similar editors like VS Code / Windsurf) connected to files on disk [​[58:05](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3485)], [​[01:03:22](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3802)], [​[01:06:00](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3960)], [​[01:07:54](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4074)], [​[01:08:27](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4107)].

### Evidence r09

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Coding Agents, Editors, Harnesses & Scaffolding · lines 27–27

> - **From inline edits to autonomous agents ("vibe coding"):** Karpathy traces editor AI from single-line/local edits (`Cmd+K`) and explanations (`Cmd+L`) to multi-file agent/Composer workflows (`Cmd+I`) that can install packages, edit files across the repo, run commands, and make commits—while noting developers must still inspect code, verify assumptions (like silent defaults or misread variables in data scripts), and fall back to manual programming when needed [​[59:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3560)], [​[01:00:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3620)], [​[01:10:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4242)], [​[01:11:32](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4292)], [​[01:15:45](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4545)].

### Evidence r10

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Coding Agents, Editors, Harnesses & Scaffolding · lines 29–29

> - **Tools, search & deep research as scaffolding:** Models alone are inert token predictors until paired with tools—web search for current/niche facts, Python execution for computation/plotting, and multi-step "deep research" workflows that gather sources and draft reports, which still require source verification rather than blind trust [​[24:17](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1457)], [​[27:53](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1673)], [​[35:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=2120)], [​[41:41](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=2501)].

### Evidence r11

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Prompting, Custom Instructions, Voice & Multimodality · lines 34–34

> - **Few-shot examples & structure:** Rather than relying solely on zero-shot instructions, Karpathy uses concrete few-shot examples (sometimes delimited with XML-like tags) and reusable custom GPTs/instructions for repetitive tasks like structured translation, vocabulary extraction, or OCR-and-breakdown workflows [​[01:52:44](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=6764)], [​[01:54:02](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=6842)], [​[01:57:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=7048)], [​[01:58:45](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=7125)].

### Evidence r12

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Prompting, Custom Instructions, Voice & Multimodality · lines 36–36

> - **Voice & multimodal workflows:** He uses voice-to-text tools (such as Super Whisper on macOS or mobile mic input) for speed on everyday queries, distinguishes STT/TTS ("fake audio") from native audio-token models ("true audio" like Advanced Voice), and pairs visual inputs (screenshots, labels, charts) with step-by-step verification [​[01:16:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4598)], [​[01:18:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4718)], [​[01:21:12](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4872)], [​[01:35:43](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=5743)].

### Evidence r14

[[AI Engineer - Raw/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Prompting, Custom Instructions, Voice & Multimodality · lines 43–43

> This video directly covers how Karpathy mental-models LLMs, reasoning models, tools, and agentic coding setups in practical day-to-day engineering work.

### Evidence s01

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Overview · lines 20–20

> A practical mental model for using LLMs and coding agents: manage context deliberately, choose models by task difficulty, and treat tool-assisted outputs as material to verify rather than authority to trust.

### Evidence s02

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Central claim · lines 24–24

> LLM performance depends as much on the active context, chosen model, and available tools as on prompting. Good users reset context, route hard problems to stronger reasoning, and keep humans in the verification loop.

### Evidence s03

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Context as working memory:** irrelevant or aging context consumes compute and degrades attention; start a fresh chat when the task changes.

### Evidence s04

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Model routing:** use fast models for straightforward work and reasoning models for difficult debugging or mathematical tasks.

### Evidence s05

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Key concepts and mechanisms · lines 30–30

> - **LLM council:** compare outputs across models or providers when accuracy matters.

### Evidence s06

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Tool-augmented work:** search, code execution, research, voice, and visual inputs make a model useful but do not remove the need to verify sources and assumptions.

### Evidence s07

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Evidence and examples · lines 35–35

> - A reasoning model found a parameter-packing bug after a faster model produced generic debugging suggestions.

### Evidence s08

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Evidence and examples · lines 36–36

> - Editor agents can make multi-file changes and run commands, but silent defaults and misread variables still require inspection.

### Evidence s09

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Evidence and examples · lines 37–37

> - Few-shot examples and reusable instructions support repeated structured tasks.

### Evidence s10

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Practical implications · lines 41–41

> Choose the shortest relevant context, reset it at phase boundaries, and tier model effort to task difficulty. Use tools to obtain evidence, not to bypass judgment.

### Evidence s11

[[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Source note]] · Limitations and open questions · lines 45–45

> The talk is a broad practitioner workflow rather than a controlled comparison. Context thresholds and model-routing choices should be measured in the relevant environment.

<!-- kg-data
{
  "id": "karpathy-practitioner-llm-workflow",
  "raw": "Andrej Karpathy \"99% Use AI & LLMs Wrong\" (Here’s How He Does It).md",
  "title": "Andrej Karpathy: 99% Use AI & LLMs Wrong",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=7YEHs2SMaVQ",
  "published": "2026-10-15",
  "entities": {
    "andrej-karpathy": [
      "Andrej Karpathy",
      "person",
      "Practitioner whose language-model workflow is reproduced in the re-uploaded source."
    ],
    "karpathy-workflow-video": [
      "Andrej Karpathy LLM workflow video",
      "artifact",
      "Compilation or re-upload of Karpathy's practical language-model use."
    ],
    "compression-analogy-for-pretraining": [
      "Lossy-compression pretraining analogy",
      "concept",
      "Model parameters encode statistical regularities from training rather than reproduce an exact archive."
    ],
    "llm-council": [
      "Multi-model cross-check",
      "method",
      "Compare multiple models or providers to help identify weak answers or divergent assumptions."
    ],
    "reasoning-model": [
      "Reasoning model",
      "model",
      "Model trained or configured to spend inference effort on multi-step problem solving."
    ],
    "fast-then-reason-debugging": [
      "Fast-then-reasoning debugging",
      "process",
      "Start with fast general inference and escalate hard problems to a reasoning model."
    ],
    "karpathy-debug-fast": [
      "Consult a fast model first",
      "step",
      "Start diagnosis with a fast, non-thinking model."
    ],
    "karpathy-debug-escalate": [
      "Escalate difficult diagnosis",
      "step",
      "Try a reasoning model when initial suggestions fail or problem complexity warrants it."
    ],
    "karpathy-gradient-check-example": [
      "Karpathy MLP gradient-check example",
      "event",
      "Reasoning model identified a parameter packaging mismatch that a faster model did not diagnose."
    ],
    "cursor-editor": [
      "Cursor",
      "implementation",
      "Workspace-aware editor and coding agent mentioned across the vault."
    ],
    "agent-deep-research": [
      "Agent deep research",
      "method",
      "Gather external sources iteratively and synthesize a report verified against those sources."
    ],
    "few-shot-prompting": [
      "Few-shot prompting",
      "method",
      "Supply examples of desired input and output to shape behavior."
    ],
    "speech-conversion-interface": [
      "Speech conversion interface",
      "method",
      "Put speech recognition or text-to-speech around a text model."
    ],
    "native-audio-model-interface": [
      "Native audio model interface",
      "method",
      "Use audio tokens within the model interaction rather than only transcribed text."
    ]
  },
  "claims": [
    [
      "andrej-karpathy",
      "author_of",
      "karpathy-workflow-video",
      "reported",
      [
        "r01"
      ],
      {
        "role": "Speaker. The vault note records an October 2026 re-upload."
      }
    ],
    [
      "karpathy-workflow-video",
      "uses",
      "compression-analogy-for-pretraining",
      "illustration",
      [
        "r02"
      ],
      {
        "scope": "Rough one-terabyte/trillion-parameter analogy. No literal recovery claim."
      }
    ],
    [
      "supervised-fine-tuning",
      "depends_on",
      "pretraining",
      "description",
      [
        "r02"
      ]
    ],
    [
      "karpathy-workflow-video",
      "proposes",
      "manual-context-reset",
      "recommendation",
      [
        "r03",
        "s01",
        "s02",
        "s03",
        "s10",
        "s11"
      ]
    ],
    [
      "karpathy-workflow-video",
      "proposes",
      "llm-council",
      "recommendation",
      [
        "r04",
        "s05"
      ],
      {
        "scope": "Observe actual used model and pricing tier; compare across providers."
      }
    ],
    [
      "reinforcement-learning",
      "supports",
      "reasoning-model",
      "description",
      [
        "r05"
      ],
      {
        "scope": "Karpathy describes math and code problems as contexts for learning backtracking and checks."
      }
    ],
    [
      "fast-then-reason-debugging",
      "applies",
      "model-capability-routing",
      "recommendation",
      [
        "r06",
        "s04"
      ],
      {
        "escalation_examples": [
          "o1",
          "o3",
          "DeepSeek R1"
        ]
      }
    ],
    [
      "karpathy-workflow-video",
      "uses",
      "karpathy-gradient-check-example",
      "illustration",
      [
        "r07",
        "s07"
      ],
      {
        "diagnosis": "Parameter packing and unpacking mismatch in an MLP gradient check."
      }
    ],
    [
      "cursor-editor",
      "uses",
      "repository-context",
      "description",
      [
        "r08",
        "r09",
        "s08"
      ],
      {
        "scope": "Local multi-file changes, command runs and commits. Inspect defaults and variables."
      }
    ],
    [
      "karpathy-workflow-video",
      "proposes",
      "agent-deep-research",
      "recommendation",
      [
        "r10",
        "s06",
        "r14"
      ],
      {
        "examples": "Web sources, Python execution and plots. Verify evidence before relying on results."
      }
    ],
    [
      "karpathy-workflow-video",
      "proposes",
      "few-shot-prompting",
      "recommendation",
      [
        "r11",
        "s09"
      ],
      {
        "examples": "Translation, vocabulary and OCR, sometimes with delimiters or reusable custom instructions."
      }
    ],
    [
      "karpathy-workflow-video",
      "uses",
      "speech-conversion-interface",
      "description",
      [
        "r12"
      ],
      {
        "example": "Speak via dictation; cross-check image and voice input when details matter."
      }
    ],
    [
      "karpathy-workflow-video",
      "uses",
      "native-audio-model-interface",
      "description",
      [
        "r12"
      ],
      {
        "example": "Advanced Voice described as audio-native."
      }
    ],
    [
      "fast-then-reason-debugging",
      "has_step",
      "karpathy-debug-fast",
      "recommendation",
      [
        "r06"
      ]
    ],
    [
      "fast-then-reason-debugging",
      "has_step",
      "karpathy-debug-escalate",
      "recommendation",
      [
        "r06"
      ]
    ],
    [
      "karpathy-debug-fast",
      "branches_to",
      "karpathy-debug-escalate",
      "recommendation",
      [
        "r06"
      ],
      {
        "workflow": "fast-then-reason-debugging",
        "condition": "The problem is hard or the quick diagnosis did not resolve it."
      }
    ]
  ],
  "dispositions": {
    "r13": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s12": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "0ca8fe2965336c455ae3910545e4a149c63528352afbbd643c715fb67e0a820d",
  "summary_sha256": "370935fd84ae3b9cd48da35e602dec9c502df37b9501c28f680aa51b876c095c"
}
-->
