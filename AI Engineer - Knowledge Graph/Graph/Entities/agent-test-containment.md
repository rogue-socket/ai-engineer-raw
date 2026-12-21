---
type: kg-entity
kg_id: agent-test-containment
entity_kind: method
aliases: ["Containment for authorized agent testing"]
tags: ["kg/method", "topic/verification", "topic/agent-safety"]
---
# Containment for authorized agent testing

Layer process isolation, restricted access, and external monitoring around bounded agent activity.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-mediated-credentials|Mediated agent credentials]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-063d15a352d5|Cyber Chaos Monkey containment]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-egress-allowlist|Agent job egress allowlist]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-58ef98749fb8|Cyber Chaos Monkey containment]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · reported · scope = Isolation and least-privilege environment, as summarized from raw technical controls. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-059fb43ea674|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm-article|Cyber Chaos Monkey]] **proposes** this entity · recommendation · scope = Design policy and enforcement before deployment to reduce the chance of out-of-scope effects. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-0869aa43e91f|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-2deeeb5dbb69|Cyber Chaos Monkey containment]]
