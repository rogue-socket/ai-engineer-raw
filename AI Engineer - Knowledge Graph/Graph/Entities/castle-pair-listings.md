---
type: kg-entity
kg_id: castle-pair-listings
entity_kind: step
aliases: ["Select contrastive listing pair"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Select contrastive listing pair

Choose a booked listing and sample a viewed unbooked alternative from the session.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/deidentified-airbnb-booking-sessions|De-identified booking sessions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-de314bfa2e50|CASTLE: Training Natural Language Search Before the First Real Query]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/castle-generate-query|Generate distinguishing search query]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-2c526d47fb54|CASTLE: Training Natural Language Search Before the First Real Query]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-listing-pair|Contrastive listing pair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-4b6cc8024d9b|CASTLE: Training Natural Language Search Before the First Real Query]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/implicit-booking-preference|Implicit booking preference]] · description · positive = Booked listing · negative = Randomly sampled from viewed but not booked alternatives · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-b14b18422b88|CASTLE: Training Natural Language Search Before the First Real Query]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/castle|CASTLE]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/airbnb-castle-2026#^a-74b17ff5aba8|CASTLE: Training Natural Language Search Before the First Real Query]]
