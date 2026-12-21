---
type: kg-entity
kg_id: gradient-td
entity_kind: method
aliases: ["Gradient-TD family"]
tags: ["kg/method", "topic/rl-function-approximation"]
---
# Gradient-TD family

Use stochastic gradient methods for projected Bellman-error objectives under suitable off-policy conditions.

## Outgoing

- **has value** Gradient-TD uses true stochastic-gradient updates on projected Bellman error. Linear least-squares methods can find the same fixed point with quadratic computation. Gradient-TD seeks robust convergence with linear per-step work. · description · section = 11.7 introduction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-d1873509636a|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Sutton, Szepesvári and Maei 2009b · reported · developments = The textbook highlights Sutton et al. 2009a and Mahmood et al. 2014 and notes proximal TD extensions by Mahadevan et al. 2014. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-df624a452672|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-3f9b8f90c2f3|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] · description · scope = Only the opening derivation lands inside the requested PDF page range. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-3350705c3c11|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] · description · scope = Gradient methods seek linear per-step cost in the parameter count. The book compares them with quadratic-cost least-squares methods and reports a rough doubling of compute relative to semi-gradient methods. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-7e0ee1815e33|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · scope = In the linear case, the PBE is zero at the TD fixed point under the chapter's solvable conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-2bc7d1a6b064|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gq-lambda|GQ(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-f592000dcf33|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-18389ede5fb7|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hybrid-gradient-td|Hybrid TD correction]] **uses** this entity · description · scope = Gradient-TD-like when target and behavior differ; semi-gradient-like on agreement. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8c3713eea6bb|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-gradient-td-2009|Sutton et al. 2009 fast gradient-descent methods]] **contains** this entity · reported · publication = ICML 26, pages 993–1000 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-387ca779cb9c|Sutton and Barto · References (PDF 503–540)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-1ac227b02127|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
