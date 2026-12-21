---
type: kg-entity
kg_id: rlbook-nstep-random-walk
entity_kind: experiment
aliases: ["n-step TD random-walk comparison"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# n-step TD random-walk comparison

Compares prediction error over step sizes and backup lengths in a 19-state task.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-1dc023461d75|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · reported · scope = The experiment varies horizon and step size. Intermediate horizons gave a useful trade-off in the plotted setup. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-07628a179a09|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** On the first trajectory C→D→E→right termination, one-, two-, and three-step TD move the last one, two, and three values toward 1 respectively. Figure 7.2 uses 19 nonterminal states, left reward −1, right reward +1, zero initial estimates, 100 repetitions, and RMS error across the first ten episodes. Intermediate n gave the smallest error over the tested step sizes. · illustration · example = 7.1 · figure = 7.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-198db7a082d1|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **runs in** this entity · observation · scope = The reported 19-state random-walk comparison with n-step methods. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8ee6da40bf60|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **runs in** this entity · observation · metric = RMS error over the first ten episodes and all 19 states. · result = Intermediate bootstrapping best for both. The λ-return is slightly better at favorable settings and high α. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-bff32d6f7823|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-642f73856196|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **runs in** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-02fb83e26755|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
