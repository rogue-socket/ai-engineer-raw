---
type: kg-entity
kg_id: n-step-td
entity_kind: process
aliases: ["n-step TD prediction"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# n-step TD prediction

Use an n-step sampled prefix and bootstrap only if the episode extends past the horizon.

## Outgoing

- **has constraint** First update waits n steps; the last delayed updates are flushed after an episode terminates. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b04ae8feebb0|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-d98febaa08a4|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-2d28fc26df4b|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-19bd62cfa333|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Store states and rewards, optionally modulo n+1. At clock t update τ=t−n+1 if eligible. Sum rewards through min(τ+n,T) and add the bootstrap only for τ+n<T. Stop when τ=T−1. · description · listing = n-step TD · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-7af6cd0348b4|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Vₜ₊ₙ(Sₜ) = Vₜ₊ₙ₋₁(Sₜ)+α[Gₜ:ₜ₊ₙ−Vₜ₊ₙ₋₁(Sₜ)] · definition · equation = 7.2 · timing = Only the eligible state changes. Finish pending updates after termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-30c30a11e061|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-fd3782148b5a|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-e3ea8ea39cae|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-0814bd2089c4|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-nstep-error-reduction|n-step return error reduction]] **supports** this entity · description · scope = Under appropriate technical conditions n-step TD converges to correct predictions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-20f2cc0988d5|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e55525546d18|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-1dc023461d75|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] **evaluates** this entity · reported · scope = The experiment varies horizon and step size. Intermediate horizons gave a useful trade-off in the plotted setup. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-07628a179a09|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
