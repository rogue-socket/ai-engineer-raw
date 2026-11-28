Here is a detailed breakdown of **Build the Workshop Before the Software Factory — Armin Ronacher, Earendil** (`[https://youtu.be/JNexz3Tbiu8](https://youtu.be/JNexz3Tbiu8)`), published on **2026-11-23** by **AI Engineer** (19m 55s), focusing on coding agents, engineering setups/harnesses, new-age developers, and how to use AI for coding.

### High-Level Overview

**Armin Ronacher**, creator of Earendil's **Pi** coding agent, argues against rushing to build a "software factory" before first building the **atelier/workshop**—the practices that let a person (or small team) produce genuinely excellent, ambitious software—because models, not harnesses, are doing almost all of the recent capability gains, while **human attention remains the real bottleneck** [[00:21](https://youtu.be/JNexz3Tbiu8?t=21)], [[00:46](https://youtu.be/JNexz3Tbiu8?t=46)], [[04:46](https://youtu.be/JNexz3Tbiu8?t=286)]. He backs this with a year of his own Pi session data and closes with concrete harness directions: durable/suspendable agents, and "code mode" paired with cheap decision/classifier models for large-scale workflow orchestration.

### 1. The Harness Didn't Change—the Models Did

- **Same tools, far more capability:** Pi's core toolset has been essentially unchanged since December of the prior year, yet it does dramatically more today purely because underlying models improved—to the point that previously essential scaffolding (e.g., a "Pi Auto Research" plugin for driving toward a goal like a performance improvement) is no longer necessary with current frontier models [[01:26](https://youtu.be/JNexz3Tbiu8?t=86)], [[01:44](https://youtu.be/JNexz3Tbiu8?t=104)], [[02:16](https://youtu.be/JNexz3Tbiu8?t=136)], [[02:32](https://youtu.be/JNexz3Tbiu8?t=152)].
    
