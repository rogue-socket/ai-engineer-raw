---
type: kg-entity
kg_id: rl-offline-lambda-return
entity_kind: method
aliases: ["Offline λ-return update"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Offline λ-return update

After the episode, uses each completed λ-return as a semi-gradient target.

## Outgoing

- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · scope = The reported 19-state random-walk comparison with n-step methods. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8ee6da40bf60|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-5c1bcda91272|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · description · view = At each state, look forward to the rewards and successor states needed for the update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e9f0cfd284bb|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c63573042a7b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-cc93ec16b558|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **compares** this entity · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-7a18d126c963|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
