---
type: kg-entity
kg_id: rl-policy-improvement-theorem
entity_kind: artifact
aliases: ["Policy improvement theorem"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Policy improvement theorem

If a deterministic candidate's one-step action value under the old policy is everywhere at least the old state value, the candidate's value is everywhere at least as high.

## Outgoing

- **has constraint** Any distribution over tied maximizing actions and zero probability for submaximal actions · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-65f57eec758d|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** If qπ(s, π′(s)) ≥ vπ(s) for all s, then vπ′(s) ≥ vπ(s) for all s. · definition · condition = Deterministic action rules as stated in the theorem. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-4b5f960d9690|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **has value** qπ(s,π′(s))≥vπ(s) ∀s ⇒ vπ′(s)≥vπ(s) ∀s · definition · equations = 4.6–4.9 · proof = Replace the current value with the candidate action backup, follow π′, and repeatedly apply the inequality before taking the expected full return. Strict advantage at an initial state gives strict improvement there. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-36a1dff22e24|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-a4868b262383|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has constraint** this entity · description · implementation = Avoid switching perpetually among equally good policies. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-25b75258739f|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
