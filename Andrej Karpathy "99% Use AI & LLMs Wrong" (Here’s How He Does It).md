**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of the video **Andrej Karpathy: "99% Use AI & LLMs Wrong" (Here’s How He Does It)** (`[http://www.youtube.com/watch?v=7YEHs2SMaVQ](http://www.youtube.com/watch?v=7YEHs2SMaVQ)`), re-uploaded on **2026-10-15** by **hyperfixation on AI | beamnxw** (2h 05m 01s), focusing on coding agents, engineering setups, prompting, harnesses/scaffolding, and how developers use AI for coding.

  

### Mental Model: The "Lossy Zip File" & Context Window

- **Pre-training and post-training:** Karpathy frames a base LLM as a lossy, probabilistic compression of internet text (roughly analogous to a ~1 TB zip file for ~1 trillion parameters) that gains a "gestalt" of knowledge up to its cutoff, followed by post-training (such as SFT/human preference data) that shapes assistant behavior [[01:06](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=66)], [[01:49](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=109)], [[03:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=222)].
    
- **Context window as working memory:** Each new chat starts an empty token stream; keeping irrelevant tokens in the context window wastes compute, slows token generation, and can distract the model—so starting a fresh chat when switching topics is a core habit [[00:05](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=5)], [[09:30](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=570)], [[10:00](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=600)].
    
- **Model selection & "LLM council":** Users should track which model and pricing tier they are actually running (e.g., smaller free models vs. flagship tiers) and cross-check ideas across multiple models/providers rather than treating all chat interfaces as identical [[11:10](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=670)], [[13:15](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=795)], [[15:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=942)].
    

### Reasoning ("Thinking") Models & Coding Debugging

- **Reinforcement learning for reasoning:** Beyond pre-training and SFT, RL on math and code problems lets models learn multi-step problem-solving behaviors (trying approaches, backtracking, checking assumptions) [[16:07](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=967)], [[16:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=988)].
    
- **Practical workflow for hard bugs:** Karpathy's default is to try a fast non-thinking model first for speed, then switch to a reasoning/thinking model (such as OpenAI's `o1` / `o3` series or DeepSeek R1) when tackling tough math or coding bugs [[18:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1118)], [[20:07](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1207)], [[21:49](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1309)], [[23:18](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1398)].
    
- **Example from debugging:** When a standard non-thinking model gave generic guesses for a failing gradient check on an MLP, switching to a reasoning model (`o1 pro` / DeepSeek R1) diagnosed parameter packing/unpacking mismatches [[18:44](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1124)], [[20:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1220)], [[22:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1348)].
    

### Coding Agents, Editors, Harnesses & Scaffolding

- **Beyond browser chat for real codebases:** While browser tools help with quick plots (e.g., Python / Advanced Data Analysis) or inline React UIs/diagrams (e.g., Claude Artifacts with React or Mermaid), professional coding requires local workspace context—such as **Cursor** (or similar editors like VS Code / Windsurf) connected to files on disk [[58:05](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3485)], [[01:03:22](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3802)], [[01:06:00](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3960)], [[01:07:54](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4074)], [[01:08:27](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4107)].
    
- **From inline edits to autonomous agents ("vibe coding"):** Karpathy traces editor AI from single-line/local edits (`Cmd+K`) and explanations (`Cmd+L`) to multi-file agent/Composer workflows (`Cmd+I`) that can install packages, edit files across the repo, run commands, and make commits—while noting developers must still inspect code, verify assumptions (like silent defaults or misread variables in data scripts), and fall back to manual programming when needed [[59:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3560)], [[01:00:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=3620)], [[01:10:42](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4242)], [[01:11:32](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4292)], [[01:15:45](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4545)].
    
- **Tools, search & deep research as scaffolding:** Models alone are inert token predictors until paired with tools—web search for current/niche facts, Python execution for computation/plotting, and multi-step "deep research" workflows that gather sources and draft reports, which still require source verification rather than blind trust [[24:17](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1457)], [[27:53](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=1673)], [[35:20](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=2120)], [[41:41](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=2501)].
    

### Prompting, Custom Instructions, Voice & Multimodality

- **Few-shot examples & structure:** Rather than relying solely on zero-shot instructions, Karpathy uses concrete few-shot examples (sometimes delimited with XML-like tags) and reusable custom GPTs/instructions for repetitive tasks like structured translation, vocabulary extraction, or OCR-and-breakdown workflows [[01:52:44](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=6764)], [[01:54:02](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=6842)], [[01:57:28](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=7048)], [[01:58:45](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=7125)].
    
- **Voice & multimodal workflows:** He uses voice-to-text tools (such as Super Whisper on macOS or mobile mic input) for speed on everyday queries, distinguishes STT/TTS ("fake audio") from native audio-token models ("true audio" like Advanced Voice), and pairs visual inputs (screenshots, labels, charts) with step-by-step verification [[01:16:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4598)], [[01:18:38](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4718)], [[01:21:12](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=4872)], [[01:35:43](https://www.youtube.com/watch?v=7YEHs2SMaVQ&t=5743)].
    

[Andrej Karpathy: "99% Use AI & LLMs Wrong" (Here’s How He Does It)](https://www.youtube.com/watch?v=7YEHs2SMaVQ)

  

This video directly covers how Karpathy mental-models LLMs, reasoning models, tools, and agentic coding setups in practical day-to-day engineering work.