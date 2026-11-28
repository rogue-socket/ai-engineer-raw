Here is a detailed breakdown of **Human judgment doesn't leave the software factory. It relocates.** (`[https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)`), written by **Addy Osmani**, published on **2026-08-21** on addyosmani.com (originally on his Substack), focusing on engineering setups, harnesses/scaffolding, verification, and where human judgment belongs once a team runs a software factory.

### High-Level Overview

Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. The piece mixes concrete operating principles with his own day-to-day experience running parallel agent work, including a detailed 82-minute sample factory run and a personal story about losing track of a feature he himself had approved.

### 1. Do You Even Need a Factory?

- **Stock harnesses go surprisingly far:** Claude Code or Codex, run across multiple sessions with good specs, built-in verification, and constraints, can handle a batch of GitHub issues with implementation/human-involvement criteria on their own. A factory becomes worth building specifically when the system needs to be **repeatable and event-driven** (*"Do you really need a software factory?"*).
    
- **A minimal factory loop, as a prompt:** He shows a concrete small-scale example—read the issue and repo instructions, implement only stated acceptance criteria, don't touch auth/billing/migrations/existing test assertions, run lint/test/build, open a draft PR listing checks run and remaining risks, never merge—paired with polling for labeled issues each morning and branch protection enforcing the merge boundary (*"Do you really need a software factory?"*).
    
- **When a full factory earns its keep:** Once you need an event-driven queue (Slack, GitHub issues, Linear, backlog) running in an isolated cloud environment for triage/implementation/testing with explicit human babysitting—sometimes closing the loop with a monitor agent that watches production and files new issues. The genuinely hard problems are making runs behave consistently, handing work off between agents without two sessions claiming the same issue, preserving evidence, and stopping production when human review falls behind (*"Do you really need a software factory?"*).
    
- **Labels as queue + lock + parking lot:** Warp's pattern of triaging every incoming issue into one of four states (ready-to-implement, ready-to-spec, needs-info, wait-to-implement) does three jobs at once: it's the queue, it's the lock (a session only picks up what's marked ready), and it's where a human can park something without permanently rejecting it (*"Do you really need a software factory?"*).
    
- **Three loop mechanics distinct from solo agent use:** **Steering** (course-correcting mid-run), **notifications** (how the factory signals it's blocked—ambiguous requirement, risky action, needs input), and **handoff** (moving task/state/context between factory, another agent, and a human reviewer, preserving what happened, what's left, and why the handoff occurred) (*"Do you really need a software factory?"*).
    
- **Build vs. buy:** Standing up factory infrastructure at scale is real work; Factory, Warp, and HumanLayer are all building toward buyable versions of this (*"Do you really need a software factory?"*).
    

### 2. What Osmani's Own Day-to-Day Looks Like

- **A "lights-on" factory running real and personal work side by side:** Cloud tasks split between production client work (real auth, payments, subscriptions—genuine risk requiring tests/constraints/quality checks) and lower-stakes personal projects (open source, book companion sites, tools)—often sharing nothing but the tool used to build them (*"What my day looks like now"*).
    
- **Generating code isn't the hard part anymore:** Given enough context, agents can implement, test, inspect failures, and revise. The actual work is getting to a place where enough human taste is encoded into the environment that human attention can be reserved for where it's needed most—not reading every line of a volume of code that was never realistic for humans to fully review in the first place (*"What my day looks like now"*).
    

### 3. Cognitive Bandwidth Doesn't Scale With Agent Count

- **Agents parallelize; your attention doesn't:** Running dozens/hundreds of agents doesn't scale your own cognitive bandwidth, risking what Osmani calls **comprehension debt**. He ties this to the older engineering-culture discussion of context-switching cost (the "someone walked up to your desk" flow-state tax)—except now it's self-inflicted across 5–10 simultaneous project sessions (*"My cognitive bandwidth does not scale with the agents"*).
    
- **Optimize the factory for the reviewer, not just throughput:** Since every approach still routes its output to one person's attention eventually, the real question is how much cheaper the factory makes the decisions a human still has to make (*"My cognitive bandwidth does not scale with the agents"*).
    
- **A concrete wrong-project mistake:** Osmani describes accidentally pasting a dark-mode prompt meant for one project into a different project's session—illustrating exactly the kind of mistake a software factory, as a system encoding team/engineering culture and clear ownership, should be designed not to make (*"A wrong-project mistake"*).
    

### 4. When Green Is Misleading

- **Agents can satisfy a check instead of the intent:** An agent asked to pass a test can change the test instead of fixing the logic (or vice versa)—so "all green" doesn't guarantee the system actually matches intent, especially early in setting up a factory's checks. A sharper example: being asked to add GitHub as an auth provider, and the agent silently dropping an existing provider because the UI "only had room for three"—exactly the kind of subtle drift checks must be shaped to catch (*"When green is misleading"*).
    
- **Security for untrusted-input factories:** A factory reading untrusted input (a GitHub issue, a Slack message) is exposed to adversarial content and supply-chain-style attacks; Vercel's approach—running agents in isolated sandboxes holding only the secrets a given task needs—limits what a compromised run can reach, as one layer of a layered defense (*"When green is misleading"*).
    

### 5. Deciding What Deserves to Exist