- **Session data: fewer corrections, much longer unattended runs:** Analyzing his own Pi sessions (using Jev to classify them), Ronacher shows the number of corrections/interruptions he had to make dropping steadily as models improved, and the P90 task duration growing from ~2.5 minutes (Opus 4.6, December) to 14+ minutes with the newest models—without any harness change [[02:40](https://youtu.be/JNexz3Tbiu8?t=160)], [[02:49](https://youtu.be/JNexz3Tbiu8?t=169)], [[03:16](https://youtu.be/JNexz3Tbiu8?t=196)], [[03:25](https://youtu.be/JNexz3Tbiu8?t=205)].
    
- **Emergent tool preference:** Present-day agents lean on `bash` far more than other available tools purely as emergent model behavior, not configuration change, with "code mode" usage also creeping up over the same period [[03:50](https://youtu.be/JNexz3Tbiu8?t=230)], [[04:05](https://youtu.be/JNexz3Tbiu8?t=245)], [[04:14](https://youtu.be/JNexz3Tbiu8?t=254)].
    

### 2. Human Attention Is the Real Bottleneck

- **Starting is easy; maintaining is not:** New projects have become trivially easy to spin up (especially right after a new model drops), but maintaining them hasn't gotten easier—Ronacher's own data shows **141 Git repositories started** over the year, with only **~10–15** receiving commits on a regular (5+ day return) cadence, a pattern he says friends report too [[05:16](https://youtu.be/JNexz3Tbiu8?t=316)], [[05:23](https://youtu.be/JNexz3Tbiu8?t=323)], [[06:19](https://youtu.be/JNexz3Tbiu8?t=379)], [[06:48](https://youtu.be/JNexz3Tbiu8?t=408)], [[07:03](https://youtu.be/JNexz3Tbiu8?t=423)].
    
- **Even full automation needs a reason to keep running:** A friend fully automated an open-source project's issue triage/review/commit loop to remove the human bottleneck entirely—then turned it off once he personally stopped caring about the project, showing that attention (not automation capacity) ultimately decides whether something stays alive [[07:17](https://youtu.be/JNexz3Tbiu8?t=437)], [[07:33](https://youtu.be/JNexz3Tbiu8?t=453)], [[07:41](https://youtu.be/JNexz3Tbiu8?t=461)].
    
- **Prompt volume is flat; agent-hours are exponential:** His own daily prompt count stayed roughly flat (~120–190/day) over the year, while total agent-active time went from under a working day to many multiples of one—an efficiency gain that only compounds if a human is still able to review and steer the output [[06:11](https://youtu.be/JNexz3Tbiu8?t=371)], [[06:19](https://youtu.be/JNexz3Tbiu8?t=379)], [[06:37](https://youtu.be/JNexz3Tbiu8?t=397)].
    
- **Unprepared external systems:** Scaling agent usage is also quietly overloading infrastructure not built for the new volume—old personal websites, shared repos, and similar systems are "totally not ready" for the traffic agents now generate [[05:39](https://youtu.be/JNexz3Tbiu8?t=339)], [[05:47](https://youtu.be/JNexz3Tbiu8?t=347)], [[05:54](https://youtu.be/JNexz3Tbiu8?t=354)].
    

### 3. Knowing When to Push Back, and Staying Inside Your Understanding

- **Agents are rewarded for completing a goal, not for taste:** Like an RL training signal, an agent treats "did it succeed" as the metric, which doesn't guarantee the result is something you're happy with long-term—so knowing when to push back and reject an agent's approach is, in Ronacher's view, one of the three most important skills for building a workshop [[08:07](https://youtu.be/JNexz3Tbiu8?t=487)], [[08:16](https://youtu.be/JNexz3Tbiu8?t=496)], [[08:23](https://youtu.be/JNexz3Tbiu8?t=503)], [[08:32](https://youtu.be/JNexz3Tbiu8?t=512)].
    
- **"True skill" vs. "agent skill":** The same prompting system produces very different quality outcomes depending on whether an experienced engineer or a novice is driving it—illustrated by his own son's pull requests on a shared project, built with identical tooling but visibly different quality [[09:06](https://youtu.be/JNexz3Tbiu8?t=546)], [[09:13](https://youtu.be/JNexz3Tbiu8?t=553)], [[09:24](https://youtu.be/JNexz3Tbiu8?t=564)], [[09:32](https://youtu.be/JNexz3Tbiu8?t=572)].
    
- **Executive summaries instead of reading every diff:** As his own commit volume grew, Ronacher started prompting agents to generate a short executive summary (a typeset HTML page) at roughly the 70% mark, before final verification, as a deliberate checkpoint to stay oriented without reading all the generated code—while still cautioning that understanding what's being built, and moderating speed to stay within that understanding, remains genuinely valuable [[10:04](https://youtu.be/JNexz3Tbiu8?t=604)], [[10:28](https://youtu.be/JNexz3Tbiu8?t=628)], [[10:44](https://youtu.be/JNexz3Tbiu8?t=644)], [[11:07](https://youtu.be/JNexz3Tbiu8?t=667)].
    

### 4. Collaboration, Open Formats & Building Toward Excellence

- **"Wildwuchs" (uncontrolled growth) in shared formats:** Because agents can now implement any file format/protocol on demand, divergent interpretations proliferate (he cites a real-world tar-archive parsing ambiguity across implementations)—and the hard part of standards was never technical, it's getting humans to agree on what a format means and how it should be interpreted [[11:32](https://youtu.be/JNexz3Tbiu8?t=692)], [[11:45](https://youtu.be/JNexz3Tbiu8?t=705)], [[12:08](https://youtu.be/JNexz3Tbiu8?t=728)], [[12:16](https://youtu.be/JNexz3Tbiu8?t=736)], [[12:25](https://youtu.be/JNexz3Tbiu8?t=745)].
    
- **Open source collaboration is thinning, not thickening:** Despite more repos and commits overall, Ronacher sees less real human-to-human collaboration in open source, with projects fragmenting into many forks because forking is now easier than upstreaming a change—an argument for deliberately resisting the urge to just let an agent solve something alone and instead working with other people when the problem calls for it [[12:52](https://youtu.be/JNexz3Tbiu8?t=772)], [[13:11](https://youtu.be/JNexz3Tbiu8?t=791)], [[13:20](https://youtu.be/JNexz3Tbiu8?t=800)], [[13:27](https://youtu.be/JNexz3Tbiu8?t=807)].
    
- **Build toward excellence, not just more output:** He points approvingly to trends like formally verified software (acknowledging the tooling isn't fully there yet), and memory-safe/native rewrites (e.g., choosing Rust over another Electron wrapper) as examples of agents being pointed at genuinely higher engineering bars rather than just higher volume [[13:36](https://youtu.be/JNexz3Tbiu8?t=816)], [[13:44](https://youtu.be/JNexz3Tbiu8?t=824)], [[14:16](https://youtu.be/JNexz3Tbiu8?t=856)], [[14:32](https://youtu.be/JNexz3Tbiu8?t=872)].
    

### 5. Harness Directions: Durable Agents, Code Mode & Classifier Models

- **Durable, suspendable/resumable agents:** As tasks grow from minutes to hours or run unattended overnight across thousands of issues, harnesses need agents that can checkpoint, suspend, and resume themselves rather than requiring a manual restart—partly for reliability, and partly for cost efficiency (e.g., flex/discounted token-cost scheduling where inference may pause for minutes, during which the agent and its sandbox should also suspend rather than idle expensively) [[15:20](https://youtu.be/JNexz3Tbiu8?t=920)], [[15:43](https://youtu.be/JNexz3Tbiu8?t=943)], [[15:51](https://youtu.be/JNexz3Tbiu8?t=951)], [[16:15](https://youtu.be/JNexz3Tbiu8?t=975)], [[16:23](https://youtu.be/JNexz3Tbiu8?t=983)].
    
- **Code mode + classifier/decision models for cheap orchestration:** Originating from an idea at Cloudflare, "code mode" gives the agent JavaScript (alongside bash) to natively orchestrate tool calls itself instead of stuffing thousands of tool definitions into context—now implemented in harnesses like Codex and Pi. Paired with cheap, fast decision models (like **Jev**), this lets a harness build an on-demand workflow with per-step decision points (e.g., triaging 3,000 incoming customer-support requests, deciding per item whether it needs more customer feedback) and resolve it in a fraction of the time and cost a full LLM-per-decision approach would take [[16:57](https://youtu.be/JNexz3Tbiu8?t=1017)], [[17:15](https://youtu.be/JNexz3Tbiu8?t=1035)], [[17:30](https://youtu.be/JNexz3Tbiu8?t=1050)], [[18:19](https://youtu.be/JNexz3Tbiu8?t=1099)], [[18:44](https://youtu.be/JNexz3Tbiu8?t=1124)], [[18:53](https://youtu.be/JNexz3Tbiu8?t=1133)].
    

[Build the Workshop Before the Software Factory talk](https://youtu.be/JNexz3Tbiu8)

This video directly covers Armin Ronacher's case—backed by a year of his own Pi coding-agent session data—that model improvement, not harness changes, is driving most recent gains, that human attention (not agent throughput) is the real constraint on software quality, and concrete harness directions (durable agents, code mode, classifier models) for scaling responsibly.
