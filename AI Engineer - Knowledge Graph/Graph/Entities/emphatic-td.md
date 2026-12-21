---
type: kg-entity
kg_id: emphatic-td
entity_kind: method
aliases: ["Emphatic TD"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Emphatic TD

Reweights updates according to interest and the target policy's expected follow-on visits.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-distribution-mismatch|Off-policy update distribution mismatch]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-7633953a1c9f|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** Sutton, Mahmood and White 2016 · reported · convergence references = Yu (2015, 2016), Yu et al. (2017), Hallak et al. (2015, 2016). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-ae305ff647e0|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** δₜ = Rₜ₊₁ + γv̂(Sₜ₊₁,wₜ) − v̂(Sₜ,wₜ); wₜ₊₁ = wₜ + αMₜρₜδₜ∇v̂(Sₜ,wₜ) · definition · scope = One-step episodic state prediction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-28741cd20614|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-5d78a0655ed9|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c0d1f0dfca5|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **evaluates** this entity · observation · condition = Expected updates, constant interest of one, α = 0.03 · outcome = Expected value error converges to zero. Sampled runs were omitted because of very high variance in this counterexample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-df29210ead84|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **evaluates** this entity · observation · metric = Expected root value error and expected parameter trajectory versus sweeps. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-b96bf69f74b6|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-emphatic-td-2016|Sutton, Mahmood and White 2016 emphatic temporal difference paper]] **contains** this entity · reported · publication = JMLR 17(73), pages 1–29 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-5c2c3e6f86bf|Sutton and Barto · References (PDF 503–540)]]