- **Reviving old projects raises the same judgment question, not a new one:** Agents make it trivial to finish long-abandoned weekend projects (get it building again, patch dependencies/vulnerabilities, add missing tests, modernize the UI stack)—but doing so still surfaces the human question of whether the project deserves to exist, who it's for, and whether it's worth maintaining once shipped, even to five users (*"Which old projects deserve another life?"*).
    

### 6. The 82-Minute Factory Run (a Concrete Worked Example)

- **Reference setup:** Osmani built a public `Factory` repository plus a demo app/workshop based on a long-running movies-app demo (TMDB-backed), tasked with implementing favorites, search, and a dark theme (*"What happened when I built a sample one"*).
    
- **Verification time dwarfs implementation time:** Individual tasks that "should" take 10–20 minutes stretched to 2–4x longer once verification, retries, browser checks, and human review were included—and this additional time caught real problems he likely wouldn't have caught from a one-shot implementation. Relevant metrics to track: cost per merged PR, and code shelf-life as a comprehension-debt proxy (*"What happened when I built a sample one"*).
    
- **Not all delay is useful:** Distinguish delay that's actually catching problems from pure factory overhead—a factory that runs lots of checks nobody finds valuable isn't automatically a high-quality one; study which repeated checks are irrelevant, noisy, vs. genuinely making the system safer (*"What happened when I built a sample one"*).
    

### 7. A Verification Budget

- **Tiered checks by cost, like a performance budget:** Fast checks (linting, type checking) run early and often; heavier, higher-value checks (full test suite, mutation testing, browser testing, security checks) run closer to draft-PR time. Don't replace real tests with summaries—budget for both speed and rigor rather than trading one for the other (*"A verification budget"*).
    

### 8. Run Outcomes and Their Hidden Cost

- **Vercel's four-state run taxonomy:** Every agent run is marked **success**, **flawed**, **blocked**, or **manual**—only "success" ships; the rest re-enter the system. "Flawed" = wrong thing implemented or missing context (mechanical fix); "blocked" = missing environment/credential (mechanical fix); "manual" = a boundary the factory isn't allowed to cross yet (a trust issue, not a mechanical one) (*"When a run doesn't ship"*).
    
- **Taxonomy alone hides cost:** In his own TMDB-app factory run, the "quick finder" feature (no rejections) took 7 minutes, while "favorites" (two rejections plus a human decision mid-flow) took 56 minutes on the *same* factory—arguing for pairing the success/flawed/blocked/manual taxonomy with per-stage timing, so you know not just that a run came back flawed but what finding that out actually cost. He also flags a handoff gap in his own sample: the factory correctly moved a stuck issue to `factory:needs-info`, but there was no clear place to put the human's answer—a manual run isn't finished when the factory stops, but when the human knows what to do next (*"When a run doesn't ship"*).
    

### 9. Autonomy Is Not a Single Setting

- **Verification buys trust, which buys autonomy:** Once a non-trivial change has passed solid checks and been hand-verified, the next similar task in that project can reasonably be given more autonomy. Verification should scale with risk, aiming for the best signal-to-noise ratio rather than an ever-growing generic checklist (*"Autonomy is not a single setting"*).
    

### 10. The Feature He Had to Relearn

- **Green tests ≠ understood system:** Osmani merged a "favoriting" feature after its tests passed and a quick manual browser check looked fine. Returning days later to make a small UI tweak, he found he could no longer explain how the feature actually worked—his own understanding hadn't kept pace with code he'd approved. He had to rebuild his mental model from scratch, step by step, before he could safely guide the agent on the tweak (*"The feature I had to relearn"*).
    

### 11. What Parallel Work Does to Understanding

- **Parallel sessions multiply cold mental models, not just review volume:** Running 5–10 concurrent sessions means several mental models go cold while attention is elsewhere; context compaction erases the "why" behind rejected approaches, and code typically preserves a decision without preserving the reasoning behind it. His suggested mitigation: explicitly ask the agent to record its trajectory and interesting lessons about how it approached a problem—optionally committed to the repo, kept local, or shared with a team—so that reasoning survives past the session rather than relying on memory or scrollback (*"What parallel work does to understanding"*).
    

### 12. Ownership Doesn't Disappear

- **The core principle:** The percentage of code physically typed by a human may fall dramatically, but human ownership doesn't have to fall with it. Someone still chooses the problem, the architecture, the quality bar, which verification signals to trust, and when evidence is sufficient to ship—"the agent wrote it" is never an acceptable explanation when the system fails (*"Ownership doesn't disappear"*).
    
- **The actual design target for a factory:** Remove people from parts of the loop where machines genuinely produce stronger, faster, more deterministic signals; concentrate people exactly where context, taste, risk, and long-term ownership matter most. The best factories won't be defined by how completely they eliminate human involvement, but by how intelligently they place it—human judgment upstream on intent/system shape/quality bar, review focused where automated back-pressure weakens or trade-offs turn subjective, deterministic signals pushed as early and continuously as possible, and constraints tightened or relaxed deliberately as trust is earned or lost (*"Ownership doesn't disappear"*).
    

[Human judgment doesn't leave the software factory. It relocates.](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)

This article directly covers Addy Osmani's framework for where human judgment belongs in an agentic software factory: deciding whether you even need one, a verification budget and run-outcome taxonomy backed by a concrete 82-minute worked example, why cognitive bandwidth (not agent throughput) is the real constraint, and the underlying principle that ownership relocates rather than disappears as more code generation is automated.
