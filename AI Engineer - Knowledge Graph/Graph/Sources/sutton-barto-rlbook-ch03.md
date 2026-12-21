---
type: kg-source
kg_id: sutton-barto-rlbook-ch03
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: a5c0024b2d7bcdc570cc4fdc908af4068748eec0a8868175135b2c126d12dc7a
summary_sha256: 89add4e0457427deb8fee03a84856ddc8a145e9caa47c1c9ed4dabd1f2e67e94
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-environments"]
source_url: null
published: "2018"
---
# Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF pages 69–94]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-842f25609bf7
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r20|r20]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] ^a-d80ad8fe5959
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-markov-property|Markov property for control]] · definition · [[#Evidence r35|r35]] [[#Evidence r60|r60]] ^a-fff79ed5adda
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** p(s′,r given s,a) = Pr(S(t+1)=s′ and R(t+1)=r given S(t)=s and A(t)=a) · definition · [[#Evidence r20|r20]] [[#Evidence r35|r35]] ^a-5fcc1ac21231
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · description · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r08|r08]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] ^a-54bad32c3410
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · description · [[#Evidence r17|r17]] ^a-1d296ac85452
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · description · [[#Evidence r20|r20]] [[#Evidence r35|r35]] ^a-2dc107ea3522
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · description · [[#Evidence r08|r08]] [[#Evidence r17|r17]] ^a-b2a11a0cabbc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · description · [[#Evidence r17|r17]] ^a-7c79522c4878
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-markov-property|Markov property for control]] · description · scope = Chapter 3 MDP abstraction. Boundary follows what the agent can change directly. · [[#Evidence r35|r35]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] ^a-ddfe8bd7dce6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] · illustration · [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r99|r99]] ^a-1c63b844305b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · illustration · [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r99|r99]] ^a-f290599e9aba
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-hypothesis|Reward hypothesis]] · description · [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r110|r110]] ^a-2fe4f28350c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[#Evidence r112|r112]] [[#Evidence r114|r114]] ^a-4e594be82153
- [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r114|r114]] ^a-e1e0538ba6d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discount-factor|Discount factor]] · definition · [[#Evidence r121|r121]] [[#Evidence r127|r127]] ^a-f864febf36b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] **has value** G(t) = R(t+1) + γG(t+1) · definition · condition = Discounted recurrence, with terminal return zero when applying it to an episode. · [[#Evidence r121|r121]] [[#Evidence r127|r127]] [[#Evidence r135|r135]] ^a-dc97ca93188e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r179|r179]] [[#Evidence r203|r203]] ^a-33a898d941bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r201|r201]] [[#Evidence r312|r312]] ^a-705850a43633
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[#Evidence r203|r203]] [[#Evidence r240|r240]] ^a-f01225740d82
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] **has value** vπ(s) = Σ_a π(a given s) Σ_{s′,r} p(s′,r given s,a)[r + γvπ(s′)] · definition · [[#Evidence r203|r203]] [[#Evidence r240|r240]] ^a-a6173b144fd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] · illustration · [[#Evidence r241|r241]] [[#Evidence r252|r252]] [[#Evidence r391|r391]] ^a-25f605819d05
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-state-value|Optimal state value]] · definition · [[#Evidence r323|r323]] [[#Evidence r333|r333]] ^a-a2a1cbdc82a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · definition · [[#Evidence r333|r333]] [[#Evidence r390|r390]] ^a-600b1c55bdac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-state-value|Optimal state value]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · definition · [[#Evidence r336|r336]] [[#Evidence r372|r372]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] ^a-01cab2a92dac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · definition · [[#Evidence r336|r336]] [[#Evidence r384|r384]] ^a-d00f3221f879
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · description · [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r390|r390]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] ^a-d76e48809d8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-approximate-optimality|Approximate optimality]] · description · [[#Evidence r453|r453]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] ^a-1dff4d8ed0c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] · description · [[#Evidence r17|r17]] ^a-c2ceb6c2d15d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] · description · [[#Evidence r08|r08]] [[#Evidence r17|r17]] ^a-0eca22aa4225
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] · description · [[#Evidence r17|r17]] ^a-d8b8d93db153
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[#Evidence r17|r17]] ^a-794f01e31629
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[#Evidence r17|r17]] ^a-f3023f926fcc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · condition = Interaction continues with the successor state. · [[#Evidence r17|r17]] ^a-d0b805aef4d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bioreactor-control|Bioreactor control example]] · illustration · [[#Evidence r69|r69]] ^a-704bf8a07257
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bioreactor-control|Bioreactor control example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · illustration · state = Sensor readings plus symbolic ingredient and target-chemical inputs · [[#Evidence r69|r69]] ^a-750e179bed70
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bioreactor-control|Bioreactor control example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = Rate of useful chemical production · actions = Temperature and stirring setpoints passed to lower-level control · [[#Evidence r69|r69]] ^a-7f1c6486bd6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pick-and-place|Pick-and-place robot example]] · illustration · [[#Evidence r70|r70]] ^a-ecaa298417e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pick-and-place|Pick-and-place robot example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · illustration · state = Current joint angles and velocities · actions = Joint motor voltages · [[#Evidence r70|r70]] ^a-7ce4d8ba56db
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pick-and-place|Pick-and-place robot example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = +1 per placement success and possible negative per-step movement jerk penalty · [[#Evidence r70|r70]] ^a-9d6c92b079e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] · illustration · [[#Evidence r145|r145]] ^a-615f79a99b15
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · condition = Each balance attempt forms an episode and each nonfailure step can receive +1 · [[#Evidence r145|r145]] ^a-11668af2e6ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] · illustration · [[#Evidence r263|r263]] [[#Evidence r335|r335]] ^a-9abda8ff5c7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = −1 per stroke until the hole · [[#Evidence r263|r263]] ^a-3673592a663e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · illustration · condition = First use the driver, then select the better club for each later stroke · [[#Evidence r335|r335]] ^a-8a0c74c8ae53
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · illustration · transitions = From A to A′ with +10 and from B to B′ with +5 · result = Multiple arrows indicate ties among optimal actions. · [[#Evidence r391|r391]] ^a-c93148f9b819
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r20|r20]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] ^a-06d20a5c9e08
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **has constraint** Finite state, action, and reward sets in the textbook’s formulation · definition · [[#Evidence r458|r458]] ^a-8bf02e09bd97
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** p(s′, r ∣ s, a) · definition · meaning = Joint probability of next state and reward conditional on current state and action · [[#Evidence r22|r22]] [[#Evidence r26|r26]] [[#Evidence r475|r475]] ^a-b9141f016b7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-boundary|Agent–environment boundary]] · description · scope = The interface may be chosen differently for each hierarchical agent and each task representation. · [[#Evidence r57|r57]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] ^a-79a65b91e78c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · illustration · alternative = Negative unit reward at failure, zero otherwise, with discounted return · [[#Evidence r146|r146]] ^a-0d544ad27da7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-hypothesis|Reward hypothesis]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · scope = Convey the goal through a cumulative scalar signal. · [[#Evidence r103|r103]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] ^a-bee31ea1b543
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · illustration · [[#Evidence r93|r93]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] ^a-9d7e9ed855ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] · illustration · [[#Evidence r83|r83]] [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-213b63cc3bc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has constraint** High: search, wait. Low: search, wait, recharge. · illustration · [[#Evidence r83|r83]] [[#Evidence r93|r93]] ^a-31283a45c692
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tabular-representation|Tabular value representation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · description · [[#Evidence r448|r448]] [[#Evidence r449|r449]] ^a-62c22b0360cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-approximate-optimality|Approximate optimality]] · description · constraint = Too many states for one estimate per state. Rarely visited states may have less effect on achieved return. · [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] ^a-2572232ef753
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** α · illustration · quantity = Transition probability · state = high · action = search · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-6589aad2df4c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** r_search · illustration · quantity = Expected reward given transition · state = high · action = search · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-e4b9f1db4bc5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 1−α · illustration · quantity = Transition probability · state = high · action = search · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-856ce6c3dc90
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** r_search · illustration · quantity = Expected reward given transition · state = high · action = search · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-bd444f2fd99f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 1−β · illustration · quantity = Transition probability · state = low · action = search · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-94fd9789b48c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** -3 · illustration · quantity = Expected reward given transition · state = low · action = search · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-12f0a397032c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** β · illustration · quantity = Transition probability · state = low · action = search · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-2ce1cc7d0272
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** r_search · illustration · quantity = Expected reward given transition · state = low · action = search · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-d4568d199b11
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 1 · illustration · quantity = Transition probability · state = high · action = wait · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-8d4120c7b438
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** r_wait · illustration · quantity = Expected reward given transition · state = high · action = wait · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-37225a563841
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 0 · illustration · quantity = Transition probability · state = high · action = wait · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-c0e61c91395a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 0 · illustration · quantity = Transition probability · state = low · action = wait · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-1f9f18cd1ab0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 1 · illustration · quantity = Transition probability · state = low · action = wait · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-56d2f8b2b915
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** r_wait · illustration · quantity = Expected reward given transition · state = low · action = wait · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-28bc19b03948
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 1 · illustration · quantity = Transition probability · state = low · action = recharge · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-59c594c4e355
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 0 · illustration · quantity = Expected reward given transition · state = low · action = recharge · next state = high · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-5035229e1f7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **has value** 0 · illustration · quantity = Transition probability · state = low · action = recharge · next state = low · [[#Evidence r93|r93]] [[#Evidence r96|r96]] ^a-0316eec2b6cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · illustration · states = High and low battery charge · agent = High-level can-search decisions · environment detail = Office, sensors and arm with a gripper and onboard collection bin · [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r83|r83]] ^a-e3b133d614ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · can collected = 1 · battery depletion = -3 · wait reward = r_wait · search reward = r_search > r_wait unless depleted · recharge reward = 0 · [[#Evidence r82|r82]] [[#Evidence r83|r83]] ^a-e6968e89b0a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-rescue|Battery depletion and rescue]] · illustration · condition = Search while low depletes the battery with probability 1−β. · [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r86|r86]] ^a-68131ec5f38b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-recycling-robot-dynamics|Recycling robot transition table]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mdp-transition-graph|MDP transition graph]] · illustration · graph = A state points to each available action. For any state and action, outgoing arrows to possible next states carry probability and conditional expected reward. · [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r99|r99]] ^a-7f042f85cdf7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mdp-transition-graph|MDP transition graph]] **has constraint** Outgoing probabilities from each state–action node sum to 1. · definition · [[#Evidence r99|r99]] ^a-cbd7994c85e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-trajectory|Agent–environment trajectory]] · definition · alternation = The agent receives state and reward, selects an action and the environment responds with the following state and reward. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r27|r27]] ^a-5677dab57060
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-trajectory|Agent–environment trajectory]] **has value** S₀, A₀, R₁, S₁, A₁, R₂, S₂, A₂, R₃, … · definition · equation = 3.1 · [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-b470e205b0ac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** p(s′,r ∣ s,a) = Pr{Sₜ=s′, Rₜ=r ∣ Sₜ₋₁=s, Aₜ₋₁=a} · definition · equation = 3.2 · scope = Current-model convention labels reward from Aₜ as Rₜ₊₁. · [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r26|r26]] ^a-fcb1a1f14a0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** Σ_s′ Σ_r p(s′,r ∣ s,a) = 1 · definition · equation = 3.3 · domain = Every state s and each available action a · [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] ^a-9b99603c013e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** p(s′ ∣ s,a) = Σ_r p(s′,r ∣ s,a) · definition · equation = 3.4 · [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] ^a-fa0e2a59f21b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** r(s,a) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a] = Σ_r r Σ_s′ p(s′,r ∣ s,a) · definition · equation = 3.5 · [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] ^a-9c445ac1fa04
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] **has value** r(s,a,s′) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a, Sₜ=s′] = Σ_r r p(s′,r ∣ s,a) / p(s′ ∣ s,a) · definition · equation = 3.6 · domain = Next state with positive probability under the state–action pair · [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] ^a-09e19420e1eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] **has value** Gₜ = Σ_{k=0}^∞ γᵏ Rₜ₊ₖ₊₁ · definition · equation = 3.8 · condition = For bounded rewards and γ<1, the infinite series has a finite value. γ=0 considers only immediate reward. · [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] ^a-b0b59bc734d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] **has value** Gₜ = Rₜ₊₁ + γGₜ₊₁ · definition · equation = 3.9 · condition = At terminal time T, G_T=0. · [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] ^a-ac59f1bdc2e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] **has value** Gₜ = 1/(1−γ) · definition · equation = 3.10 · condition = Every subsequent reward is +1 and γ<1. · [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] ^a-dcf0733b5bf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **has value** v_π(s) = E_π[Gₜ ∣ Sₜ=s] · definition · equation = 3.12 · condition = The continuation policy is π; terminal state value is zero. · [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] ^a-1a4a166e9c98
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] **has value** q_π(s,a) = E_π[Gₜ ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.13 · condition = Take the specified action first and then follow π. · [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] ^a-2be74bcbe9bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] **has value** v_π(s) = Σ_a π(a∣s) Σ_{s′,r} p(s′,r∣s,a)[r+γv_π(s′)] · definition · equation = 3.14 · [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] ^a-13f35799726f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-backup-diagram|Expected policy backup diagram]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · illustration · graphic = Open circles denote state nodes, solid circles state–action pairs. · [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] ^a-6e12c54434ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-action-exercises|State and action value backup exercises]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · illustration · task = Express v_π as an expectation of q_π over π and then as an explicit sum. · [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r328|r328]] ^a-f432943c1bb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-action-exercises|State and action value backup exercises]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] · illustration · task = Express q_π as the expected next reward plus discounted successor value, then expand with transition probabilities. · [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r328|r328]] ^a-58a09b57a334
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-state-value|Optimal state value]] **has value** v_*(s) = max_π v_π(s) · definition · equation = 3.15 · scope = All optimal policies share this value even when more than one policy is optimal. · [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] ^a-a82208ecb89d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **has value** q_*(s,a) = max_π q_π(s,a) · definition · equation = 3.16 · [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] ^a-4745708a9686
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **has value** q_*(s,a) = E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.17 · [[#Evidence r333|r333]] [[#Evidence r334|r334]] ^a-2d48425fa27f
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has value** v_*(s) = max_a E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a] · definition · equation = 3.18 · [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] ^a-74ffd58135f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has value** v_*(s) = max_a Σ_{s′,r} p(s′,r∣s,a)[r+γv_*(s′)] · definition · equation = 3.19 · [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] ^a-9ea8831f0fd4
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has value** q_*(s,a) = Σ_{s′,r} p(s′,r∣s,a)[r+γ max_a′ q_*(s′,a′)] · definition · equation = 3.20 · [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] ^a-4a31d219977b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimality-backup-diagram|Optimality backup diagram]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · illustration · diagram = v_* diagram maximizes at the root. q_* diagram first averages possible successor outcomes and maximizes over actions at each successor. · [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r387|r387]] ^a-6d2247453505
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · definition · condition = If v_* is known, the policy assigns probability only to actions that attain the Bellman maximum. · [[#Evidence r385|r385]] [[#Evidence r386|r386]] ^a-aa93e47cf462
- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **has value** Agent, environment, and action correspond to controller, plant, and control signal. The book emphasizes discrete time and can use a common action set A when available actions agree. · description · [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r68|r68]] ^a-660c93d44406
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-hypothesis|Reward hypothesis]] **has value** Reward specifies the goal; prior knowledge can instead inform initial values or policy. Episodes are also called trials. · description · [[#Evidence r104|r104]] [[#Evidence r110|r110]] [[#Evidence r116|r116]] ^a-86518e455401
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] **has value** Gₜ=Σₖ₌ₜ₊₁ᵀγᵏ⁻ᵗ⁻¹Rₖ · definition · equations = 3.7 and 3.11 · scope = Undiscounted finite episodes or convergent discounted continuing tasks. Time restarts each episode; episode index is often suppressed. · [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r174|r174]] ^a-ba98a4efc2ff
- [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-absorbing-terminal-state|Absorbing terminal state]] · illustration · example = Three +1 rewards then a zero-reward self-loop give the same finite or infinite total. · [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] ^a-3247bb4537ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-pole-balancing|Pole-balancing example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · illustration · example = +1 per successful step until terminal failure versus a continuing −1 failure reward with reset. · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r155|r155]] ^a-d3a70e62afc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **has value** Average sampled returns for vπ or qπ. A large state set calls for approximation with fewer parameters; the discounted value uniquely solves the Bellman expectation equation. · description · [[#Evidence r198|r198]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r240|r240]] ^a-d091ca87cc7c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · illustration · figure = 3.2 · scope = Four equiprobable cardinal moves, γ=.9. Boundary attempts stay in place for −1; A sends to A′ for +10 and B to B′ for +5. · [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r258|r258]] ^a-21aff96a51f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **has value** [[3.3, 8.8, 4.4, 5.3, 1.5], [1.5, 3, 2.3, 1.9, 0.5], [0.1, 0.7, 0.7, 0.4, -0.4], [-1, -0.4, -0.4, -0.6, -1.2], [-1.9, -1.3, -1.2, -1.4, -2]] · observation · quantity = Random-policy value grid · discount = 0.9 · [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r258|r258]] ^a-c9fce0157ce4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-golf|Golf club-selection example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · illustration · figure = 3.3 · scope = Each stroke costs one. Putt-only value is 0 in the hole, −1 on the green, −∞ in sand; farther contours count required strokes. First use the driver and then follow optimal play when evaluating q*. · [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r304|r304]] ^a-8dd8f1d2ce24
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · description · scope = Knowing q* avoids successor search at selection. Exact solving requires suitable representation, dynamics and computation. Approximate planning, DP and sampled learning relax requirements. · [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r453|r453]] ^a-860a7c7f2e47
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gridworld-mdp|Sutton and Barto gridworld MDP]] **has value** [[22, 24.4, 22, 19.4, 17.5], [19.8, 22, 19.8, 17.8, 16], [17.8, 19.8, 17.8, 16, 14.4], [16, 17.8, 16, 14.4, 13], [14.4, 16, 14.4, 13, 11.7]] · observation · figure = 3.5 · quantity = Illustrated optimal value. Multiple pictured arrows are tied optimal actions. · [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r418|r418]] ^a-e35674c58a1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-recycling-robot|Sutton and Barto recycling robot]] **has value** v*(h)=max{r_s+γ[αv*(h)+(1−α)v*(l)], r_w+γv*(h)}; v*(l)=max{βr_s−3(1−β)+γ[(1−β)v*(h)+βv*(l)], r_w+γv*(l), γv*(h)} · definition · example = 3.9 · scope = Unique joint solution for 0≤γ<1 and probabilities α,β in [0,1]. · [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] ^a-7b1dc9a1a9f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **has value** The policy selects actions, environment supplies state and reward, and expected return defines value. Optimality guides practical approximation. · description · [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] ^a-9364cd04fc94
- [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] **has value** Sequential decisions under uncertainty are tied to stochastic optimal control. The cited RL history starts with Andreae and Witten. Episodic and continuing interaction differ from the classification by finite, indefinite, or infinite objectives. · reported · [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r474|r474]] [[#Evidence r476|r476]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] ^a-e1e9bbc46965
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **has value** Examples and definitions are attributed to Ungar, Miller and Williams for bioreactors, Connell for recycling robot, Littman for reward hypothesis, Michie and Chambers and Barto et al. for balancing, and the cited contributor for golf. · reported · [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r482|r482]] [[#Evidence r489|r489]] ^a-77641b50c7b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/hamilton-jacobi-bellman-equation|Hamilton–Jacobi–Bellman equation]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · reported · history = Bellman popularized the discrete equation. Watkins popularized Q functions in RL; Shannon discussed earlier move evaluation. · [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] ^a-83a6b9d67151
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Construct three MDP representations and test their limits. · description · exercise = 3.1 · [[#Evidence r71|r71]] [[#Evidence r72|r72]] ^a-e09433079e84
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Assess if MDPs can represent every goal-directed task. · description · exercise = 3.2 · [[#Evidence r73|r73]] [[#Evidence r74|r74]] ^a-906f6a2b02a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Compare boundaries for driving at commands, tire forces and muscle activity. · description · exercise = 3.3 · [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] ^a-037af75d4cb1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Tabulate all nonzero recycling joint outcomes. · description · exercise = 3.4 · [[#Evidence r100|r100]] ^a-e1f022e17518
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Adapt normalization for episodic MDPs. · description · exercise = 3.5 · [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-023aaa4fcf80
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Contrast episodic and continuing discounted failure penalties. · description · exercise = 3.6 · [[#Evidence r147|r147]] ^a-c1b09e842923
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Explain why +1 only upon escape fails to reward speed. · description · exercise = 3.7 · [[#Evidence r148|r148]] [[#Evidence r149|r149]] ^a-e5a52e672a2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Calculate five-step episode returns backward with γ=.5. · description · exercise = 3.8 · [[#Evidence r150|r150]] [[#Evidence r151|r151]] ^a-cf00454ea414
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Compute returns for an initial 2 then sevens with γ=.9. · description · exercise = 3.9 · [[#Evidence r152|r152]] [[#Evidence r153|r153]] ^a-d24c3580adf2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Prove the geometric-series equality. · description · exercise = 3.10 · [[#Evidence r154|r154]] ^a-2e6935cdc420
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Compute next reward expectation using π and joint p. · description · exercise = 3.11 · [[#Evidence r178|r178]] [[#Evidence r179|r179]] ^a-bcbe18329387
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Express vπ using qπ and π. · description · exercise = 3.12 · [[#Evidence r197|r197]] ^a-4bbb70e31b85
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Express qπ using vπ and p. · description · exercise = 3.13 · [[#Evidence r198|r198]] ^a-fb6a656402a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Check the center gridworld backup with rounded neighbor values. · description · exercise = 3.14 · [[#Evidence r256|r256]] [[#Evidence r257|r257]] ^a-ee97c4eea921
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Find the constant value shift caused by translating continuing rewards. · description · exercise = 3.15 · [[#Evidence r260|r260]] ^a-2fe7bf5cd0e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Test the effect of a constant reward shift on variable episode lengths. · description · exercise = 3.16 · [[#Evidence r261|r261]] [[#Evidence r262|r262]] ^a-96817c93776f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Derive action-value expectation recursion using the depicted p and π branches. · description · exercise = 3.17 · [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] ^a-4847d71c768c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Draw optimal state value on the golf course. · description · exercise = 3.20 · [[#Evidence r430|r430]] ^a-544040337a12
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Draw optimal action value for using putter first. · description · exercise = 3.21 · [[#Evidence r431|r431]] [[#Evidence r432|r432]] ^a-e947dd619cfe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Compare the illustrated two deterministic continuing policies at γ=0, .9, and .5. · description · exercise = 3.22 · [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] ^a-bcb446d98f4c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Derive the recycling optimal action Bellman equation. · description · exercise = 3.23 · [[#Evidence r437|r437]] ^a-4e8115970ad8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Derive the best gridworld value shown as 24.4. · description · exercise = 3.24 · [[#Evidence r438|r438]] ^a-a37b835f42be
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Express optimal greedy policy using q*. · description · exercise = 3.25 · [[#Evidence r439|r439]] ^a-ec04f1cecd79
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Give a greedy rule from v* and dynamics. · description · exercise = 3.26 · [[#Evidence r440|r440]] ^a-8ba96e4ede85
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Relate optimal state and action values. · description · exercise = 3.27 · [[#Evidence r441|r441]] ^a-40b42bccc2b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Write the action optimum using the state optimum. · description · exercise = 3.28 · [[#Evidence r442|r442]] ^a-50dce9e5d5b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-exercises|Finite MDP exercises]] **has value** Rewrite four Bellman equations using separate transition probability and expected reward. · description · exercise = 3.29 · [[#Evidence r443|r443]] [[#Evidence r444|r444]] ^a-1931c88be1c0

## Coverage

- r01 · Raw 5–7 · PDF page 69 · book page 47 · b01 · [[#Evidence r01|evidence]] for [[#^a-842f25609bf7|a-842f25609bf7]]
- r02 · Raw 11–14 · PDF page 69 · book page 47 · b02 · navigation · Chapter, section, or bibliography heading.
- r03 · Raw 18–30 · PDF page 69 · book page 47 · b03 · [[#Evidence r03|evidence]] for [[#^a-842f25609bf7|a-842f25609bf7]] [[#^a-d80ad8fe5959|a-d80ad8fe5959]] [[#^a-06d20a5c9e08|a-06d20a5c9e08]]
- r04 · Raw 34–43 · PDF page 69 · book page 47 · b04 · [[#Evidence r04|evidence]] for [[#^a-d80ad8fe5959|a-d80ad8fe5959]] [[#^a-06d20a5c9e08|a-06d20a5c9e08]]
- r05 · Raw 47–50 · PDF page 69 · book page 47 · b05 · [[#Evidence r05|evidence]] for [[#^a-54bad32c3410|a-54bad32c3410]]
- r06 · Raw 54–59 · PDF page 69 · book page 47 · b06 · [[#Evidence r06|evidence]] for [[#^a-54bad32c3410|a-54bad32c3410]]
- r07 · Raw 63–66 · PDF page 70 · book page 48 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 70–74 · PDF page 70 · book page 48 · b02 · [[#Evidence r08|evidence]] for [[#^a-54bad32c3410|a-54bad32c3410]] [[#^a-b2a11a0cabbc|a-b2a11a0cabbc]] [[#^a-0eca22aa4225|a-0eca22aa4225]] [[#^a-5677dab57060|a-5677dab57060]]
- r09 · Raw 78–80 · PDF page 70 · book page 48 · b03 · [[#Evidence r09|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r10 · Raw 84–86 · PDF page 70 · book page 48 · b04 · [[#Evidence r10|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r11 · Raw 90–92 · PDF page 70 · book page 48 · b05 · [[#Evidence r11|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r12 · Raw 96–99 · PDF page 70 · book page 48 · b06 · [[#Evidence r12|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r13 · Raw 103–106 · PDF page 70 · book page 48 · b07 · [[#Evidence r13|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r14 · Raw 110–113 · PDF page 70 · book page 48 · b08 · [[#Evidence r14|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r15 · Raw 117–119 · PDF page 70 · book page 48 · b09 · [[#Evidence r15|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r16 · Raw 123–125 · PDF page 70 · book page 48 · b10 · [[#Evidence r16|evidence]] for [[#^a-54bad32c3410|a-54bad32c3410]] [[#^a-5677dab57060|a-5677dab57060]]
- r17 · Raw 129–135 · PDF page 70 · book page 48 · b11 · [[#Evidence r17|evidence]] for [[#^a-54bad32c3410|a-54bad32c3410]] [[#^a-1d296ac85452|a-1d296ac85452]] [[#^a-b2a11a0cabbc|a-b2a11a0cabbc]] [[#^a-7c79522c4878|a-7c79522c4878]] [[#^a-c2ceb6c2d15d|a-c2ceb6c2d15d]] [[#^a-0eca22aa4225|a-0eca22aa4225]] [[#^a-d8b8d93db153|a-d8b8d93db153]] [[#^a-794f01e31629|a-794f01e31629]] [[#^a-f3023f926fcc|a-f3023f926fcc]] [[#^a-d0b805aef4d2|a-d0b805aef4d2]] [[#^a-5677dab57060|a-5677dab57060]] [[#^a-b470e205b0ac|a-b470e205b0ac]]
- r18 · Raw 139–141 · PDF page 70 · book page 48 · b12 · [[#Evidence r18|evidence]] for [[#^a-5677dab57060|a-5677dab57060]] [[#^a-b470e205b0ac|a-b470e205b0ac]]
- r19 · Raw 145–148 · PDF page 70 · book page 48 · b13 · [[#Evidence r19|evidence]] for [[#^a-5677dab57060|a-5677dab57060]] [[#^a-b470e205b0ac|a-b470e205b0ac]]
- r20 · Raw 152–159 · PDF page 70 · book page 48 · b14 · [[#Evidence r20|evidence]] for [[#^a-d80ad8fe5959|a-d80ad8fe5959]] [[#^a-5fcc1ac21231|a-5fcc1ac21231]] [[#^a-2dc107ea3522|a-2dc107ea3522]] [[#^a-06d20a5c9e08|a-06d20a5c9e08]] [[#^a-fcb1a1f14a0a|a-fcb1a1f14a0a]]
- r21 · Raw 163–167 · PDF page 70 · book page 48 · b15 · [[#Evidence r21|evidence]] for [[#^a-fcb1a1f14a0a|a-fcb1a1f14a0a]]
- r22 · Raw 171–177 · PDF page 70 · book page 48 · b16 · [[#Evidence r22|evidence]] for [[#^a-b9141f016b7b|a-b9141f016b7b]] [[#^a-fcb1a1f14a0a|a-fcb1a1f14a0a]]
- r23 · Raw 181–184 · PDF page 70 · book page 48 · b17 · [[#Evidence r23|evidence]] for [[#^a-660c93d44406|a-660c93d44406]]
- r24 · Raw 188–191 · PDF page 70 · book page 48 · b18 · [[#Evidence r24|evidence]] for [[#^a-660c93d44406|a-660c93d44406]]
- r25 · Raw 195–198 · PDF page 70 · book page 48 · b19 · [[#Evidence r25|evidence]] for [[#^a-660c93d44406|a-660c93d44406]]
- r26 · Raw 202–206 · PDF page 70 · book page 48 · b20 · [[#Evidence r26|evidence]] for [[#^a-b9141f016b7b|a-b9141f016b7b]] [[#^a-fcb1a1f14a0a|a-fcb1a1f14a0a]]
- r27 · Raw 210–210 · PDF page 70 · book page 48 · visual evidence · [[#Evidence r27|evidence]] for [[#^a-5677dab57060|a-5677dab57060]]
- r28 · Raw 214–217 · PDF page 71 · book page 49 · b01 · navigation · Running heading or folio retained at its original page.
- r29 · Raw 221–224 · PDF page 71 · book page 49 · b02 · [[#Evidence r29|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r30 · Raw 228–231 · PDF page 71 · book page 49 · b03 · [[#Evidence r30|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r31 · Raw 235–237 · PDF page 71 · book page 49 · b04 · [[#Evidence r31|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r32 · Raw 241–243 · PDF page 71 · book page 49 · b05 · [[#Evidence r32|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r33 · Raw 247–249 · PDF page 71 · book page 49 · b06 · [[#Evidence r33|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r34 · Raw 253–255 · PDF page 71 · book page 49 · b07 · [[#Evidence r34|evidence]] for [[#^a-9b99603c013e|a-9b99603c013e]]
- r35 · Raw 259–270 · PDF page 71 · book page 49 · b08 · [[#Evidence r35|evidence]] for [[#^a-d80ad8fe5959|a-d80ad8fe5959]] [[#^a-fff79ed5adda|a-fff79ed5adda]] [[#^a-5fcc1ac21231|a-5fcc1ac21231]] [[#^a-2dc107ea3522|a-2dc107ea3522]] [[#^a-ddfe8bd7dce6|a-ddfe8bd7dce6]] [[#^a-06d20a5c9e08|a-06d20a5c9e08]] [[#^a-9b99603c013e|a-9b99603c013e]]
- r36 · Raw 274–278 · PDF page 71 · book page 49 · b09 · [[#Evidence r36|evidence]] for [[#^a-d80ad8fe5959|a-d80ad8fe5959]] [[#^a-06d20a5c9e08|a-06d20a5c9e08]] [[#^a-fa0e2a59f21b|a-fa0e2a59f21b]]
- r37 · Raw 282–285 · PDF page 71 · book page 49 · b10 · [[#Evidence r37|evidence]] for [[#^a-fa0e2a59f21b|a-fa0e2a59f21b]]
- r38 · Raw 289–292 · PDF page 71 · book page 49 · b11 · [[#Evidence r38|evidence]] for [[#^a-fa0e2a59f21b|a-fa0e2a59f21b]]
- r39 · Raw 296–298 · PDF page 71 · book page 49 · b12 · [[#Evidence r39|evidence]] for [[#^a-fa0e2a59f21b|a-fa0e2a59f21b]]
- r40 · Raw 302–304 · PDF page 71 · book page 49 · b13 · [[#Evidence r40|evidence]] for [[#^a-fa0e2a59f21b|a-fa0e2a59f21b]]
- r41 · Raw 308–310 · PDF page 71 · book page 49 · b14 · [[#Evidence r41|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r42 · Raw 314–316 · PDF page 71 · book page 49 · b15 · [[#Evidence r42|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r43 · Raw 320–322 · PDF page 71 · book page 49 · b16 · [[#Evidence r43|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r44 · Raw 326–329 · PDF page 71 · book page 49 · b17 · [[#Evidence r44|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r45 · Raw 333–336 · PDF page 71 · book page 49 · b18 · [[#Evidence r45|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r46 · Raw 340–342 · PDF page 71 · book page 49 · b19 · [[#Evidence r46|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r47 · Raw 346–348 · PDF page 71 · book page 49 · b20 · [[#Evidence r47|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r48 · Raw 352–354 · PDF page 71 · book page 49 · b21 · [[#Evidence r48|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r49 · Raw 358–360 · PDF page 71 · book page 49 · b22 · [[#Evidence r49|evidence]] for [[#^a-9c445ac1fa04|a-9c445ac1fa04]]
- r50 · Raw 364–367 · PDF page 71 · book page 49 · b23 · [[#Evidence r50|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r51 · Raw 371–373 · PDF page 71 · book page 49 · b24 · [[#Evidence r51|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r52 · Raw 377–380 · PDF page 71 · book page 49 · b25 · [[#Evidence r52|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r53 · Raw 384–387 · PDF page 71 · book page 49 · b26 · [[#Evidence r53|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r54 · Raw 391–393 · PDF page 71 · book page 49 · b27 · [[#Evidence r54|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r55 · Raw 397–399 · PDF page 71 · book page 49 · b28 · [[#Evidence r55|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r56 · Raw 403–406 · PDF page 71 · book page 49 · b29 · [[#Evidence r56|evidence]] for [[#^a-09e19420e1eb|a-09e19420e1eb]]
- r57 · Raw 410–420 · PDF page 71 · book page 49 · b30 · [[#Evidence r57|evidence]] for [[#^a-79a65b91e78c|a-79a65b91e78c]]
- r58 · Raw 424–424 · PDF page 71 · book page 49 · visual evidence · metadata · The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks.
- r59 · Raw 428–431 · PDF page 72 · book page 50 · b01 · navigation · Running heading or folio retained at its original page.
- r60 · Raw 435–442 · PDF page 72 · book page 50 · b02 · [[#Evidence r60|evidence]] for [[#^a-fff79ed5adda|a-fff79ed5adda]]
- r61 · Raw 446–455 · PDF page 72 · book page 50 · b03 · [[#Evidence r61|evidence]] for [[#^a-ddfe8bd7dce6|a-ddfe8bd7dce6]]
- r62 · Raw 459–471 · PDF page 72 · book page 50 · b04 · [[#Evidence r62|evidence]] for [[#^a-ddfe8bd7dce6|a-ddfe8bd7dce6]]
- r63 · Raw 475–483 · PDF page 72 · book page 50 · b05 · [[#Evidence r63|evidence]] for [[#^a-79a65b91e78c|a-79a65b91e78c]]
- r64 · Raw 487–497 · PDF page 72 · book page 50 · b06 · [[#Evidence r64|evidence]] for [[#^a-79a65b91e78c|a-79a65b91e78c]]
- r65 · Raw 501–505 · PDF page 72 · book page 50 · b07 · [[#Evidence r65|evidence]] for [[#^a-79a65b91e78c|a-79a65b91e78c]]
- r66 · Raw 509–509 · PDF page 72 · book page 50 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r67 · Raw 513–516 · PDF page 73 · book page 51 · b01 · navigation · Running heading or folio retained at its original page.
- r68 · Raw 520–524 · PDF page 73 · book page 51 · b02 · [[#Evidence r68|evidence]] for [[#^a-660c93d44406|a-660c93d44406]]
- r69 · Raw 528–543 · PDF page 73 · book page 51 · b03 · [[#Evidence r69|evidence]] for [[#^a-704bf8a07257|a-704bf8a07257]] [[#^a-750e179bed70|a-750e179bed70]] [[#^a-7f1c6486bd6b|a-7f1c6486bd6b]]
- r70 · Raw 547–558 · PDF page 73 · book page 51 · b04 · [[#Evidence r70|evidence]] for [[#^a-ecaa298417e1|a-ecaa298417e1]] [[#^a-7ce4d8ba56db|a-7ce4d8ba56db]] [[#^a-9d6c92b079e1|a-9d6c92b079e1]]
- r71 · Raw 562–564 · PDF page 73 · book page 51 · b05 · [[#Evidence r71|evidence]] for [[#^a-e09433079e84|a-e09433079e84]]
- r72 · Raw 568–572 · PDF page 73 · book page 51 · b06 · [[#Evidence r72|evidence]] for [[#^a-e09433079e84|a-e09433079e84]]
- r73 · Raw 576–578 · PDF page 73 · book page 51 · b07 · [[#Evidence r73|evidence]] for [[#^a-906f6a2b02a8|a-906f6a2b02a8]]
- r74 · Raw 582–585 · PDF page 73 · book page 51 · b08 · [[#Evidence r74|evidence]] for [[#^a-906f6a2b02a8|a-906f6a2b02a8]]
- r75 · Raw 589–591 · PDF page 73 · book page 51 · b09 · [[#Evidence r75|evidence]] for [[#^a-037af75d4cb1|a-037af75d4cb1]]
- r76 · Raw 595–602 · PDF page 73 · book page 51 · b10 · [[#Evidence r76|evidence]] for [[#^a-037af75d4cb1|a-037af75d4cb1]]
- r77 · Raw 606–610 · PDF page 73 · book page 51 · b11 · [[#Evidence r77|evidence]] for [[#^a-037af75d4cb1|a-037af75d4cb1]]
- r78 · Raw 614–614 · PDF page 73 · book page 51 · visual evidence · metadata · Typography and rules for prose and footnotes. The prose is anchored separately.
- r79 · Raw 618–621 · PDF page 74 · book page 52 · b01 · navigation · Running heading or folio retained at its original page.
- r80 · Raw 625–628 · PDF page 74 · book page 52 · b02 · [[#Evidence r80|evidence]] for [[#^a-1c63b844305b|a-1c63b844305b]] [[#^a-e3b133d614ee|a-e3b133d614ee]]
- r81 · Raw 632–646 · PDF page 74 · book page 52 · b03 · [[#Evidence r81|evidence]] for [[#^a-1c63b844305b|a-1c63b844305b]] [[#^a-e3b133d614ee|a-e3b133d614ee]] [[#^a-68131ec5f38b|a-68131ec5f38b]]
- r82 · Raw 650–657 · PDF page 74 · book page 52 · b04 · [[#Evidence r82|evidence]] for [[#^a-1c63b844305b|a-1c63b844305b]] [[#^a-f290599e9aba|a-f290599e9aba]] [[#^a-e6968e89b0a5|a-e6968e89b0a5]] [[#^a-68131ec5f38b|a-68131ec5f38b]]
- r83 · Raw 661–675 · PDF page 74 · book page 52 · b05 · [[#Evidence r83|evidence]] for [[#^a-1c63b844305b|a-1c63b844305b]] [[#^a-f290599e9aba|a-f290599e9aba]] [[#^a-213b63cc3bc2|a-213b63cc3bc2]] [[#^a-31283a45c692|a-31283a45c692]] [[#^a-e3b133d614ee|a-e3b133d614ee]] [[#^a-e6968e89b0a5|a-e6968e89b0a5]] [[#^a-68131ec5f38b|a-68131ec5f38b]]
- r84 · Raw 679–681 · PDF page 74 · book page 52 · b06 · [[#Evidence r84|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r85 · Raw 685–687 · PDF page 74 · book page 52 · b07 · [[#Evidence r85|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r86 · Raw 691–693 · PDF page 74 · book page 52 · b08 · [[#Evidence r86|evidence]] for [[#^a-68131ec5f38b|a-68131ec5f38b]] [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r87 · Raw 697–699 · PDF page 74 · book page 52 · b09 · [[#Evidence r87|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r88 · Raw 703–705 · PDF page 74 · book page 52 · b10 · [[#Evidence r88|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r89 · Raw 709–711 · PDF page 74 · book page 52 · b11 · [[#Evidence r89|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r90 · Raw 715–719 · PDF page 74 · book page 52 · b12 · [[#Evidence r90|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r91 · Raw 723–725 · PDF page 74 · book page 52 · b13 · [[#Evidence r91|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r92 · Raw 729–731 · PDF page 74 · book page 52 · b14 · [[#Evidence r92|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r93 · Raw 735–791 · PDF page 74 · book page 52 · b15 · [[#Evidence r93|evidence]] for [[#^a-9d7e9ed855ab|a-9d7e9ed855ab]] [[#^a-213b63cc3bc2|a-213b63cc3bc2]] [[#^a-31283a45c692|a-31283a45c692]] [[#^a-6589aad2df4c|a-6589aad2df4c]] [[#^a-e4b9f1db4bc5|a-e4b9f1db4bc5]] [[#^a-856ce6c3dc90|a-856ce6c3dc90]] [[#^a-bd444f2fd99f|a-bd444f2fd99f]] [[#^a-94fd9789b48c|a-94fd9789b48c]] [[#^a-12f0a397032c|a-12f0a397032c]] [[#^a-2ce1cc7d0272|a-2ce1cc7d0272]] [[#^a-d4568d199b11|a-d4568d199b11]] [[#^a-8d4120c7b438|a-8d4120c7b438]] [[#^a-37225a563841|a-37225a563841]] [[#^a-c0e61c91395a|a-c0e61c91395a]] [[#^a-1f9f18cd1ab0|a-1f9f18cd1ab0]] [[#^a-56d2f8b2b915|a-56d2f8b2b915]] [[#^a-28bc19b03948|a-28bc19b03948]] [[#^a-59c594c4e355|a-59c594c4e355]] [[#^a-5035229e1f7b|a-5035229e1f7b]] [[#^a-0316eec2b6cf|a-0316eec2b6cf]] [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r94 · Raw 795–797 · PDF page 74 · book page 52 · b16 · [[#Evidence r94|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r95 · Raw 801–804 · PDF page 74 · book page 52 · b17 · [[#Evidence r95|evidence]] for [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r96 · Raw 808–812 · PDF page 74 · book page 52 · b18 · [[#Evidence r96|evidence]] for [[#^a-9d7e9ed855ab|a-9d7e9ed855ab]] [[#^a-213b63cc3bc2|a-213b63cc3bc2]] [[#^a-6589aad2df4c|a-6589aad2df4c]] [[#^a-e4b9f1db4bc5|a-e4b9f1db4bc5]] [[#^a-856ce6c3dc90|a-856ce6c3dc90]] [[#^a-bd444f2fd99f|a-bd444f2fd99f]] [[#^a-94fd9789b48c|a-94fd9789b48c]] [[#^a-12f0a397032c|a-12f0a397032c]] [[#^a-2ce1cc7d0272|a-2ce1cc7d0272]] [[#^a-d4568d199b11|a-d4568d199b11]] [[#^a-8d4120c7b438|a-8d4120c7b438]] [[#^a-37225a563841|a-37225a563841]] [[#^a-c0e61c91395a|a-c0e61c91395a]] [[#^a-1f9f18cd1ab0|a-1f9f18cd1ab0]] [[#^a-56d2f8b2b915|a-56d2f8b2b915]] [[#^a-28bc19b03948|a-28bc19b03948]] [[#^a-59c594c4e355|a-59c594c4e355]] [[#^a-5035229e1f7b|a-5035229e1f7b]] [[#^a-0316eec2b6cf|a-0316eec2b6cf]] [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r97 · Raw 816–816 · PDF page 74 · book page 52 · visual evidence · [[#Evidence r97|evidence]] for [[#^a-9d7e9ed855ab|a-9d7e9ed855ab]] [[#^a-7f042f85cdf7|a-7f042f85cdf7]]
- r98 · Raw 820–823 · PDF page 75 · book page 53 · b01 · navigation · Running heading or folio retained at its original page.
- r99 · Raw 827–838 · PDF page 75 · book page 53 · b02 · [[#Evidence r99|evidence]] for [[#^a-1c63b844305b|a-1c63b844305b]] [[#^a-f290599e9aba|a-f290599e9aba]] [[#^a-7f042f85cdf7|a-7f042f85cdf7]] [[#^a-cbd7994c85e7|a-cbd7994c85e7]]
- r100 · Raw 842–848 · PDF page 75 · book page 53 · b03 · [[#Evidence r100|evidence]] for [[#^a-e1f022e17518|a-e1f022e17518]]
- r101 · Raw 852–855 · PDF page 75 · book page 53 · b04 · [[#Evidence r101|evidence]] for [[#^a-2fe4f28350c1|a-2fe4f28350c1]]
- r102 · Raw 859–866 · PDF page 75 · book page 53 · b05 · [[#Evidence r102|evidence]] for [[#^a-2fe4f28350c1|a-2fe4f28350c1]]
- r103 · Raw 870–874 · PDF page 75 · book page 53 · b06 · [[#Evidence r103|evidence]] for [[#^a-bee31ea1b543|a-bee31ea1b543]]
- r104 · Raw 878–881 · PDF page 75 · book page 53 · b07 · [[#Evidence r104|evidence]] for [[#^a-86518e455401|a-86518e455401]]
- r105 · Raw 885–895 · PDF page 75 · book page 53 · b08 · [[#Evidence r105|evidence]] for [[#^a-bee31ea1b543|a-bee31ea1b543]]
- r106 · Raw 899–903 · PDF page 75 · book page 53 · b09 · [[#Evidence r106|evidence]] for [[#^a-bee31ea1b543|a-bee31ea1b543]]
- r107 · Raw 907–911 · PDF page 75 · book page 53 · b10 · [[#Evidence r107|evidence]] for [[#^a-bee31ea1b543|a-bee31ea1b543]]
- r108 · Raw 915–915 · PDF page 75 · book page 53 · visual evidence · metadata · Typography and rules for prose and footnotes. The prose is anchored separately.
- r109 · Raw 919–922 · PDF page 76 · book page 54 · b01 · navigation · Running heading or folio retained at its original page.
- r110 · Raw 926–937 · PDF page 76 · book page 54 · b02 · [[#Evidence r110|evidence]] for [[#^a-2fe4f28350c1|a-2fe4f28350c1]] [[#^a-86518e455401|a-86518e455401]]
- r111 · Raw 941–944 · PDF page 76 · book page 54 · b03 · [[#Evidence r111|evidence]] for [[#^a-e1e0538ba6d9|a-e1e0538ba6d9]]
- r112 · Raw 948–956 · PDF page 76 · book page 54 · b04 · [[#Evidence r112|evidence]] for [[#^a-4e594be82153|a-4e594be82153]] [[#^a-e1e0538ba6d9|a-e1e0538ba6d9]] [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r113 · Raw 960–963 · PDF page 76 · book page 54 · b05 · [[#Evidence r113|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r114 · Raw 967–981 · PDF page 76 · book page 54 · b06 · [[#Evidence r114|evidence]] for [[#^a-4e594be82153|a-4e594be82153]] [[#^a-e1e0538ba6d9|a-e1e0538ba6d9]] [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r115 · Raw 985–992 · PDF page 76 · book page 54 · b07 · [[#Evidence r115|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r116 · Raw 996–1000 · PDF page 76 · book page 54 · b08 · [[#Evidence r116|evidence]] for [[#^a-86518e455401|a-86518e455401]]
- r117 · Raw 1004–1004 · PDF page 76 · book page 54 · visual evidence · metadata · Typography and rules for prose and footnotes. The prose is anchored separately.
- r118 · Raw 1008–1011 · PDF page 77 · book page 55 · b01 · navigation · Running heading or folio retained at its original page.
- r119 · Raw 1015–1017 · PDF page 77 · book page 55 · b02 · [[#Evidence r119|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r120 · Raw 1021–1024 · PDF page 77 · book page 55 · b03 · [[#Evidence r120|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r121 · Raw 1028–1033 · PDF page 77 · book page 55 · b04 · [[#Evidence r121|evidence]] for [[#^a-f864febf36b7|a-f864febf36b7]] [[#^a-dc97ca93188e|a-dc97ca93188e]] [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r122 · Raw 1037–1040 · PDF page 77 · book page 55 · b05 · [[#Evidence r122|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r123 · Raw 1044–1047 · PDF page 77 · book page 55 · b06 · [[#Evidence r123|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r124 · Raw 1051–1053 · PDF page 77 · book page 55 · b07 · [[#Evidence r124|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r125 · Raw 1057–1060 · PDF page 77 · book page 55 · b08 · [[#Evidence r125|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r126 · Raw 1064–1066 · PDF page 77 · book page 55 · b09 · [[#Evidence r126|evidence]] for [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r127 · Raw 1070–1082 · PDF page 77 · book page 55 · b10 · [[#Evidence r127|evidence]] for [[#^a-f864febf36b7|a-f864febf36b7]] [[#^a-dc97ca93188e|a-dc97ca93188e]] [[#^a-b0b59bc734d2|a-b0b59bc734d2]]
- r128 · Raw 1086–1089 · PDF page 77 · book page 55 · b11 · [[#Evidence r128|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r129 · Raw 1093–1095 · PDF page 77 · book page 55 · b12 · [[#Evidence r129|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r130 · Raw 1099–1101 · PDF page 77 · book page 55 · b13 · [[#Evidence r130|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r131 · Raw 1105–1107 · PDF page 77 · book page 55 · b14 · [[#Evidence r131|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r132 · Raw 1111–1114 · PDF page 77 · book page 55 · b15 · [[#Evidence r132|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r133 · Raw 1118–1120 · PDF page 77 · book page 55 · b16 · [[#Evidence r133|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r134 · Raw 1124–1126 · PDF page 77 · book page 55 · b17 · [[#Evidence r134|evidence]] for [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r135 · Raw 1130–1133 · PDF page 77 · book page 55 · b18 · [[#Evidence r135|evidence]] for [[#^a-dc97ca93188e|a-dc97ca93188e]] [[#^a-ac59f1bdc2e1|a-ac59f1bdc2e1]]
- r136 · Raw 1137–1141 · PDF page 77 · book page 55 · b19 · [[#Evidence r136|evidence]] for [[#^a-dcf0733b5bf6|a-dcf0733b5bf6]]
- r137 · Raw 1145–1147 · PDF page 77 · book page 55 · b20 · [[#Evidence r137|evidence]] for [[#^a-dcf0733b5bf6|a-dcf0733b5bf6]]
- r138 · Raw 1151–1153 · PDF page 77 · book page 55 · b21 · [[#Evidence r138|evidence]] for [[#^a-dcf0733b5bf6|a-dcf0733b5bf6]]
- r139 · Raw 1157–1162 · PDF page 77 · book page 55 · b22 · [[#Evidence r139|evidence]] for [[#^a-dcf0733b5bf6|a-dcf0733b5bf6]]
- r140 · Raw 1166–1169 · PDF page 77 · book page 55 · b23 · [[#Evidence r140|evidence]] for [[#^a-dcf0733b5bf6|a-dcf0733b5bf6]]
- r141 · Raw 1173–1175 · PDF page 77 · book page 55 · b24 · [[#Evidence r141|evidence]] for [[#^a-023aaa4fcf80|a-023aaa4fcf80]]
- r142 · Raw 1179–1183 · PDF page 77 · book page 55 · b25 · [[#Evidence r142|evidence]] for [[#^a-023aaa4fcf80|a-023aaa4fcf80]]
- r143 · Raw 1187–1187 · PDF page 77 · book page 55 · visual evidence · metadata · The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks.
- r144 · Raw 1191–1194 · PDF page 78 · book page 56 · b01 · navigation · Running heading or folio retained at its original page.
- r145 · Raw 1198–1212 · PDF page 78 · book page 56 · b02 · [[#Evidence r145|evidence]] for [[#^a-615f79a99b15|a-615f79a99b15]] [[#^a-11668af2e6ba|a-11668af2e6ba]] [[#^a-d3a70e62afc2|a-d3a70e62afc2]]
- r146 · Raw 1216–1223 · PDF page 78 · book page 56 · b03 · [[#Evidence r146|evidence]] for [[#^a-0d544ad27da7|a-0d544ad27da7]] [[#^a-d3a70e62afc2|a-d3a70e62afc2]]
- r147 · Raw 1227–1234 · PDF page 78 · book page 56 · b04 · [[#Evidence r147|evidence]] for [[#^a-d3a70e62afc2|a-d3a70e62afc2]] [[#^a-c1b09e842923|a-c1b09e842923]]
- r148 · Raw 1238–1240 · PDF page 78 · book page 56 · b05 · [[#Evidence r148|evidence]] for [[#^a-e5a52e672a2d|a-e5a52e672a2d]]
- r149 · Raw 1244–1252 · PDF page 78 · book page 56 · b06 · [[#Evidence r149|evidence]] for [[#^a-e5a52e672a2d|a-e5a52e672a2d]]
- r150 · Raw 1256–1258 · PDF page 78 · book page 56 · b07 · [[#Evidence r150|evidence]] for [[#^a-cf00454ea414|a-cf00454ea414]]
- r151 · Raw 1262–1266 · PDF page 78 · book page 56 · b08 · [[#Evidence r151|evidence]] for [[#^a-cf00454ea414|a-cf00454ea414]]
- r152 · Raw 1270–1272 · PDF page 78 · book page 56 · b09 · [[#Evidence r152|evidence]] for [[#^a-d24c3580adf2|a-d24c3580adf2]]
- r153 · Raw 1276–1279 · PDF page 78 · book page 56 · b10 · [[#Evidence r153|evidence]] for [[#^a-d24c3580adf2|a-d24c3580adf2]]
- r154 · Raw 1283–1286 · PDF page 78 · book page 56 · b11 · [[#Evidence r154|evidence]] for [[#^a-2e6935cdc420|a-2e6935cdc420]]
- r155 · Raw 1290–1290 · PDF page 78 · book page 56 · visual evidence · [[#Evidence r155|evidence]] for [[#^a-d3a70e62afc2|a-d3a70e62afc2]]
- r156 · Raw 1294–1297 · PDF page 79 · book page 57 · b01 · navigation · Running heading or folio retained at its original page.
- r157 · Raw 1301–1304 · PDF page 79 · book page 57 · b02 · [[#Evidence r157|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r158 · Raw 1308–1316 · PDF page 79 · book page 57 · b03 · [[#Evidence r158|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r159 · Raw 1320–1331 · PDF page 79 · book page 57 · b04 · [[#Evidence r159|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r160 · Raw 1335–1341 · PDF page 79 · book page 57 · b05 · [[#Evidence r160|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r161 · Raw 1345–1347 · PDF page 79 · book page 57 · b06 · [[#Evidence r161|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r162 · Raw 1351–1355 · PDF page 79 · book page 57 · b07 · [[#Evidence r162|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r163 · Raw 1359–1362 · PDF page 79 · book page 57 · b08 · [[#Evidence r163|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r164 · Raw 1366–1370 · PDF page 79 · book page 57 · b09 · [[#Evidence r164|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r165 · Raw 1374–1376 · PDF page 79 · book page 57 · b10 · [[#Evidence r165|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r166 · Raw 1380–1388 · PDF page 79 · book page 57 · b11 · [[#Evidence r166|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r167 · Raw 1392–1395 · PDF page 79 · book page 57 · b12 · [[#Evidence r167|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r168 · Raw 1399–1401 · PDF page 79 · book page 57 · b13 · [[#Evidence r168|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r169 · Raw 1405–1407 · PDF page 79 · book page 57 · b14 · [[#Evidence r169|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r170 · Raw 1411–1414 · PDF page 79 · book page 57 · b15 · [[#Evidence r170|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r171 · Raw 1418–1421 · PDF page 79 · book page 57 · b16 · [[#Evidence r171|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r172 · Raw 1425–1425 · PDF page 79 · book page 57 · visual evidence · [[#Evidence r172|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]] [[#^a-3247bb4537ce|a-3247bb4537ce]]
- r173 · Raw 1429–1432 · PDF page 80 · book page 58 · b01 · navigation · Running heading or folio retained at its original page.
- r174 · Raw 1436–1440 · PDF page 80 · book page 58 · b02 · [[#Evidence r174|evidence]] for [[#^a-ba98a4efc2ff|a-ba98a4efc2ff]]
- r175 · Raw 1444–1447 · PDF page 80 · book page 58 · b03 · [[#Evidence r175|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r176 · Raw 1451–1459 · PDF page 80 · book page 58 · b04 · [[#Evidence r176|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r177 · Raw 1463–1470 · PDF page 80 · book page 58 · b05 · [[#Evidence r177|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r178 · Raw 1474–1476 · PDF page 80 · book page 58 · b06 · [[#Evidence r178|evidence]] for [[#^a-bcbe18329387|a-bcbe18329387]]
- r179 · Raw 1480–1486 · PDF page 80 · book page 58 · b07 · [[#Evidence r179|evidence]] for [[#^a-33a898d941bb|a-33a898d941bb]] [[#^a-1a4a166e9c98|a-1a4a166e9c98]] [[#^a-bcbe18329387|a-bcbe18329387]]
- r180 · Raw 1490–1492 · PDF page 80 · book page 58 · b08 · [[#Evidence r180|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r181 · Raw 1496–1499 · PDF page 80 · book page 58 · b09 · [[#Evidence r181|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r182 · Raw 1503–1506 · PDF page 80 · book page 58 · b10 · [[#Evidence r182|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r183 · Raw 1510–1512 · PDF page 80 · book page 58 · b11 · [[#Evidence r183|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r184 · Raw 1516–1518 · PDF page 80 · book page 58 · b12 · [[#Evidence r184|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r185 · Raw 1522–1525 · PDF page 80 · book page 58 · b13 · [[#Evidence r185|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r186 · Raw 1529–1531 · PDF page 80 · book page 58 · b14 · [[#Evidence r186|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r187 · Raw 1535–1539 · PDF page 80 · book page 58 · b15 · [[#Evidence r187|evidence]] for [[#^a-1a4a166e9c98|a-1a4a166e9c98]]
- r188 · Raw 1543–1547 · PDF page 80 · book page 58 · b16 · [[#Evidence r188|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r189 · Raw 1551–1554 · PDF page 80 · book page 58 · b17 · [[#Evidence r189|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r190 · Raw 1558–1560 · PDF page 80 · book page 58 · b18 · [[#Evidence r190|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r191 · Raw 1564–1567 · PDF page 80 · book page 58 · b19 · [[#Evidence r191|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r192 · Raw 1571–1573 · PDF page 80 · book page 58 · b20 · [[#Evidence r192|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r193 · Raw 1577–1579 · PDF page 80 · book page 58 · b21 · [[#Evidence r193|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r194 · Raw 1583–1586 · PDF page 80 · book page 58 · b22 · [[#Evidence r194|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r195 · Raw 1590–1592 · PDF page 80 · book page 58 · b23 · [[#Evidence r195|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r196 · Raw 1596–1598 · PDF page 80 · book page 58 · b24 · [[#Evidence r196|evidence]] for [[#^a-2be74bcbe9bd|a-2be74bcbe9bd]]
- r197 · Raw 1602–1605 · PDF page 80 · book page 58 · b25 · [[#Evidence r197|evidence]] for [[#^a-4bbb70e31b85|a-4bbb70e31b85]]
- r198 · Raw 1609–1616 · PDF page 80 · book page 58 · b26 · [[#Evidence r198|evidence]] for [[#^a-d091ca87cc7c|a-d091ca87cc7c]] [[#^a-fb6a656402a8|a-fb6a656402a8]]
- r199 · Raw 1620–1620 · PDF page 80 · book page 58 · visual evidence · metadata · The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks.
- r200 · Raw 1624–1627 · PDF page 81 · book page 59 · b01 · navigation · Running heading or folio retained at its original page.
- r201 · Raw 1631–1635 · PDF page 81 · book page 59 · b02 · [[#Evidence r201|evidence]] for [[#^a-705850a43633|a-705850a43633]] [[#^a-d091ca87cc7c|a-d091ca87cc7c]]
- r202 · Raw 1639–1647 · PDF page 81 · book page 59 · b03 · [[#Evidence r202|evidence]] for [[#^a-d091ca87cc7c|a-d091ca87cc7c]]
- r203 · Raw 1651–1657 · PDF page 81 · book page 59 · b04 · [[#Evidence r203|evidence]] for [[#^a-33a898d941bb|a-33a898d941bb]] [[#^a-f01225740d82|a-f01225740d82]] [[#^a-a6173b144fd5|a-a6173b144fd5]] [[#^a-13f35799726f|a-13f35799726f]]
- r204 · Raw 1661–1663 · PDF page 81 · book page 59 · b05 · [[#Evidence r204|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r205 · Raw 1667–1670 · PDF page 81 · book page 59 · b06 · [[#Evidence r205|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r206 · Raw 1674–1676 · PDF page 81 · book page 59 · b07 · [[#Evidence r206|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r207 · Raw 1680–1682 · PDF page 81 · book page 59 · b08 · [[#Evidence r207|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r208 · Raw 1686–1688 · PDF page 81 · book page 59 · b09 · [[#Evidence r208|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r209 · Raw 1692–1694 · PDF page 81 · book page 59 · b10 · [[#Evidence r209|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r210 · Raw 1698–1700 · PDF page 81 · book page 59 · b11 · [[#Evidence r210|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r211 · Raw 1704–1706 · PDF page 81 · book page 59 · b12 · [[#Evidence r211|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r212 · Raw 1710–1712 · PDF page 81 · book page 59 · b13 · [[#Evidence r212|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r213 · Raw 1716–1718 · PDF page 81 · book page 59 · b14 · [[#Evidence r213|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r214 · Raw 1722–1724 · PDF page 81 · book page 59 · b15 · [[#Evidence r214|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r215 · Raw 1728–1730 · PDF page 81 · book page 59 · b16 · [[#Evidence r215|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r216 · Raw 1734–1736 · PDF page 81 · book page 59 · b17 · [[#Evidence r216|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r217 · Raw 1740–1742 · PDF page 81 · book page 59 · b18 · [[#Evidence r217|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r218 · Raw 1746–1748 · PDF page 81 · book page 59 · b19 · [[#Evidence r218|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r219 · Raw 1752–1754 · PDF page 81 · book page 59 · b20 · [[#Evidence r219|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r220 · Raw 1758–1760 · PDF page 81 · book page 59 · b21 · [[#Evidence r220|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r221 · Raw 1764–1766 · PDF page 81 · book page 59 · b22 · [[#Evidence r221|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r222 · Raw 1770–1774 · PDF page 81 · book page 59 · b23 · [[#Evidence r222|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r223 · Raw 1778–1780 · PDF page 81 · book page 59 · b24 · [[#Evidence r223|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r224 · Raw 1784–1786 · PDF page 81 · book page 59 · b25 · [[#Evidence r224|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r225 · Raw 1790–1792 · PDF page 81 · book page 59 · b26 · [[#Evidence r225|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r226 · Raw 1796–1798 · PDF page 81 · book page 59 · b27 · [[#Evidence r226|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r227 · Raw 1802–1804 · PDF page 81 · book page 59 · b28 · [[#Evidence r227|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r228 · Raw 1808–1810 · PDF page 81 · book page 59 · b29 · [[#Evidence r228|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r229 · Raw 1814–1824 · PDF page 81 · book page 59 · b30 · [[#Evidence r229|evidence]] for [[#^a-13f35799726f|a-13f35799726f]]
- r230 · Raw 1828–1830 · PDF page 81 · book page 59 · b31 · [[#Evidence r230|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r231 · Raw 1834–1836 · PDF page 81 · book page 59 · b32 · [[#Evidence r231|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r232 · Raw 1840–1842 · PDF page 81 · book page 59 · b33 · [[#Evidence r232|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r233 · Raw 1846–1848 · PDF page 81 · book page 59 · b34 · [[#Evidence r233|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r234 · Raw 1852–1855 · PDF page 81 · book page 59 · b35 · [[#Evidence r234|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r235 · Raw 1859–1861 · PDF page 81 · book page 59 · b36 · [[#Evidence r235|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r236 · Raw 1865–1867 · PDF page 81 · book page 59 · b37 · [[#Evidence r236|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r237 · Raw 1871–1885 · PDF page 81 · book page 59 · b38 · [[#Evidence r237|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r238 · Raw 1889–1889 · PDF page 81 · book page 59 · visual evidence · [[#Evidence r238|evidence]] for [[#^a-6e12c54434ec|a-6e12c54434ec]]
- r239 · Raw 1893–1896 · PDF page 82 · book page 60 · b01 · navigation · Running heading or folio retained at its original page.
- r240 · Raw 1900–1911 · PDF page 82 · book page 60 · b02 · [[#Evidence r240|evidence]] for [[#^a-f01225740d82|a-f01225740d82]] [[#^a-a6173b144fd5|a-a6173b144fd5]] [[#^a-d091ca87cc7c|a-d091ca87cc7c]]
- r241 · Raw 1915–1924 · PDF page 82 · book page 60 · b03 · [[#Evidence r241|evidence]] for [[#^a-25f605819d05|a-25f605819d05]] [[#^a-21aff96a51f4|a-21aff96a51f4]]
- r242 · Raw 1928–1930 · PDF page 82 · book page 60 · b04 · [[#Evidence r242|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r243 · Raw 1934–1937 · PDF page 82 · book page 60 · b05 · [[#Evidence r243|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r244 · Raw 1941–1943 · PDF page 82 · book page 60 · b06 · [[#Evidence r244|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r245 · Raw 1947–1949 · PDF page 82 · book page 60 · b07 · [[#Evidence r245|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r246 · Raw 1953–1955 · PDF page 82 · book page 60 · b08 · [[#Evidence r246|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r247 · Raw 1959–1962 · PDF page 82 · book page 60 · b09 · [[#Evidence r247|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r248 · Raw 1966–1968 · PDF page 82 · book page 60 · b10 · [[#Evidence r248|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r249 · Raw 1972–1974 · PDF page 82 · book page 60 · b11 · [[#Evidence r249|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r250 · Raw 1978–1980 · PDF page 82 · book page 60 · b12 · [[#Evidence r250|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r251 · Raw 1984–1986 · PDF page 82 · book page 60 · b13 · [[#Evidence r251|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r252 · Raw 1990–1993 · PDF page 82 · book page 60 · b14 · [[#Evidence r252|evidence]] for [[#^a-25f605819d05|a-25f605819d05]] [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r253 · Raw 1997–2000 · PDF page 82 · book page 60 · b15 · [[#Evidence r253|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]]
- r254 · Raw 2004–2007 · PDF page 82 · book page 60 · b16 · [[#Evidence r254|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]]
- r255 · Raw 2011–2019 · PDF page 82 · book page 60 · b17 · [[#Evidence r255|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]]
- r256 · Raw 2023–2025 · PDF page 82 · book page 60 · b18 · [[#Evidence r256|evidence]] for [[#^a-ee97c4eea921|a-ee97c4eea921]]
- r257 · Raw 2029–2033 · PDF page 82 · book page 60 · b19 · [[#Evidence r257|evidence]] for [[#^a-ee97c4eea921|a-ee97c4eea921]]
- r258 · Raw 2037–2037 · PDF page 82 · book page 60 · visual evidence · [[#Evidence r258|evidence]] for [[#^a-21aff96a51f4|a-21aff96a51f4]] [[#^a-c9fce0157ce4|a-c9fce0157ce4]]
- r259 · Raw 2041–2044 · PDF page 83 · book page 61 · b01 · navigation · Running heading or folio retained at its original page.
- r260 · Raw 2048–2057 · PDF page 83 · book page 61 · b02 · [[#Evidence r260|evidence]] for [[#^a-2fe7bf5cd0e4|a-2fe7bf5cd0e4]]
- r261 · Raw 2061–2063 · PDF page 83 · book page 61 · b03 · [[#Evidence r261|evidence]] for [[#^a-96817c93776f|a-96817c93776f]]
- r262 · Raw 2067–2071 · PDF page 83 · book page 61 · b04 · [[#Evidence r262|evidence]] for [[#^a-96817c93776f|a-96817c93776f]]
- r263 · Raw 2075–2084 · PDF page 83 · book page 61 · b05 · [[#Evidence r263|evidence]] for [[#^a-9abda8ff5c7d|a-9abda8ff5c7d]] [[#^a-3673592a663e|a-3673592a663e]] [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r264 · Raw 2088–2090 · PDF page 83 · book page 61 · b06 · [[#Evidence r264|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r265 · Raw 2094–2096 · PDF page 83 · book page 61 · b07 · [[#Evidence r265|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r266 · Raw 2100–2102 · PDF page 83 · book page 61 · b08 · [[#Evidence r266|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r267 · Raw 2106–2108 · PDF page 83 · book page 61 · b09 · [[#Evidence r267|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r268 · Raw 2112–2114 · PDF page 83 · book page 61 · b10 · [[#Evidence r268|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r269 · Raw 2118–2121 · PDF page 83 · book page 61 · b11 · [[#Evidence r269|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r270 · Raw 2125–2127 · PDF page 83 · book page 61 · b12 · [[#Evidence r270|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r271 · Raw 2131–2135 · PDF page 83 · book page 61 · b13 · [[#Evidence r271|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r272 · Raw 2139–2141 · PDF page 83 · book page 61 · b14 · [[#Evidence r272|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r273 · Raw 2145–2147 · PDF page 83 · book page 61 · b15 · [[#Evidence r273|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r274 · Raw 2151–2153 · PDF page 83 · book page 61 · b16 · [[#Evidence r274|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r275 · Raw 2157–2159 · PDF page 83 · book page 61 · b17 · [[#Evidence r275|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r276 · Raw 2163–2165 · PDF page 83 · book page 61 · b18 · [[#Evidence r276|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r277 · Raw 2169–2171 · PDF page 83 · book page 61 · b19 · [[#Evidence r277|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r278 · Raw 2175–2178 · PDF page 83 · book page 61 · b20 · [[#Evidence r278|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r279 · Raw 2182–2184 · PDF page 83 · book page 61 · b21 · [[#Evidence r279|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r280 · Raw 2188–2190 · PDF page 83 · book page 61 · b22 · [[#Evidence r280|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r281 · Raw 2194–2196 · PDF page 83 · book page 61 · b23 · [[#Evidence r281|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r282 · Raw 2200–2203 · PDF page 83 · book page 61 · b24 · [[#Evidence r282|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r283 · Raw 2207–2209 · PDF page 83 · book page 61 · b25 · [[#Evidence r283|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r284 · Raw 2213–2215 · PDF page 83 · book page 61 · b26 · [[#Evidence r284|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r285 · Raw 2219–2221 · PDF page 83 · book page 61 · b27 · [[#Evidence r285|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r286 · Raw 2225–2227 · PDF page 83 · book page 61 · b28 · [[#Evidence r286|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r287 · Raw 2231–2233 · PDF page 83 · book page 61 · b29 · [[#Evidence r287|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r288 · Raw 2237–2239 · PDF page 83 · book page 61 · b30 · [[#Evidence r288|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r289 · Raw 2243–2245 · PDF page 83 · book page 61 · b31 · [[#Evidence r289|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r290 · Raw 2249–2251 · PDF page 83 · book page 61 · b32 · [[#Evidence r290|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r291 · Raw 2255–2257 · PDF page 83 · book page 61 · b33 · [[#Evidence r291|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r292 · Raw 2261–2263 · PDF page 83 · book page 61 · b34 · [[#Evidence r292|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r293 · Raw 2267–2269 · PDF page 83 · book page 61 · b35 · [[#Evidence r293|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r294 · Raw 2273–2275 · PDF page 83 · book page 61 · b36 · [[#Evidence r294|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r295 · Raw 2279–2283 · PDF page 83 · book page 61 · b37 · [[#Evidence r295|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r296 · Raw 2287–2312 · PDF page 83 · book page 61 · b38 · [[#Evidence r296|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]]
- r297 · Raw 2316–2318 · PDF page 83 · book page 61 · b39 · [[#Evidence r297|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r298 · Raw 2322–2324 · PDF page 83 · book page 61 · b40 · [[#Evidence r298|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r299 · Raw 2328–2330 · PDF page 83 · book page 61 · b41 · [[#Evidence r299|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r300 · Raw 2334–2336 · PDF page 83 · book page 61 · b42 · [[#Evidence r300|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r301 · Raw 2340–2343 · PDF page 83 · book page 61 · b43 · [[#Evidence r301|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r302 · Raw 2347–2349 · PDF page 83 · book page 61 · b44 · [[#Evidence r302|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r303 · Raw 2353–2361 · PDF page 83 · book page 61 · b45 · [[#Evidence r303|evidence]] for [[#^a-4847d71c768c|a-4847d71c768c]]
- r304 · Raw 2365–2365 · PDF page 83 · book page 61 · visual evidence · [[#Evidence r304|evidence]] for [[#^a-8dd8f1d2ce24|a-8dd8f1d2ce24]] [[#^a-4847d71c768c|a-4847d71c768c]]
- r305 · Raw 2369–2372 · PDF page 84 · book page 62 · b01 · navigation · Running heading or folio retained at its original page.
- r306 · Raw 2376–2378 · PDF page 84 · book page 62 · b02 · [[#Evidence r306|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]]
- r307 · Raw 2382–2386 · PDF page 84 · book page 62 · b03 · [[#Evidence r307|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]]
- r308 · Raw 2390–2392 · PDF page 84 · book page 62 · b04 · [[#Evidence r308|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]]
- r309 · Raw 2396–2400 · PDF page 84 · book page 62 · b05 · [[#Evidence r309|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]]
- r310 · Raw 2404–2415 · PDF page 84 · book page 62 · b06 · [[#Evidence r310|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]]
- r311 · Raw 2419–2421 · PDF page 84 · book page 62 · b07 · [[#Evidence r311|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r312 · Raw 2425–2429 · PDF page 84 · book page 62 · b08 · [[#Evidence r312|evidence]] for [[#^a-705850a43633|a-705850a43633]] [[#^a-58a09b57a334|a-58a09b57a334]]
- r313 · Raw 2433–2435 · PDF page 84 · book page 62 · b09 · [[#Evidence r313|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r314 · Raw 2439–2442 · PDF page 84 · book page 62 · b10 · [[#Evidence r314|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r315 · Raw 2446–2448 · PDF page 84 · book page 62 · b11 · [[#Evidence r315|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r316 · Raw 2452–2457 · PDF page 84 · book page 62 · b12 · [[#Evidence r316|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r317 · Raw 2461–2463 · PDF page 84 · book page 62 · b13 · [[#Evidence r317|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r318 · Raw 2467–2470 · PDF page 84 · book page 62 · b14 · [[#Evidence r318|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r319 · Raw 2474–2477 · PDF page 84 · book page 62 · b15 · [[#Evidence r319|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r320 · Raw 2481–2483 · PDF page 84 · book page 62 · b16 · [[#Evidence r320|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r321 · Raw 2487–2492 · PDF page 84 · book page 62 · b17 · [[#Evidence r321|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r322 · Raw 2496–2500 · PDF page 84 · book page 62 · b18 · [[#Evidence r322|evidence]] for [[#^a-58a09b57a334|a-58a09b57a334]]
- r323 · Raw 2504–2507 · PDF page 84 · book page 62 · b19 · [[#Evidence r323|evidence]] for [[#^a-a2a1cbdc82a9|a-a2a1cbdc82a9]] [[#^a-a82208ecb89d|a-a82208ecb89d]]
- r324 · Raw 2511–2521 · PDF page 84 · book page 62 · b20 · [[#Evidence r324|evidence]] for [[#^a-a82208ecb89d|a-a82208ecb89d]]
- r325 · Raw 2525–2529 · PDF page 84 · book page 62 · b21 · [[#Evidence r325|evidence]] for [[#^a-a82208ecb89d|a-a82208ecb89d]]
- r326 · Raw 2533–2535 · PDF page 84 · book page 62 · b22 · [[#Evidence r326|evidence]] for [[#^a-a82208ecb89d|a-a82208ecb89d]]
- r327 · Raw 2539–2541 · PDF page 84 · book page 62 · b23 · [[#Evidence r327|evidence]] for [[#^a-a82208ecb89d|a-a82208ecb89d]]
- r328 · Raw 2545–2545 · PDF page 84 · book page 62 · visual evidence · [[#Evidence r328|evidence]] for [[#^a-f432943c1bb7|a-f432943c1bb7]] [[#^a-58a09b57a334|a-58a09b57a334]]
- r329 · Raw 2549–2552 · PDF page 85 · book page 63 · b01 · navigation · Running heading or folio retained at its original page.
- r330 · Raw 2556–2559 · PDF page 85 · book page 63 · b02 · [[#Evidence r330|evidence]] for [[#^a-4745708a9686|a-4745708a9686]]
- r331 · Raw 2563–2567 · PDF page 85 · book page 63 · b03 · [[#Evidence r331|evidence]] for [[#^a-4745708a9686|a-4745708a9686]]
- r332 · Raw 2571–2573 · PDF page 85 · book page 63 · b04 · [[#Evidence r332|evidence]] for [[#^a-4745708a9686|a-4745708a9686]]
- r333 · Raw 2577–2581 · PDF page 85 · book page 63 · b05 · [[#Evidence r333|evidence]] for [[#^a-a2a1cbdc82a9|a-a2a1cbdc82a9]] [[#^a-600b1c55bdac|a-600b1c55bdac]] [[#^a-4745708a9686|a-4745708a9686]] [[#^a-2d48425fa27f|a-2d48425fa27f]]
- r334 · Raw 2585–2588 · PDF page 85 · book page 63 · b06 · [[#Evidence r334|evidence]] for [[#^a-2d48425fa27f|a-2d48425fa27f]]
- r335 · Raw 2592–2607 · PDF page 85 · book page 63 · b07 · [[#Evidence r335|evidence]] for [[#^a-9abda8ff5c7d|a-9abda8ff5c7d]] [[#^a-8a0c74c8ae53|a-8a0c74c8ae53]]
- r336 · Raw 2611–2617 · PDF page 85 · book page 63 · b08 · [[#Evidence r336|evidence]] for [[#^a-01cab2a92dac|a-01cab2a92dac]] [[#^a-d00f3221f879|a-d00f3221f879]] [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r337 · Raw 2621–2624 · PDF page 85 · book page 63 · b09 · [[#Evidence r337|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r338 · Raw 2628–2630 · PDF page 85 · book page 63 · b10 · [[#Evidence r338|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r339 · Raw 2634–2636 · PDF page 85 · book page 63 · b11 · [[#Evidence r339|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r340 · Raw 2640–2642 · PDF page 85 · book page 63 · b12 · [[#Evidence r340|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r341 · Raw 2646–2649 · PDF page 85 · book page 63 · b13 · [[#Evidence r341|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r342 · Raw 2653–2655 · PDF page 85 · book page 63 · b14 · [[#Evidence r342|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r343 · Raw 2659–2663 · PDF page 85 · book page 63 · b15 · [[#Evidence r343|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r344 · Raw 2667–2669 · PDF page 85 · book page 63 · b16 · [[#Evidence r344|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r345 · Raw 2673–2677 · PDF page 85 · book page 63 · b17 · [[#Evidence r345|evidence]] for [[#^a-74ffd58135f7|a-74ffd58135f7]]
- r346 · Raw 2681–2683 · PDF page 85 · book page 63 · b18 · [[#Evidence r346|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r347 · Raw 2687–2690 · PDF page 85 · book page 63 · b19 · [[#Evidence r347|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r348 · Raw 2694–2696 · PDF page 85 · book page 63 · b20 · [[#Evidence r348|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r349 · Raw 2700–2702 · PDF page 85 · book page 63 · b21 · [[#Evidence r349|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r350 · Raw 2706–2708 · PDF page 85 · book page 63 · b22 · [[#Evidence r350|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r351 · Raw 2712–2714 · PDF page 85 · book page 63 · b23 · [[#Evidence r351|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r352 · Raw 2718–2720 · PDF page 85 · book page 63 · b24 · [[#Evidence r352|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r353 · Raw 2724–2726 · PDF page 85 · book page 63 · b25 · [[#Evidence r353|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r354 · Raw 2730–2732 · PDF page 85 · book page 63 · b26 · [[#Evidence r354|evidence]] for [[#^a-9ea8831f0fd4|a-9ea8831f0fd4]]
- r355 · Raw 2736–2736 · PDF page 85 · book page 63 · visual evidence · metadata · The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks.
- r356 · Raw 2740–2743 · PDF page 86 · book page 64 · b01 · navigation · Running heading or folio retained at its original page.
- r357 · Raw 2747–2750 · PDF page 86 · book page 64 · b02 · [[#Evidence r357|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r358 · Raw 2754–2756 · PDF page 86 · book page 64 · b03 · [[#Evidence r358|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r359 · Raw 2760–2764 · PDF page 86 · book page 64 · b04 · [[#Evidence r359|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r360 · Raw 2768–2770 · PDF page 86 · book page 64 · b05 · [[#Evidence r360|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r361 · Raw 2774–2776 · PDF page 86 · book page 64 · b06 · [[#Evidence r361|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r362 · Raw 2780–2782 · PDF page 86 · book page 64 · b07 · [[#Evidence r362|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r363 · Raw 2786–2788 · PDF page 86 · book page 64 · b08 · [[#Evidence r363|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r364 · Raw 2792–2795 · PDF page 86 · book page 64 · b09 · [[#Evidence r364|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r365 · Raw 2799–2802 · PDF page 86 · book page 64 · b10 · [[#Evidence r365|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r366 · Raw 2806–2808 · PDF page 86 · book page 64 · b11 · [[#Evidence r366|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r367 · Raw 2812–2814 · PDF page 86 · book page 64 · b12 · [[#Evidence r367|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r368 · Raw 2818–2820 · PDF page 86 · book page 64 · b13 · [[#Evidence r368|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r369 · Raw 2824–2826 · PDF page 86 · book page 64 · b14 · [[#Evidence r369|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r370 · Raw 2830–2832 · PDF page 86 · book page 64 · b15 · [[#Evidence r370|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r371 · Raw 2836–2838 · PDF page 86 · book page 64 · b16 · [[#Evidence r371|evidence]] for [[#^a-4a31d219977b|a-4a31d219977b]]
- r372 · Raw 2842–2850 · PDF page 86 · book page 64 · b17 · [[#Evidence r372|evidence]] for [[#^a-01cab2a92dac|a-01cab2a92dac]] [[#^a-6d2247453505|a-6d2247453505]]
- r373 · Raw 2854–2856 · PDF page 86 · book page 64 · b18 · [[#Evidence r373|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r374 · Raw 2860–2862 · PDF page 86 · book page 64 · b19 · [[#Evidence r374|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r375 · Raw 2866–2869 · PDF page 86 · book page 64 · b20 · [[#Evidence r375|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r376 · Raw 2873–2875 · PDF page 86 · book page 64 · b21 · [[#Evidence r376|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r377 · Raw 2879–2881 · PDF page 86 · book page 64 · b22 · [[#Evidence r377|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r378 · Raw 2885–2887 · PDF page 86 · book page 64 · b23 · [[#Evidence r378|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r379 · Raw 2891–2893 · PDF page 86 · book page 64 · b24 · [[#Evidence r379|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r380 · Raw 2897–2899 · PDF page 86 · book page 64 · b25 · [[#Evidence r380|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r381 · Raw 2903–2905 · PDF page 86 · book page 64 · b26 · [[#Evidence r381|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r382 · Raw 2909–2911 · PDF page 86 · book page 64 · b27 · [[#Evidence r382|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r383 · Raw 2915–2917 · PDF page 86 · book page 64 · b28 · [[#Evidence r383|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r384 · Raw 2921–2923 · PDF page 86 · book page 64 · b29 · [[#Evidence r384|evidence]] for [[#^a-01cab2a92dac|a-01cab2a92dac]] [[#^a-d00f3221f879|a-d00f3221f879]] [[#^a-6d2247453505|a-6d2247453505]]
- r385 · Raw 2927–2934 · PDF page 86 · book page 64 · b30 · [[#Evidence r385|evidence]] for [[#^a-01cab2a92dac|a-01cab2a92dac]] [[#^a-d76e48809d8b|a-d76e48809d8b]] [[#^a-aa93e47cf462|a-aa93e47cf462]]
- r386 · Raw 2938–2954 · PDF page 86 · book page 64 · b31 · [[#Evidence r386|evidence]] for [[#^a-d76e48809d8b|a-d76e48809d8b]] [[#^a-aa93e47cf462|a-aa93e47cf462]]
- r387 · Raw 2958–2958 · PDF page 86 · book page 64 · visual evidence · [[#Evidence r387|evidence]] for [[#^a-6d2247453505|a-6d2247453505]]
- r388 · Raw 2962–2965 · PDF page 87 · book page 65 · b01 · navigation · Running heading or folio retained at its original page.
- r389 · Raw 2969–2972 · PDF page 87 · book page 65 · b02 · [[#Evidence r389|evidence]] for [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r390 · Raw 2976–2986 · PDF page 87 · book page 65 · b03 · [[#Evidence r390|evidence]] for [[#^a-600b1c55bdac|a-600b1c55bdac]] [[#^a-d76e48809d8b|a-d76e48809d8b]] [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r391 · Raw 2990–2997 · PDF page 87 · book page 65 · b04 · [[#Evidence r391|evidence]] for [[#^a-25f605819d05|a-25f605819d05]] [[#^a-c93148f9b819|a-c93148f9b819]] [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r392 · Raw 3001–3003 · PDF page 87 · book page 65 · b05 · [[#Evidence r392|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r393 · Raw 3007–3010 · PDF page 87 · book page 65 · b06 · [[#Evidence r393|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r394 · Raw 3014–3016 · PDF page 87 · book page 65 · b07 · [[#Evidence r394|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r395 · Raw 3020–3022 · PDF page 87 · book page 65 · b08 · [[#Evidence r395|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r396 · Raw 3026–3028 · PDF page 87 · book page 65 · b09 · [[#Evidence r396|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r397 · Raw 3032–3035 · PDF page 87 · book page 65 · b10 · [[#Evidence r397|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r398 · Raw 3039–3041 · PDF page 87 · book page 65 · b11 · [[#Evidence r398|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r399 · Raw 3045–3047 · PDF page 87 · book page 65 · b12 · [[#Evidence r399|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r400 · Raw 3051–3053 · PDF page 87 · book page 65 · b13 · [[#Evidence r400|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r401 · Raw 3057–3061 · PDF page 87 · book page 65 · b14 · [[#Evidence r401|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r402 · Raw 3065–3071 · PDF page 87 · book page 65 · b15 · [[#Evidence r402|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r403 · Raw 3075–3077 · PDF page 87 · book page 65 · b16 · [[#Evidence r403|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r404 · Raw 3081–3085 · PDF page 87 · book page 65 · b17 · [[#Evidence r404|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r405 · Raw 3089–3094 · PDF page 87 · book page 65 · b18 · [[#Evidence r405|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r406 · Raw 3098–3102 · PDF page 87 · book page 65 · b19 · [[#Evidence r406|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r407 · Raw 3106–3108 · PDF page 87 · book page 65 · b20 · [[#Evidence r407|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r408 · Raw 3112–3114 · PDF page 87 · book page 65 · b21 · [[#Evidence r408|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r409 · Raw 3118–3120 · PDF page 87 · book page 65 · b22 · [[#Evidence r409|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r410 · Raw 3124–3127 · PDF page 87 · book page 65 · b23 · [[#Evidence r410|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r411 · Raw 3131–3134 · PDF page 87 · book page 65 · b24 · [[#Evidence r411|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r412 · Raw 3138–3140 · PDF page 87 · book page 65 · b25 · [[#Evidence r412|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r413 · Raw 3144–3146 · PDF page 87 · book page 65 · b26 · [[#Evidence r413|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r414 · Raw 3150–3153 · PDF page 87 · book page 65 · b27 · [[#Evidence r414|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r415 · Raw 3157–3159 · PDF page 87 · book page 65 · b28 · [[#Evidence r415|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r416 · Raw 3163–3165 · PDF page 87 · book page 65 · b29 · [[#Evidence r416|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r417 · Raw 3169–3172 · PDF page 87 · book page 65 · b30 · [[#Evidence r417|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r418 · Raw 3176–3176 · PDF page 87 · book page 65 · visual evidence · [[#Evidence r418|evidence]] for [[#^a-e35674c58a1e|a-e35674c58a1e]]
- r419 · Raw 3180–3183 · PDF page 88 · book page 66 · b01 · navigation · Running heading or folio retained at its original page.
- r420 · Raw 3187–3189 · PDF page 88 · book page 66 · b02 · [[#Evidence r420|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r421 · Raw 3193–3195 · PDF page 88 · book page 66 · b03 · [[#Evidence r421|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r422 · Raw 3199–3202 · PDF page 88 · book page 66 · b04 · [[#Evidence r422|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r423 · Raw 3206–3209 · PDF page 88 · book page 66 · b05 · [[#Evidence r423|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r424 · Raw 3213–3217 · PDF page 88 · book page 66 · b06 · [[#Evidence r424|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r425 · Raw 3221–3223 · PDF page 88 · book page 66 · b07 · [[#Evidence r425|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r426 · Raw 3227–3229 · PDF page 88 · book page 66 · b08 · [[#Evidence r426|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r427 · Raw 3233–3237 · PDF page 88 · book page 66 · b09 · [[#Evidence r427|evidence]] for [[#^a-7b1dc9a1a9f1|a-7b1dc9a1a9f1]]
- r428 · Raw 3241–3256 · PDF page 88 · book page 66 · b10 · [[#Evidence r428|evidence]] for [[#^a-d76e48809d8b|a-d76e48809d8b]] [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r429 · Raw 3260–3271 · PDF page 88 · book page 66 · b11 · [[#Evidence r429|evidence]] for [[#^a-d76e48809d8b|a-d76e48809d8b]] [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r430 · Raw 3275–3277 · PDF page 88 · book page 66 · b12 · [[#Evidence r430|evidence]] for [[#^a-544040337a12|a-544040337a12]]
- r431 · Raw 3281–3283 · PDF page 88 · book page 66 · b13 · [[#Evidence r431|evidence]] for [[#^a-e947dd619cfe|a-e947dd619cfe]]
- r432 · Raw 3287–3290 · PDF page 88 · book page 66 · b14 · [[#Evidence r432|evidence]] for [[#^a-e947dd619cfe|a-e947dd619cfe]]
- r433 · Raw 3294–3299 · PDF page 88 · book page 66 · b15 · [[#Evidence r433|evidence]] for [[#^a-bcb446d98f4c|a-bcb446d98f4c]]
- r434 · Raw 3303–3314 · PDF page 88 · book page 66 · b16 · [[#Evidence r434|evidence]] for [[#^a-bcb446d98f4c|a-bcb446d98f4c]]
- r435 · Raw 3318–3318 · PDF page 88 · book page 66 · visual evidence · [[#Evidence r435|evidence]] for [[#^a-bcb446d98f4c|a-bcb446d98f4c]]
- r436 · Raw 3322–3325 · PDF page 89 · book page 67 · b01 · navigation · Running heading or folio retained at its original page.
- r437 · Raw 3329–3332 · PDF page 89 · book page 67 · b02 · [[#Evidence r437|evidence]] for [[#^a-4e8115970ad8|a-4e8115970ad8]]
- r438 · Raw 3336–3341 · PDF page 89 · book page 67 · b03 · [[#Evidence r438|evidence]] for [[#^a-a37b835f42be|a-a37b835f42be]]
- r439 · Raw 3345–3348 · PDF page 89 · book page 67 · b04 · [[#Evidence r439|evidence]] for [[#^a-ec04f1cecd79|a-ec04f1cecd79]]
- r440 · Raw 3352–3355 · PDF page 89 · book page 67 · b05 · [[#Evidence r440|evidence]] for [[#^a-8ba96e4ede85|a-8ba96e4ede85]]
- r441 · Raw 3359–3362 · PDF page 89 · book page 67 · b06 · [[#Evidence r441|evidence]] for [[#^a-40b42bccc2b8|a-40b42bccc2b8]]
- r442 · Raw 3366–3369 · PDF page 89 · book page 67 · b07 · [[#Evidence r442|evidence]] for [[#^a-50dce9e5d5b7|a-50dce9e5d5b7]]
- r443 · Raw 3373–3375 · PDF page 89 · book page 67 · b08 · [[#Evidence r443|evidence]] for [[#^a-1931c88be1c0|a-1931c88be1c0]]
- r444 · Raw 3379–3383 · PDF page 89 · book page 67 · b09 · [[#Evidence r444|evidence]] for [[#^a-1931c88be1c0|a-1931c88be1c0]]
- r445 · Raw 3387–3390 · PDF page 89 · book page 67 · b10 · navigation · Chapter, section, or bibliography heading.
- r446 · Raw 3394–3396 · PDF page 89 · book page 67 · b11 · [[#Evidence r446|evidence]] for [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r447 · Raw 3400–3413 · PDF page 89 · book page 67 · b12 · [[#Evidence r447|evidence]] for [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r448 · Raw 3417–3423 · PDF page 89 · book page 67 · b13 · [[#Evidence r448|evidence]] for [[#^a-62c22b0360cb|a-62c22b0360cb]] [[#^a-2572232ef753|a-2572232ef753]]
- r449 · Raw 3427–3431 · PDF page 89 · book page 67 · b14 · [[#Evidence r449|evidence]] for [[#^a-62c22b0360cb|a-62c22b0360cb]] [[#^a-2572232ef753|a-2572232ef753]]
- r450 · Raw 3435–3443 · PDF page 89 · book page 67 · b15 · [[#Evidence r450|evidence]] for [[#^a-2572232ef753|a-2572232ef753]]
- r451 · Raw 3447–3447 · PDF page 89 · book page 67 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r452 · Raw 3451–3454 · PDF page 90 · book page 68 · b01 · navigation · Running heading or folio retained at its original page.
- r453 · Raw 3458–3466 · PDF page 90 · book page 68 · b02 · [[#Evidence r453|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-860a7c7f2e47|a-860a7c7f2e47]]
- r454 · Raw 3470–3473 · PDF page 90 · book page 68 · b03 · navigation · Chapter, section, or bibliography heading.
- r455 · Raw 3477–3482 · PDF page 90 · book page 68 · b04 · [[#Evidence r455|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r456 · Raw 3486–3489 · PDF page 90 · book page 68 · b05 · [[#Evidence r456|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r457 · Raw 3493–3498 · PDF page 90 · book page 68 · b06 · [[#Evidence r457|evidence]] for [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r458 · Raw 3502–3508 · PDF page 90 · book page 68 · b07 · [[#Evidence r458|evidence]] for [[#^a-8bf02e09bd97|a-8bf02e09bd97]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r459 · Raw 3512–3521 · PDF page 90 · book page 68 · b08 · [[#Evidence r459|evidence]] for [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r460 · Raw 3525–3536 · PDF page 90 · book page 68 · b09 · [[#Evidence r460|evidence]] for [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r461 · Raw 3540–3540 · PDF page 90 · book page 68 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r462 · Raw 3544–3547 · PDF page 91 · book page 69 · b01 · navigation · Running heading or folio retained at its original page.
- r463 · Raw 3551–3558 · PDF page 91 · book page 69 · b02 · [[#Evidence r463|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r464 · Raw 3562–3569 · PDF page 91 · book page 69 · b03 · [[#Evidence r464|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r465 · Raw 3573–3579 · PDF page 91 · book page 69 · b04 · [[#Evidence r465|evidence]] for [[#^a-1dff4d8ed0c6|a-1dff4d8ed0c6]] [[#^a-9364cd04fc94|a-9364cd04fc94]]
- r466 · Raw 3583–3585 · PDF page 91 · book page 69 · b05 · navigation · Chapter, section, or bibliography heading.
- r467 · Raw 3589–3600 · PDF page 91 · book page 69 · b06 · [[#Evidence r467|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r468 · Raw 3604–3607 · PDF page 91 · book page 69 · b07 · [[#Evidence r468|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r469 · Raw 3611–3615 · PDF page 91 · book page 69 · b08 · [[#Evidence r469|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r470 · Raw 3619–3627 · PDF page 91 · book page 69 · b09 · [[#Evidence r470|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r471 · Raw 3631–3634 · PDF page 91 · book page 69 · b10 · [[#Evidence r471|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r472 · Raw 3638–3638 · PDF page 91 · book page 69 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r473 · Raw 3642–3645 · PDF page 92 · book page 70 · b01 · navigation · Running heading or folio retained at its original page.
- r474 · Raw 3649–3659 · PDF page 92 · book page 70 · b02 · [[#Evidence r474|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r475 · Raw 3663–3674 · PDF page 92 · book page 70 · b03 · [[#Evidence r475|evidence]] for [[#^a-b9141f016b7b|a-b9141f016b7b]]
- r476 · Raw 3678–3681 · PDF page 92 · book page 70 · b04 · [[#Evidence r476|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r477 · Raw 3685–3688 · PDF page 92 · book page 70 · b05 · [[#Evidence r477|evidence]] for [[#^a-77641b50c7b6|a-77641b50c7b6]]
- r478 · Raw 3692–3695 · PDF page 92 · book page 70 · b06 · [[#Evidence r478|evidence]] for [[#^a-77641b50c7b6|a-77641b50c7b6]]
- r479 · Raw 3699–3703 · PDF page 92 · book page 70 · b07 · [[#Evidence r479|evidence]] for [[#^a-77641b50c7b6|a-77641b50c7b6]]
- r480 · Raw 3707–3716 · PDF page 92 · book page 70 · b08 · [[#Evidence r480|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r481 · Raw 3720–3728 · PDF page 92 · book page 70 · b09 · [[#Evidence r481|evidence]] for [[#^a-e1e9bbc46965|a-e1e9bbc46965]]
- r482 · Raw 3732–3735 · PDF page 92 · book page 70 · b10 · [[#Evidence r482|evidence]] for [[#^a-77641b50c7b6|a-77641b50c7b6]]
- r483 · Raw 3739–3739 · PDF page 92 · book page 70 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r484 · Raw 3743–3746 · PDF page 93 · book page 71 · b01 · navigation · Running heading or folio retained at its original page.
- r485 · Raw 3750–3761 · PDF page 93 · book page 71 · b02 · [[#Evidence r485|evidence]] for [[#^a-83a6b9d67151|a-83a6b9d67151]]
- r486 · Raw 3765–3778 · PDF page 93 · book page 71 · b03 · [[#Evidence r486|evidence]] for [[#^a-83a6b9d67151|a-83a6b9d67151]]
- r487 · Raw 3782–3785 · PDF page 93 · book page 71 · b04 · [[#Evidence r487|evidence]] for [[#^a-83a6b9d67151|a-83a6b9d67151]]
- r488 · Raw 3789–3793 · PDF page 93 · book page 71 · b05 · [[#Evidence r488|evidence]] for [[#^a-83a6b9d67151|a-83a6b9d67151]]
- r489 · Raw 3797–3799 · PDF page 93 · book page 71 · b06 · [[#Evidence r489|evidence]] for [[#^a-77641b50c7b6|a-77641b50c7b6]]
- r490 · Raw 3803–3803 · PDF page 93 · book page 71 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r491 · Raw 3807–3807 · PDF page 94 · book page 72 · visual evidence · metadata · The original rendered page was visually verified as blank.
- s01 · Structured 3–3 · Finite Markov Decision Processes · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Finite Markov Decision Processes · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 69 · book page 47 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF page 69]]

> ````text
> Chapter 3
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 69 · book page 47 · b03 · lines 18–30 · [[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF page 69]]

> ````text
> In this chapter we introduce the formal problem of ﬁnite Markov decision processes, or
> ﬁnite MDPs, which we try to solve in the rest of the book. This problem involves evaluative
> feedback, as in bandits, but also an associative aspect—choosing di↵erent actions in
> di↵erent situations. MDPs are a classical formalization of sequential decision making,
> where actions inﬂuence not just immediate rewards, but also subsequent situations,
> or states, and through those future rewards. Thus MDPs involve delayed reward and
> the need to trade o↵immediate and delayed reward. Whereas in bandit problems we
> estimated the value q⇤(a) of each action a, in MDPs we estimate the value q⇤(s, a) of
> each action a in each state s, or we estimate the value v⇤(s) of each state given optimal
> action selections. These state-dependent quantities are essential to accurately assigning
> credit for long-term consequences to individual action selections.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 69 · book page 47 · b04 · lines 34–43 · [[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF page 69]]

> ````text
> MDPs are a mathematically idealized form of the reinforcement learning problem
> for which precise theoretical statements can be made. We introduce key elements of
> the problem’s mathematical structure, such as returns, value functions, and Bellman
> equations. We try to convey the wide range of applications that can be formulated as
> ﬁnite MDPs. As in all of artiﬁcial intelligence, there is a tension between breadth of
> applicability and mathematical tractability. In this chapter we introduce this tension
> and discuss some of the trade-o↵s and challenges that it implies. Some ways in which
> reinforcement learning can be taken beyond MDPs are treated in Chapter 17.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 69 · book page 47 · b05 · lines 47–50 · [[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF page 69]]

> ````text
> 3.1
> The Agent–Environment Interface
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 69 · book page 47 · b06 · lines 54–59 · [[AI Engineer - Attachments/RLbook2020.pdf#page=69|PDF page 69]]

> ````text
> MDPs are meant to be a straightforward framing of the problem of learning from
> interaction to achieve a goal. The learner and decision maker is called the agent. The
> thing it interacts with, comprising everything outside the agent, is called the environment.
> These interact continually, the agent selecting actions and the environment responding to
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b02 · lines 70–74 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> these actions and presenting new situations to the agent.1 The environment also gives
> rise to rewards, special numerical values that the agent seeks to maximize over time
> through its choice of actions.
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b03 · lines 78–80 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> Agent
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b04 · lines 84–86 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> state
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b05 · lines 90–92 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> St
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b06 · lines 96–99 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> reward
> Rt
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b07 · lines 103–106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> action
> At
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b08 · lines 110–113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> Rt+1
> St+1
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b09 · lines 117–119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> Environment
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b10 · lines 123–125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> Figure 3.1: The agent–environment interaction in a Markov decision process.
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b11 · lines 129–135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> More speciﬁcally, the agent and environment interact at each of a sequence of discrete
> time steps, t = 0, 1, 2, 3, . . ..2 At each time step t, the agent receives some representation
> of the environment’s state, St 2 S, and on that basis selects an action, At 2 A(s).3 One
> time step later, in part as a consequence of its action, the agent receives a numerical
> reward, Rt+1 2 R ⇢R, and ﬁnds itself in a new state, St+1.4 The MDP and agent
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b12 · lines 139–141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> together thereby give rise to a sequence or trajectory that begins like this:
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b13 · lines 145–148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> S0, A0, R1, S1, A1, R2, S2, A2, R3, . . .
> (3.1)
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b14 · lines 152–159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> In a ﬁnite MDP, the sets of states, actions, and rewards (S, A, and R) all have a ﬁnite
> number of elements. In this case, the random variables Rt and St have well deﬁned
> discrete probability distributions dependent only on the preceding state and action. That
> is, for particular values of these random variables, s0 2 S and r 2 R, there is a probability
> of those values occurring at time t, given particular values of the preceding state and
> action:
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b15 · lines 163–167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> p(s0, r|s, a)
> .= Pr{St =s0, Rt =r | St−1 =s, At−1 =a},
> (3.2)
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b16 · lines 171–177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> for all s0, s 2 S, r 2 R, and a 2 A(s). The function p deﬁnes the dynamics of the MDP.
> The dot over the equals sign in the equation reminds us that it is a deﬁnition (in this
> case of the function p) rather than a fact that follows from previous deﬁnitions. The
> dynamics function p : S ⇥R ⇥S ⇥A ! [0, 1] is an ordinary deterministic function of four
> arguments. The ‘|’ in the middle of it comes from the notation for conditional probability,
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b17 · lines 181–184 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> 1We use the terms agent, environment, and action instead of the engineers’ terms controller, controlled
> system (or plant), and control signal because they are meaningful to a wider audience.
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b18 · lines 188–191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> 2We restrict attention to discrete time to keep things as simple as possible, even though many of the
> ideas can be extended to the continuous-time case (e.g., see Bertsekas and Tsitsiklis, 1996; Doya, 1996).
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b19 · lines 195–198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> 3To simplify notation, we sometimes assume the special case in which the action set is the same in all
> states and write it simply as A.
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · b20 · lines 202–206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> ````text
> 4We use Rt+1 instead of Rt to denote the reward due to At because it emphasizes that the next
> reward and next state, Rt+1 and St+1, are jointly determined. Unfortunately, both conventions are
> widely used in the literature.
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 70 · book page 48 · visual evidence · lines 210–210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=70|PDF page 70]]

> Page inventory records 2 embedded image placements and 26 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=70|View original page]]

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b02 · lines 221–224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> but here it just reminds us that p speciﬁes a probability distribution for each choice of s
> and a, that is, that
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b03 · lines 228–231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> p(s0, r|s, a) = 1, for all s 2 S, a 2 A(s).
> (3.3)
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b04 · lines 235–237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> s02S
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b05 · lines 241–243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r2R
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b06 · lines 247–249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b07 · lines 253–255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b08 · lines 259–270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> In a Markov decision process, the probabilities given by p completely characterize the
> environment’s dynamics. That is, the probability of each possible value for St and Rt
> depends on the immediately preceding state and action, St−1 and At−1, and, given them,
> not at all on earlier states and actions. This is best viewed as a restriction not on the
> decision process, but on the state. The state must include information about all aspects
> of the past agent–environment interaction that make a di↵erence for the future. If it
> does, then the state is said to have the Markov property. We will assume the Markov
> property throughout this book, though starting in Part II we will consider approximation
> methods that do not rely on it, and in Chapter 17 we consider how a Markov state can
> be eﬃciently learned and constructed from non-Markov observations.
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b09 · lines 274–278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> From the four-argument dynamics function, p, one can compute anything else one might
> want to know about the environment, such as the state-transition probabilities (which we
> denote, with a slight abuse of notation, as a three-argument function p : S⇥S⇥A ! [0, 1]),
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b10 · lines 282–285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> p(s0|s, a)
> .= Pr{St =s0 | St−1 =s, At−1 =a} =
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b11 · lines 289–292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> p(s0, r|s, a).
> (3.4)
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b12 · lines 296–298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r2R
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b13 · lines 302–304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b14 · lines 308–310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> We can also compute the expected rewards for state–action pairs as a two-argument
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b15 · lines 314–316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> function r : S ⇥A ! R:
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b16 · lines 320–322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b17 · lines 326–329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> p(s0, r|s, a),
> (3.5)
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b18 · lines 333–336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r(s, a)
> .= E[Rt | St−1 =s, At−1 =a] =
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b19 · lines 340–342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r2R
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b20 · lines 346–348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> s02S
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b21 · lines 352–354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b22 · lines 358–360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b23 · lines 364–367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> and the expected rewards for state–action–next-state triples as a three-argument function
> r : S ⇥A ⇥S ! R,
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b24 · lines 371–373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r p(s0, r|s, a)
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b25 · lines 377–380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r(s, a, s0)
> .= E[Rt | St−1 =s, At−1 =a, St = s0] =
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b26 · lines 384–387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> p(s0|s, a) .
> (3.6)
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b27 · lines 391–393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> r2R
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b28 · lines 397–399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> X
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b29 · lines 403–406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> In this book, we usually use the four-argument p function (3.2), but each of these other
> notations are also occasionally convenient.
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 71 · book page 49 · b30 · lines 410–420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=71|PDF page 71]]

> ````text
> The MDP framework is abstract and ﬂexible and can be applied to many di↵erent
> problems in many di↵erent ways. For example, the time steps need not refer to ﬁxed
> intervals of real time; they can refer to arbitrary successive stages of decision making
> and acting. The actions can be low-level controls, such as the voltages applied to the
> motors of a robot arm, or high-level decisions, such as whether or not to have lunch or
> to go to graduate school. Similarly, the states can take a wide variety of forms. They
> can be completely determined by low-level sensations, such as direct sensor readings, or
> they can be more high-level and abstract, such as symbolic descriptions of objects in a
> room. Some of what makes up a state could be based on memory of past sensations or
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b02 · lines 435–442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> even be entirely mental or subjective. For example, an agent could be in the state of not
> being sure where an object is, or of having just been surprised in some clearly deﬁned
> sense. Similarly, some actions might be totally mental or computational. For example,
> some actions might control what an agent chooses to think about, or where it focuses its
> attention. In general, actions can be any decisions we want to learn how to make, and
> states can be anything we can know that might be useful in making them.
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b03 · lines 446–455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> In particular, the boundary between agent and environment is typically not the same
> as the physical boundary of a robot’s or an animal’s body. Usually, the boundary is
> drawn closer to the agent than that. For example, the motors and mechanical linkages of
> a robot and its sensing hardware should usually be considered parts of the environment
> rather than parts of the agent. Similarly, if we apply the MDP framework to a person
> or animal, the muscles, skeleton, and sensory organs should be considered part of the
> environment. Rewards, too, presumably are computed inside the physical bodies of
> natural and artiﬁcial learning systems, but are considered external to the agent.
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b04 · lines 459–471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> The general rule we follow is that anything that cannot be changed arbitrarily by
> the agent is considered to be outside of it and thus part of its environment. We do
> not assume that everything in the environment is unknown to the agent. For example,
> the agent often knows quite a bit about how its rewards are computed as a function of
> its actions and the states in which they are taken. But we always consider the reward
> computation to be external to the agent because it deﬁnes the task facing the agent and
> thus must be beyond its ability to change arbitrarily. In fact, in some cases the agent may
> know everything about how its environment works and still face a diﬃcult reinforcement
> learning task, just as we may know exactly how a puzzle like Rubik’s cube works, but
> still be unable to solve it. The agent–environment boundary represents the limit of the
> agent’s absolute control, not of its knowledge.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b05 · lines 475–483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> The agent–environment boundary can be located at di↵erent places for di↵erent
> purposes. In a complicated robot, many di↵erent agents may be operating at once, each
> with its own boundary. For example, one agent may make high-level decisions which form
> part of the states faced by a lower-level agent that implements the high-level decisions. In
> practice, the agent–environment boundary is determined once one has selected particular
> states, actions, and rewards, and thus has identiﬁed a speciﬁc decision-making task of
> interest.
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b06 · lines 487–497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> The MDP framework is a considerable abstraction of the problem of goal-directed
> learning from interaction. It proposes that whatever the details of the sensory, memory,
> and control apparatus, and whatever objective one is trying to achieve, any problem of
> learning goal-directed behavior can be reduced to three signals passing back and forth
> between an agent and its environment: one signal to represent the choices made by the
> agent (the actions), one signal to represent the basis on which the choices are made (the
> states), and one signal to deﬁne the agent’s goal (the rewards). This framework may not
> be suﬃcient to represent all decision-learning problems usefully, but it has proved to be
> widely useful and applicable.
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 72 · book page 50 · b07 · lines 501–505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=72|PDF page 72]]

> ````text
> Of course, the particular states and actions vary greatly from task to task, and how
> they are represented can strongly a↵ect performance. In reinforcement learning, as in
> other kinds of learning, such representational choices are at present more art than science.
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b02 · lines 520–524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> In this book we o↵er some advice and examples regarding good ways of representing
> states and actions, but our primary focus is on general principles for learning how to
> behave once the representations have been selected.
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b03 · lines 528–543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> Example 3.1: Bioreactor Suppose reinforcement learning is being applied to determine
> moment-by-moment temperatures and stirring rates for a bioreactor (a large vat of
> nutrients and bacteria used to produce useful chemicals).
> The actions in such an
> application might be target temperatures and target stirring rates that are passed to
> lower-level control systems that, in turn, directly activate heating elements and motors to
> attain the targets. The states are likely to be thermocouple and other sensory readings,
> perhaps ﬁltered and delayed, plus symbolic inputs representing the ingredients in the
> vat and the target chemical. The rewards might be moment-by-moment measures of the
> rate at which the useful chemical is produced by the bioreactor. Notice that here each
> state is a list, or vector, of sensor readings and symbolic inputs, and each action is a
> vector consisting of a target temperature and a stirring rate. It is typical of reinforcement
> learning tasks to have states and actions with such structured representations. Rewards,
> on the other hand, are always single numbers.
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b04 · lines 547–558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> Example 3.2: Pick-and-Place Robot
> Consider using reinforcement learning to
> control the motion of a robot arm in a repetitive pick-and-place task. If we want to learn
> movements that are fast and smooth, the learning agent will have to control the motors
> directly and have low-latency information about the current positions and velocities
> of the mechanical linkages. The actions in this case might be the voltages applied to
> each motor at each joint, and the states might be the latest readings of joint angles and
> velocities. The reward might be +1 for each object successfully picked up and placed. To
> encourage smooth movements, on each time step a small, negative reward could be given
> as a function of the moment-to-moment jerkiness of the motion.
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b05 · lines 562–564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> Exercise 3.1 Devise three example tasks of your own that ﬁt into the MDP framework,
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b06 · lines 568–572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> identifying for each its states, actions, and rewards. Make the three examples as di↵erent
> from each other as possible. The framework is abstract and ﬂexible and can be applied in
> many di↵erent ways. Stretch its limits in some way in at least one of your examples. ⇤
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b07 · lines 576–578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> Exercise 3.2 Is the MDP framework adequate to usefully represent all goal-directed
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b08 · lines 582–585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> learning tasks? Can you think of any clear exceptions?
> ⇤
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b09 · lines 589–591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> Exercise 3.3 Consider the problem of driving. You could deﬁne the actions in terms of
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b10 · lines 595–602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> the accelerator, steering wheel, and brake, that is, where your body meets the machine.
> Or you could deﬁne them farther out—say, where the rubber meets the road, considering
> your actions to be tire torques. Or you could deﬁne them farther in—say, where your
> brain meets your body, the actions being muscle twitches to control your limbs. Or you
> could go to a really high level and say that your actions are your choices of where to drive.
> What is the right level, the right place to draw the line between agent and environment?
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 73 · book page 51 · b11 · lines 606–610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=73|PDF page 73]]

> ````text
> On what basis is one location of the line to be preferred over another? Is there any
> fundamental reason for preferring one location over another, or is it a free choice?
> ⇤
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b02 · lines 625–628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> Example 3.3
> Recycling Robot
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b03 · lines 632–646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> A mobile robot has the job of collecting empty soda cans in an oﬃce environment. It
> has sensors for detecting cans, and an arm and gripper that can pick them up and place
> them in an onboard bin; it runs on a rechargeable battery. The robot’s control system
> has components for interpreting sensory information, for navigating, and for controlling
> the arm and gripper. High-level decisions about how to search for cans are made by a
> reinforcement learning agent based on the current charge level of the battery. To make a
> simple example, we assume that only two charge levels can be distinguished, comprising
> a small state set S = {high, low}. In each state, the agent can decide whether to (1)
> actively search for a can for a certain period of time, (2) remain stationary and wait
> for someone to bring it a can, or (3) head back to its home base to recharge its battery.
> When the energy level is high, recharging would always be foolish, so we do not include it
> in the action set for this state. The action sets are then A(high) = {search, wait} and
> A(low) = {search, wait, recharge}.
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b04 · lines 650–657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> The rewards are zero most of the time, but become positive when the robot secures an
> empty can, or large and negative if the battery runs all the way down. The best way to
> ﬁnd cans is to actively search for them, but this runs down the robot’s battery, whereas
> waiting does not. Whenever the robot is searching, the possibility exists that its battery
> will become depleted. In this case the robot must shut down and wait to be rescued
> (producing a low reward). If the energy level is high, then a period of active search can
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b05 · lines 661–675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> always be completed without risk of depleting the battery. A period of searching that
> begins with a high energy level leaves the energy level high with probability ↵and reduces
> it to low with probability 1 −↵. On the other hand, a period of searching undertaken
> when the energy level is low leaves it low with probability β and depletes the battery with
> probability 1 −β. In the latter case, the robot must be rescued, and the battery is then
> recharged back to high. Each can collected by the robot counts as a unit reward, whereas
> a reward of −3 results whenever the robot has to be rescued. Let rsearch and rwait, with
> rsearch > rwait, denote the expected number of cans the robot will collect (and hence the
> expected reward) while searching and while waiting respectively. Finally, suppose that no
> cans can be collected during a run home for recharging, and that no cans can be collected
> on a step in which the battery is depleted. This system is then a ﬁnite MDP, and we
> can write down the transition probabilities and the expected rewards, with dynamics as
> indicated in the table on the left:
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b06 · lines 679–681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> 1, rwait
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b07 · lines 685–687 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> β, rsearch
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b08 · lines 691–693 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> 1−β, −3
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b09 · lines 697–699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> search
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b10 · lines 703–705 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> wait
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b11 · lines 709–711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> recharge
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b12 · lines 715–719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> high
> low
> 1,  0
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b13 · lines 723–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> wait
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b14 · lines 729–731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> search
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b15 · lines 735–791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> s
> a
> s0
> p(s0 |s, a)
> r(s, a, s0)
> high
> search
> high
> ↵
> rsearch
> high
> search
> low
> 1 −↵
> rsearch
> low
> search
> high
> 1 −β
> −3
> low
> search
> low
> β
> rsearch
> high
> wait
> high
> 1
> rwait
> high
> wait
> low
> 0
> -
> low
> wait
> high
> 0
> -
> low
> wait
> low
> 1
> rwait
> low
> recharge
> high
> 1
> 0
> low
> recharge
> low
> 0
> -
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b16 · lines 795–797 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> 1, rwait
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b17 · lines 801–804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> ↵, rsearch
> 1−↵, rsearch
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · b18 · lines 808–812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> ````text
> Note that there is a row in the table for each possible combination of current state, s,
> action, a 2 A(s), and next state, s0. Some transitions have zero probability of occurring,
> so no expected reward is speciﬁed for them. Shown on the right is another useful way of
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 74 · book page 52 · visual evidence · lines 816–816 · [[AI Engineer - Attachments/RLbook2020.pdf#page=74|PDF page 74]]

> Page inventory records 0 embedded image placements and 58 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=74|View original page]]

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b02 · lines 827–838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> summarizing the dynamics of a ﬁnite MDP, as a transition graph. There are two kinds of
> nodes: state nodes and action nodes. There is a state node for each possible state (a large
> open circle labeled by the name of the state), and an action node for each state–action
> pair (a small solid circle labeled by the name of the action and connected by a line to the
> state node). Starting in state s and taking action a moves you along the line from state
> node s to action node (s, a). Then the environment responds with a transition to the next
> state’s node via one of the arrows leaving action node (s, a). Each arrow corresponds to
> a triple (s, s0, a), where s0 is the next state, and we label the arrow with the transition
> probability, p(s0|s, a), and the expected reward for that transition, r(s, a, s0). Note that
> the transition probabilities labeling the arrows leaving an action node always sum to 1.
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b03 · lines 842–848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> Exercise 3.4
> Give a table analogous to that in Example 3.3, but for p(s0, r|s, a). It
> should have columns for s, a, s0, r, and p(s0, r|s, a), and a row for every 4-tuple for which
> p(s0, r|s, a) > 0.
> ⇤
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b04 · lines 852–855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> 3.2
> Goals and Rewards
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b05 · lines 859–866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> In reinforcement learning, the purpose or goal of the agent is formalized in terms of a
> special signal, called the reward, passing from the environment to the agent. At each time
> step, the reward is a simple number, Rt 2 R. Informally, the agent’s goal is to maximize
> the total amount of reward it receives. This means maximizing not immediate reward,
> but cumulative reward in the long run. We can clearly state this informal idea as the
> reward hypothesis:
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b06 · lines 870–874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> That all of what we mean by goals and purposes can be well thought of as
> the maximization of the expected value of the cumulative sum of a received
> scalar signal (called reward).
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b07 · lines 878–881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> The use of a reward signal to formalize the idea of a goal is one of the most distinctive
> features of reinforcement learning.
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b08 · lines 885–895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> Although formulating goals in terms of reward signals might at ﬁrst appear limiting,
> in practice it has proved to be ﬂexible and widely applicable. The best way to see this is
> to consider examples of how it has been, or could be, used. For example, to make a robot
> learn to walk, researchers have provided reward on each time step proportional to the
> robot’s forward motion. In making a robot learn how to escape from a maze, the reward
> is often −1 for every time step that passes prior to escape; this encourages the agent to
> escape as quickly as possible. To make a robot learn to ﬁnd and collect empty soda cans
> for recycling, one might give it a reward of zero most of the time, and then a reward of
> +1 for each can collected. One might also want to give the robot negative rewards when
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b09 · lines 899–903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> it bumps into things or when somebody yells at it. For an agent to learn to play checkers
> or chess, the natural rewards are +1 for winning, −1 for losing, and 0 for drawing and
> for all nonterminal positions.
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 75 · book page 53 · b10 · lines 907–911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=75|PDF page 75]]

> ````text
> You can see what is happening in all of these examples. The agent always learns to
> maximize its reward. If we want it to do something for us, we must provide rewards
> to it in such a way that in maximizing them the agent will also achieve our goals. It
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b02 · lines 926–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> is thus critical that the rewards we set up truly indicate what we want accomplished.
> In particular, the reward signal is not the place to impart to the agent prior knowledge
> about how to achieve what we want it to do.5 For example, a chess-playing agent should
> be rewarded only for actually winning, not for achieving subgoals such as taking its
> opponent’s pieces or aining control of the center of the board. If achieving these sorts
> of subgoals were rewarded, then the agent might ﬁnd a way to achieve them without
> achieving the real goal. For example, it might ﬁnd a way to take the opponent’s pieces
> even at the cost of losing the game.
> The reward signal is your way of communicating to
> the agent what you want achieved, not how you want it achieved.6
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b03 · lines 941–944 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> 3.3
> Returns and Episodes
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b04 · lines 948–956 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> So far we have discussed informally the objective of learning. We have said that the
> agent’s goal is to maximize the cumulative reward it receives in the long run. How might
> this be deﬁned formally? If the sequence of rewards received after time step t is denoted
> Rt+1, Rt+2, Rt+3, . . ., then what precise aspect of this sequence do we wish to maximize?
> In general, we seek to maximize the expected return, where the return, denoted Gt, is
> deﬁned as some speciﬁc function of the reward sequence. In the simplest case the return
> is the sum of the rewards:
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b05 · lines 960–963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> Gt .= Rt+1 + Rt+2 + Rt+3 + · · · + RT ,
> (3.7)
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b06 · lines 967–981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> where T is a ﬁnal time step. This approach makes sense in applications in which there
> is a natural notion of ﬁnal time step, that is, when the agent–environment interaction
> breaks naturally into subsequences, which we call episodes,7 such as plays of a game,
> trips through a maze, or any sort of repeated interaction. Each episode ends in a special
> state called the terminal state, followed by a reset to a standard starting state or to a
> sample from a standard distribution of starting states. Even if you think of episodes as
> ending in di↵erent ways, such as winning and losing a game, the next episode begins
> independently of how the previous one ended. Thus the episodes can all be considered to
> end in the same terminal state, with di↵erent rewards for the di↵erent outcomes. Tasks
> with episodes of this kind are called episodic tasks. In episodic tasks we sometimes need
> to distinguish the set of all nonterminal states, denoted S, from the set of all states plus
> the terminal state, denoted S+. The time of termination, T, is a random variable that
> normally varies from episode to episode.
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b07 · lines 985–992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> On the other hand, in many cases the agent–environment interaction does not break
> naturally into identiﬁable episodes, but goes on continually without limit. For example,
> this would be the natural way to formulate an on-going process-control task, or an
> application to a robot with a long life span. We call these continuing tasks. The return
> formulation (3.7) is problematic for continuing tasks because the ﬁnal time step would be
> T = 1, and the return, which is what we are trying to maximize, could easily be inﬁnite.
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 76 · book page 54 · b08 · lines 996–1000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=76|PDF page 76]]

> ````text
> 5Better places for imparting this kind of prior knowledge are the initial policy or initial value function.
> 6Section 17.4 delves further into the issue of designing e↵ective reward signals.
> 7Episodes are sometimes called “trials” in the literature.
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b02 · lines 1015–1017 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> (For example, suppose the agent receives a reward of +1 at each time step.) Thus, in this
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b03 · lines 1021–1024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> book we usually use a deﬁnition of return that is slightly more complex conceptually but
> much simpler mathematically.
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b04 · lines 1028–1033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> The additional concept that we need is that of discounting. According to this approach,
> the agent tries to select actions so that the sum of the discounted rewards it receives over
> the future is maximized. In particular, it chooses At to maximize the expected discounted
> return:
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b05 · lines 1037–1040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> γkRt+k+1,
> (3.8)
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b06 · lines 1044–1047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Gt
> .= Rt+1 + γRt+2 + γ2Rt+3 + · · · =
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b07 · lines 1051–1053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> k=0
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b08 · lines 1057–1060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> 1
> X
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b09 · lines 1064–1066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> where γ is a parameter, 0 γ 1, called the discount rate.
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b10 · lines 1070–1082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> The discount rate determines the present value of future rewards: a reward received
> k time steps in the future is worth only γk−1 times what it would be worth if it were
> received immediately. If γ < 1, the inﬁnite sum in (3.8) has a ﬁnite value as long as the
> reward sequence {Rk} is bounded. If γ = 0, the agent is “myopic” in being concerned
> only with maximizing immediate rewards: its objective in this case is to learn how to
> choose At so as to maximize only Rt+1. If each of the agent’s actions happened to
> inﬂuence only the immediate reward, not future rewards as well, then a myopic agent
> could maximize (3.8) by separately maximizing each immediate reward. But in general,
> acting to maximize immediate reward can reduce access to future rewards so that the
> return is reduced. As γ approaches 1, the return objective takes future rewards into
> account more strongly; the agent becomes more farsighted.
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b11 · lines 1086–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Returns at successive time steps are related to each other in a way that is important
> for the theory and algorithms of reinforcement learning:
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b12 · lines 1093–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Gt .= Rt+1 + γRt+2 + γ2Rt+3 + γ3Rt+4 + · · ·
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b13 · lines 1099–1101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> = Rt+1 + γ
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b14 · lines 1105–1107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Rt+2 + γRt+3 + γ2Rt+4 + · · ·
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b15 · lines 1111–1114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> = Rt+1 + γGt+1
> (3.9)
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b16 · lines 1118–1120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> #
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b17 · lines 1124–1126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> $
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b18 · lines 1130–1133 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Note that this works for all time steps t < T, even if termination occurs at t + 1, provided
> we deﬁne GT = 0. This often makes it easy to compute returns from reward sequences.
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b19 · lines 1137–1141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Note that although the return (3.8) is a sum of an inﬁnite number of terms, it is still
> ﬁnite if the reward is nonzero and constant—if γ < 1. For example, if the reward is a
> constant +1, then the return is
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b20 · lines 1145–1147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Gt =
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b21 · lines 1151–1153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> k=0
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b22 · lines 1157–1162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> γk =
> 1
> 1 −γ .
> (3.10)
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b23 · lines 1166–1169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> 1
> X
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b24 · lines 1173–1175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> Exercise 3.5 The equations in Section 3.1 are for the continuing case and need to be
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 77 · book page 55 · b25 · lines 1179–1183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=77|PDF page 77]]

> ````text
> modiﬁed (very slightly) to apply to episodic tasks. Show that you know the modiﬁcations
> needed by giving the modiﬁed version of (3.3).
> ⇤
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b02 · lines 1198–1212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Example 3.4: Pole-Balancing
> The objective in this task is to apply
> forces to a cart moving along a track
> so as to keep a pole hinged to the cart
> from falling over: A failure is said to
> occur if the pole falls past a given angle
> from vertical or if the cart runs o↵the
> track.
> The pole is reset to vertical
> after each failure. This task could be
> treated as episodic, where the natural
> episodes are the repeated attempts to balance the pole. The reward in this case could be
> +1 for every time step on which failure did not occur, so that the return at each time
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b03 · lines 1216–1223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> would be the number of steps until failure. In this case, successful balancing forever would
> mean a return of inﬁnity. Alternatively, we could treat pole-balancing as a continuing
> task, using discounting. In this case the reward would be −1 on each failure and zero at
> all other times. The return at each time would then be related to −γK−1, where K is
> the number of time steps before failure (as well as to the times of later failures). In either
> case, the return is maximized by keeping the pole balanced for as long as possible.
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b04 · lines 1227–1234 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Exercise 3.6
> Suppose you treated pole-balancing as an episodic task but also used
> discounting, with all rewards zero except for −1 upon failure. What then would the
> return be at each time? How does this return di↵er from that in the discounted, continuing
> formulation of this task?
> ⇤
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b05 · lines 1238–1240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Exercise 3.7 Imagine that you are designing a robot to run a maze. You decide to give it a
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b06 · lines 1244–1252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> reward of +1 for escaping from the maze and a reward of zero at all other times. The task
> seems to break down naturally into episodes—the successive runs through the maze—so
> you decide to treat it as an episodic task, where the goal is to maximize expected total
> reward (3.7). After running the learning agent for a while, you ﬁnd that it is showing
> no improvement in escaping from the maze. What is going wrong? Have you e↵ectively
> communicated to the agent what you want it to achieve?
> ⇤
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b07 · lines 1256–1258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Exercise 3.8 Suppose γ = 0.5 and the following sequence of rewards is received R1 = −1,
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b08 · lines 1262–1266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> R2 = 2, R3 = 6, R4 = 3, and R5 = 2, with T = 5. What are G0, G1, . . ., G5? Hint:
> Work backwards.
> ⇤
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b09 · lines 1270–1272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Exercise 3.9 Suppose γ = 0.9 and the reward sequence is R1 = 2 followed by an inﬁnite
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b10 · lines 1276–1279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> sequence of 7s. What are G1 and G0?
> ⇤
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · b11 · lines 1283–1286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> ````text
> Exercise 3.10 Prove the second equality in (3.10).
> ⇤
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 78 · book page 56 · visual evidence · lines 1290–1290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=78|PDF page 78]]

> Page inventory records 0 embedded image placements and 14 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=78|View original page]]

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b02 · lines 1301–1304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> 3.4
> Uniﬁed Notation for Episodic and Continuing Tasks
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b03 · lines 1308–1316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> In the preceding section we described two kinds of reinforcement learning tasks, one
> in which the agent–environment interaction naturally breaks down into a sequence of
> separate episodes (episodic tasks), and one in which it does not (continuing tasks). The
> former case is mathematically easier because each action a↵ects only the ﬁnite number of
> rewards subsequently received during the episode. In this book we consider sometimes
> one kind of problem and sometimes the other, but often both. It is therefore useful to
> establish one notation that enables us to talk precisely about both cases simultaneously.
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b04 · lines 1320–1331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> To be precise about episodic tasks requires some additional notation. Rather than one
> long sequence of time steps, we need to consider a series of episodes, each of which consists
> of a ﬁnite sequence of time steps. We number the time steps of each episode starting
> anew from zero. Therefore, we have to refer not just to St, the state representation at
> time t, but to St,i, the state representation at time t of episode i (and similarly for At,i,
> Rt,i, ⇡t,i, Ti, etc.). However, it turns out that when we discuss episodic tasks we almost
> never have to distinguish between di↵erent episodes. We are almost always considering
> a particular episode, or stating something that is true for all episodes. Accordingly, in
> practice we almost always abuse notation slightly by dropping the explicit reference to
> episode number. That is, we write St to refer to St,i, and so on.
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b05 · lines 1335–1341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> We need one other convention to obtain a single notation that covers both episodic
> and continuing tasks. We have deﬁned the return as a sum over a ﬁnite number of terms
> in one case (3.7) and as a sum over an inﬁnite number of terms in the other (3.8). These
> two can be uniﬁed by considering episode termination to be the entering of a special
> absorbing state that transitions only to itself and that generates only rewards of zero. For
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b06 · lines 1345–1347 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> example, consider the state transition diagram:
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b07 · lines 1351–1355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> R1 = +1
> S0
> S1
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b08 · lines 1359–1362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> R2 = +1
> S2
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b09 · lines 1366–1370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> R3 = +1
> R4 = 0
> R5 = 0
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b10 · lines 1374–1376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> . . .
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b11 · lines 1380–1388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> Here the solid square represents the special absorbing state corresponding to the end of an
> episode. Starting from S0, we get the reward sequence +1, +1, +1, 0, 0, 0, . . .. Summing
> these, we get the same return whether we sum over the ﬁrst T rewards (here T = 3) or
> over the full inﬁnite sequence. This remains true even if we introduce discounting. Thus,
> we can deﬁne the return, in general, according to (3.8), using the convention of omitting
> episode numbers when they are not needed, and including the possibility that γ = 1 if the
> sum remains deﬁned (e.g., because all episodes terminate). Alternatively, we can write
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b12 · lines 1392–1395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> γk−t−1Rk,
> (3.11)
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b13 · lines 1399–1401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> Gt .=
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b14 · lines 1405–1407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> k=t+1
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b15 · lines 1411–1414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> T
> X
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · b16 · lines 1418–1421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> ````text
> including the possibility that T = 1 or γ = 1 (but not both). We use these conventions
> throughout the rest of the book to simplify notation and to express the close parallels
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 79 · book page 57 · visual evidence · lines 1425–1425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=79|PDF page 79]]

> Page inventory records 0 embedded image placements and 25 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=79|View original page]]

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b02 · lines 1436–1440 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> between episodic and continuing tasks.
> (Later, in Chapter 10, we will introduce a
> formulation that is both continuing and undiscounted.)
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b03 · lines 1444–1447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> 3.5
> Policies and Value Functions
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b04 · lines 1451–1459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Almost all reinforcement learning algorithms involve estimating value functions—functions
> of states (or of state–action pairs) that estimate how good it is for the agent to be in a
> given state (or how good it is to perform a given action in a given state). The notion
> of “how good” here is deﬁned in terms of future rewards that can be expected, or, to
> be precise, in terms of expected return. Of course the rewards the agent can expect to
> receive in the future depend on what actions it will take. Accordingly, value functions
> are deﬁned with respect to particular ways of acting, called policies.
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b05 · lines 1463–1470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Formally, a policy is a mapping from states to probabilities of selecting each possible
> action. If the agent is following policy ⇡at time t, then ⇡(a|s) is the probability that
> At = a if St = s. Like p, ⇡is an ordinary function; the “|” in the middle of ⇡(a|s)
> merely reminds us that it deﬁnes a probability distribution over a 2 A(s) for each s 2 S.
> Reinforcement learning methods specify how the agent’s policy is changed as a result of
> its experience.
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b06 · lines 1474–1476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Exercise 3.11 If the current state is St, and actions are selected according to a stochastic
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b07 · lines 1480–1486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> policy ⇡, then what is the expectation of Rt+1 in terms of ⇡and the four-argument
> function p (3.2)?
> ⇤
> The value function of a state s under a policy ⇡, denoted v⇡(s), is the expected return
> when starting in s and following ⇡thereafter. For MDPs, we can deﬁne v⇡formally by
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b08 · lines 1490–1492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> γkRt+k+1
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b09 · lines 1496–1499 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> , for all s 2 S,
> (3.12)
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b10 · lines 1503–1506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> v⇡(s)
> .= E⇡[Gt | St =s] = E⇡
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b11 · lines 1510–1512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> #
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b12 · lines 1516–1518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> k=0
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b13 · lines 1522–1525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> " 1
> X
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b14 · lines 1529–1531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> 44444 St =s
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b15 · lines 1535–1539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> where E⇡[·] denotes the expected value of a random variable given that the agent follows
> policy ⇡, and t is any time step. Note that the value of the terminal state, if any, is
> always zero. We call the function v⇡the state-value function for policy ⇡.
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b16 · lines 1543–1547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Similarly, we deﬁne the value of taking action a in state s under a policy ⇡, denoted
> q⇡(s, a), as the expected return starting from s, taking the action a, and thereafter
> following policy ⇡:
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b17 · lines 1551–1554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> .
> (3.13)
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b18 · lines 1558–1560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> γkRt+k+1
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b19 · lines 1564–1567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> q⇡(s, a)
> .= E⇡[Gt | St =s, At = a] = E⇡
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b20 · lines 1571–1573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> #
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b21 · lines 1577–1579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> k=0
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b22 · lines 1583–1586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> " 1
> X
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b23 · lines 1590–1592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> We call q⇡the action-value function for policy ⇡.
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b24 · lines 1596–1598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> 44444 St =s, At =a
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b25 · lines 1602–1605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Exercise 3.12 Give an equation for v⇡in terms of q⇡and ⇡.
> ⇤
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 80 · book page 58 · b26 · lines 1609–1616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=80|PDF page 80]]

> ````text
> Exercise 3.13 Give an equation for q⇡in terms of v⇡and the four-argument p.
> ⇤
> The value functions v⇡and q⇡can be estimated from experience. For example, if an
> agent follows policy ⇡and maintains an average, for each state encountered, of the actual
> returns that have followed that state, then the average will converge to the state’s value,
> v⇡(s), as the number of times that state is encountered approaches inﬁnity. If separate
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b02 · lines 1631–1635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> averages are kept for each action taken in each state, then these averages will similarly
> converge to the action values, q⇡(s, a). We call estimation methods of this kind Monte
> Carlo methods because they involve averaging over many random samples of actual returns.
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b03 · lines 1639–1647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> These kinds of methods are presented in Chapter 5. Of course, if there are very many
> states, then it may not be practical to keep separate averages for each state individually.
> Instead, the agent would have to maintain v⇡and q⇡as parameterized functions (with
> fewer parameters than states) and adjust the parameters to better match the observed
> returns. This can also produce accurate estimates, although much depends on the nature
> of the parameterized function approximator. These possibilities are discussed in Part II
> of the book.
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b04 · lines 1651–1657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> A fundamental property of value functions used throughout reinforcement learning and
> dynamic programming is that they satisfy recursive relationships similar to that which
> we have already established for the return (3.9). For any policy ⇡and any state s, the
> following consistency condition holds between the value of s and the value of its possible
> successor states:
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b05 · lines 1661–1663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> v⇡(s) .= E⇡[Gt | St =s]
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b06 · lines 1667–1670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> = E⇡[Rt+1 + γGt+1 | St =s]
> (by (3.9))
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b07 · lines 1674–1676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> =
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b08 · lines 1680–1682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> ⇡(a|s)
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b09 · lines 1686–1688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b10 · lines 1692–1694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> r + γE⇡[Gt+1|St+1 =s0]
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b11 · lines 1698–1700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> a
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b12 · lines 1704–1706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> r
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b13 · lines 1710–1712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> s0
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b14 · lines 1716–1718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> h
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b15 · lines 1722–1724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> i
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b16 · lines 1728–1730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> X
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b17 · lines 1734–1736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> X
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b18 · lines 1740–1742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> X
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b19 · lines 1746–1748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> =
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b20 · lines 1752–1754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b21 · lines 1758–1760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> ⇡(a|s)
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b22 · lines 1764–1766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b23 · lines 1770–1774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> ,
> for all s 2 S,
> (3.14)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b24 · lines 1778–1780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> a
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b25 · lines 1784–1786 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> s0,r
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b26 · lines 1790–1792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> h
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b27 · lines 1796–1798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> i
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b28 · lines 1802–1804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> X
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b29 · lines 1808–1810 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> X
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b30 · lines 1814–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> where it is implicit that the actions, a, are taken from the set A(s), that the next states,
> s0, are taken from the set S (or from S+ in the case of an episodic problem), and that
> the rewards, r, are taken from the set R. Note also how in the last equation we have
> merged the two sums, one over all the values of s0 and the other over all the values of r,
> into one sum over all the possible values of both. We use this kind of merged sum often
> to simplify formulas. Note how the ﬁnal expression can be read easily as an expected
> value. It is really a sum over all values of the three variables, a, s0, and r. For each triple,
> we compute its probability, ⇡(a|s)p(s0, r|s, a), weight the quantity in brackets by that
> probability, then sum over all possibilities to get an expected value.
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b31 · lines 1828–1830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> s
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b32 · lines 1834–1836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> ⇡
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b33 · lines 1840–1842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> a
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b34 · lines 1846–1848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> ⇡
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b35 · lines 1852–1855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> r
> p
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b36 · lines 1859–1861 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> s0
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b37 · lines 1865–1867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> Backup diagram for v⇡
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · b38 · lines 1871–1885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> ````text
> Equation (3.14) is the Bellman equation for v⇡. It expresses
> a relationship between the value of a state and the values of
> its successor states. Think of looking ahead from a state to its
> possible successor states, as suggested by the diagram to the
> right. Each open circle represents a state and each solid circle
> represents a state–action pair. Starting from state s, the root
> node at the top, the agent could take any of some set of actions—
> three are shown in the diagram—based on its policy ⇡. From
> each of these, the environment could respond with one of several next states, s0 (two are
> shown in the ﬁgure), along with a reward, r, depending on its dynamics given by the
> function p. The Bellman equation (3.14) averages over all the possibilities, weighting each
> by its probability of occurring. It states that the value of the start state must equal the
> (discounted) value of the expected next state, plus the reward expected along the way.
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 81 · book page 59 · visual evidence · lines 1889–1889 · [[AI Engineer - Attachments/RLbook2020.pdf#page=81|PDF page 81]]

> Page inventory records 0 embedded image placements and 48 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=81|View original page]]

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b02 · lines 1900–1911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> The value function v⇡is the unique solution to its Bellman equation. We show in
> subsequent chapters how this Bellman equation forms the basis of a number of ways to
> compute, approximate, and learn v⇡. We call diagrams like that above backup diagrams
> because they diagram relationships that form the basis of the update or backup operations
> that are at the heart of reinforcement learning methods. These operations transfer
> value information back to a state (or a state–action pair) from its successor states (or
> state–action pairs). We use backup diagrams throughout the book to provide graphical
> summaries of the algorithms we discuss. (Note that, unlike transition graphs, the state
> nodes of backup diagrams do not necessarily represent distinct states; for example, a
> state might be its own successor.)
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b03 · lines 1915–1924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> Example 3.5: Gridworld Figure 3.2 (left) shows a rectangular gridworld representation
> of a simple ﬁnite MDP. The cells of the grid correspond to the states of the environment. At
> each cell, four actions are possible: north, south, east, and west, which deterministically
> cause the agent to move one cell in the respective direction on the grid. Actions that
> would take the agent o↵the grid leave its location unchanged, but also result in a reward
> of −1. Other actions result in a reward of 0, except those that move the agent out of the
> special states A and B. From state A, all four actions yield a reward of +10 and take the
> agent to A0. From state B, all actions yield a reward of +5 and take the agent to B0.
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b04 · lines 1928–1930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> 3.3 8.8 4.4 5.3 1.5
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b05 · lines 1934–1937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> A
> B
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b06 · lines 1941–1943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> +5
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b07 · lines 1947–1949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> 1.5 3.0 2.3 1.9 0.5
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b08 · lines 1953–1955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> 0.1 0.7 0.7 0.4 -0.4
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b09 · lines 1959–1962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> B'
> +10
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b10 · lines 1966–1968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> -1.0 -0.4 -0.4 -0.6 -1.2
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b11 · lines 1972–1974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> Actions
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b12 · lines 1978–1980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> -1.9 -1.3 -1.2 -1.4 -2.0
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b13 · lines 1984–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> A'
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b14 · lines 1990–1993 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> Figure 3.2: Gridworld example: exceptional reward dynamics (left) and state-value function
> for the equiprobable random policy (right).
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b15 · lines 1997–2000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> Suppose the agent selects all four actions with equal probability in all states. Figure 3.2
> (right) shows the value function, v⇡, for this policy, for the discounted reward case with
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b16 · lines 2004–2007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> γ = 0.9. This value function was computed by solving the system of linear equations
> (3.14). Notice the negative values near the lower edge; these are the result of the high
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b17 · lines 2011–2019 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> probability of hitting the edge of the grid there under the random policy. State A is
> the best state to be in under this policy. Note that A’s expected return is less than its
> immediate reward of 10, because from A the agent is taken to state A0 from which it is
> likely to run into the edge of the grid. State B, on the other hand, is valued more than
> its immediate reward of 5, because from B the agent is taken to B0 which has a positive
> value. From B0 the expected penalty (negative reward) for possibly running into an edge
> is more than compensated for by the expected gain for possibly stumbling onto A or B.
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b18 · lines 2023–2025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> Exercise 3.14 The Bellman equation (3.14) must hold for each state for the value function
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · b19 · lines 2029–2033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> ````text
> v⇡shown in Figure 3.2 (right) of Example 3.5. Show numerically that this equation holds
> for the center state, valued at +0.7, with respect to its four neighboring states, valued at
> +2.3, +0.4, −0.4, and +0.7. (These numbers are accurate only to one decimal place.) ⇤
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 82 · book page 60 · visual evidence · lines 2037–2037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=82|PDF page 82]]

> Page inventory records 0 embedded image placements and 69 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=82|View original page]]

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b02 · lines 2048–2057 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Exercise 3.15
> In the gridworld example, rewards are positive for goals, negative for
> running into the edge of the world, and zero the rest of the time. Are the signs of these
> rewards important, or only the intervals between them? Prove, using (3.8), that adding a
> constant c to all the rewards adds a constant, vc, to the values of all states, and thus
> does not a↵ect the relative values of any states under any policies. What is vc in terms
> of c and γ?
> ⇤
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b03 · lines 2061–2063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Exercise 3.16 Now consider adding a constant c to all the rewards in an episodic task,
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b04 · lines 2067–2071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> such as maze running. Would this have any e↵ect, or would it leave the task unchanged
> as in the continuing task above? Why or why not? Give an example.
> ⇤
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b05 · lines 2075–2084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Example 3.6: Golf
> To formulate playing a hole of golf as a reinforcement learning
> task, we count a penalty (negative reward) of −1 for each stroke until we hit the ball
> into the hole. The state is the location of the ball. The value of a state is the negative of
> the number of strokes to the hole from that location. Our actions are how we aim and
> swing at the ball, of course, and which club we select. Let us take the former as given
> and consider just the choice of club, which we assume is either a putter or a driver. The
> upper part of Figure 3.3 shows a possible state-value function, vputt(s), for the policy that
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b06 · lines 2088–2090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !4
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b07 · lines 2094–2096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> putt
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b08 · lines 2100–2102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !3
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b09 · lines 2106–2108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> V
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b10 · lines 2112–2114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> sand
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b11 · lines 2118–2121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !"
> vputt
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b12 · lines 2125–2127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !1
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b13 · lines 2131–2135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !2
> !2
> !3
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b14 · lines 2139–2141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !1
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b15 · lines 2145–2147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> 0
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b16 · lines 2151–2153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !4
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b17 · lines 2157–2159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> green
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b18 · lines 2163–2165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> s a
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b19 · lines 2169–2171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> n
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b20 · lines 2175–2178 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !5
> !6
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b21 · lines 2182–2184 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> d
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b22 · lines 2188–2190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !4
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b23 · lines 2194–2196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !"
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b24 · lines 2200–2203 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !3
> !2
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b25 · lines 2207–2209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Q*(s,driver)
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b26 · lines 2213–2215 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> q⇤(s, driver)
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b27 · lines 2219–2221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> sand
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b28 · lines 2225–2227 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !2
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b29 · lines 2231–2233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> 0
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b30 · lines 2237–2239 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !1
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b31 · lines 2243–2245 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !2
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b32 · lines 2249–2251 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> s a
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b33 · lines 2255–2257 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> green
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b34 · lines 2261–2263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> n
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b35 · lines 2267–2269 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> !3
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b36 · lines 2273–2275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> d
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b37 · lines 2279–2283 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Figure 3.3: A golf example: the state-value func-
> tion for putting (upper) and the optimal action-
> value function for using the driver (lower).
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b38 · lines 2287–2312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> always uses the putter.
> The terminal
> state in-the-hole has a value of 0. From
> anywhere on the green we assume we can
> make a putt; these states have value −1.
> O↵the green we cannot reach the hole by
> putting, and the value is lower. If we can
> reach the green from a state by putting,
> then that state must have value one less
> than the green’s value, that is, −2. For
> simplicity, let us assume we can putt very
> precisely and deterministically, but with
> a limited range. This gives us the sharp
> contour line labeled −2 in the ﬁgure; all
> locations between that line and the green
> require exactly two strokes to complete
> the hole. Similarly, any location within
> putting range of the −2 contour line must
> have a value of −3, and so on to get all the
> contour lines shown in the ﬁgure. Putting
> doesn’t get us out of sand traps, so they
> have a value of −1. Overall, it takes us
> six strokes to get from the tee to the hole
> by putting.
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b39 · lines 2316–2318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> s, a
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b40 · lines 2322–2324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> r
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b41 · lines 2328–2330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> p
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b42 · lines 2334–2336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> s0
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b43 · lines 2340–2343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> a0
> ⇡
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b44 · lines 2347–2349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> q⇡backup diagram
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · b45 · lines 2353–2361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> ````text
> Exercise 3.17 What is the Bellman equation for action values, that
> is, for q⇡? It must give the action value q⇡(s, a) in terms of the action
> values, q⇡(s0, a0), of possible successors to the state–action pair (s, a).
> Hint: The backup diagram to the right corresponds to this equation.
> Show the sequence of equations analogous to (3.14), but for action
> values.
> ⇤
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 83 · book page 61 · visual evidence · lines 2365–2365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=83|PDF page 83]]

> Page inventory records 0 embedded image placements and 78 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=83|View original page]]

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b02 · lines 2376–2378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> Exercise 3.18 The value of a state depends on the values of the actions possible in that
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b03 · lines 2382–2386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> state and on how likely each action is to be taken under the current policy. We can
> think of this in terms of a small backup diagram rooted at the state and considering each
> possible action:
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b04 · lines 2390–2392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> v⇡(s)
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b05 · lines 2396–2400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> s
> taken with
> probability ⇡(a|s)
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b06 · lines 2404–2415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> q⇡(s, a)
> a1
> a2
> a3
> Give the equation corresponding to this intuition and diagram for the value at the root
> node, v⇡(s), in terms of the value at the expected leaf node, q⇡(s, a), given St = s. This
> equation should include an expectation conditioned on following the policy, ⇡. Then give
> a second equation in which the expected value is written out explicitly in terms of ⇡(a|s)
> such that no expected value notation appears in the equation.
> ⇤
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b07 · lines 2419–2421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> Exercise 3.19 The value of an action, q⇡(s, a), depends on the expected next reward and
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b08 · lines 2425–2429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> the expected sum of the remaining rewards. Again we can think of this in terms of a
> small backup diagram, this one rooted at an action (state–action pair) and branching to
> the possible next states:
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b09 · lines 2433–2435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> expected
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b10 · lines 2439–2442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> s, a
> q⇡(s, a)
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b11 · lines 2446–2448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> rewards
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b12 · lines 2452–2457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> r1
> r2
> r3
> v⇡(s0)
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b13 · lines 2461–2463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> s0
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b14 · lines 2467–2470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> 3
> s0
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b15 · lines 2474–2477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> 2
> s0
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b16 · lines 2481–2483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> 1
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b17 · lines 2487–2492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> Give the equation corresponding to this intuition and diagram for the action value,
> q⇡(s, a), in terms of the expected next reward, Rt+1, and the expected next state value,
> v⇡(St+1), given that St =s and At =a. This equation should include an expectation but
> not one conditioned on following the policy. Then give a second equation, writing out the
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b18 · lines 2496–2500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> expected value explicitly in terms of p(s0, r|s, a) deﬁned by (3.2), such that no expected
> value notation appears in the equation.
> ⇤
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b19 · lines 2504–2507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> 3.6
> Optimal Policies and Optimal Value Functions
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b20 · lines 2511–2521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> Solving a reinforcement learning task means, roughly, ﬁnding a policy that achieves a lot
> of reward over the long run. For ﬁnite MDPs, we can precisely deﬁne an optimal policy
> in the following way. Value functions deﬁne a partial ordering over policies. A policy ⇡is
> deﬁned to be better than or equal to a policy ⇡0 if its expected return is greater than
> or equal to that of ⇡0 for all states. In other words, ⇡≥⇡0 if and only if v⇡(s) ≥v⇡0(s)
> for all s 2 S. There is always at least one policy that is better than or equal to all other
> policies. This is an optimal policy. Although there may be more than one, we denote all
> the optimal policies by ⇡⇤. They share the same state-value function, called the optimal
> state-value function, denoted v⇤, and deﬁned as
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b21 · lines 2525–2529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> ⇡
> v⇡(s),
> (3.15)
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b22 · lines 2533–2535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> v⇤(s) .= max
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · b23 · lines 2539–2541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> ````text
> for all s 2 S.
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 84 · book page 62 · visual evidence · lines 2545–2545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=84|PDF page 84]]

> Page inventory records 0 embedded image placements and 54 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=84|View original page]]

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b02 · lines 2556–2559 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> Optimal policies also share the same optimal action-value function, denoted q⇤, and
> deﬁned as
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b03 · lines 2563–2567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> ⇡
> q⇡(s, a),
> (3.16)
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b04 · lines 2571–2573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> q⇤(s, a) .= max
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b05 · lines 2577–2581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> for all s 2 S and a 2 A(s). For the state–action pair (s, a), this function gives the
> expected return for taking action a in state s and thereafter following an optimal policy.
> Thus, we can write q⇤in terms of v⇤as follows:
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b06 · lines 2585–2588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> q⇤(s, a) = E[Rt+1 + γv⇤(St+1) | St =s, At =a] .
> (3.17)
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b07 · lines 2592–2607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> Example 3.7: Optimal Value Functions for Golf
> The lower part of Figure 3.3
> shows the contours of a possible optimal action-value function q⇤(s, driver). These are
> the values of each state if we ﬁrst play a stroke with the driver and afterward select either
> the driver or the putter, whichever is better. The driver enables us to hit the ball farther,
> but with less accuracy. We can reach the hole in one shot using the driver only if we
> are already very close; thus the −1 contour for q⇤(s, driver) covers only a small portion
> of the green. If we have two strokes, however, then we can reach the hole from much
> farther away, as shown by the −2 contour. In this case we don’t have to drive all the way
> to within the small −1 contour, but only to anywhere on the green; from there we can
> use the putter. The optimal action-value function gives the values after committing to a
> particular ﬁrst action, in this case, to the driver, but afterward using whichever actions
> are best. The −3 contour is still farther out and includes the starting tee. From the tee,
> the best sequence of actions is two drives and one putt, sinking the ball in three strokes.
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b08 · lines 2611–2617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> Because v⇤is the value function for a policy, it must satisfy the self-consistency
> condition given by the Bellman equation for state values (3.14). Because it is the optimal
> value function, however, v⇤’s consistency condition can be written in a special form
> without reference to any speciﬁc policy. This is the Bellman equation for v⇤, or the
> Bellman optimality equation. Intuitively, the Bellman optimality equation expresses the
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b09 · lines 2621–2624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> fact that the value of a state under an optimal policy must equal the expected return for
> the best action from that state:
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b10 · lines 2628–2630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> v⇤(s) = max
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b11 · lines 2634–2636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> a2A(s) q⇡⇤(s, a)
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b12 · lines 2640–2642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> = max
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b13 · lines 2646–2649 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> a
> E⇡⇤[Gt | St =s, At =a]
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b14 · lines 2653–2655 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> = max
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b15 · lines 2659–2663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> a
> E⇡⇤[Rt+1 + γGt+1 | St =s, At =a]
> (by (3.9))
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b16 · lines 2667–2669 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> = max
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b17 · lines 2673–2677 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> a
> E[Rt+1 + γv⇤(St+1) | St =s, At =a]
> (3.18)
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b18 · lines 2681–2683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> = max
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b19 · lines 2687–2690 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> .
> (3.19)
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b20 · lines 2694–2696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> a
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b21 · lines 2700–2702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> r + γv⇤(s0)
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b22 · lines 2706–2708 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b23 · lines 2712–2714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> s0,r
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b24 · lines 2718–2720 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> X
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b25 · lines 2724–2726 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> ⇥
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 85 · book page 63 · b26 · lines 2730–2732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=85|PDF page 85]]

> ````text
> ⇤
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b02 · lines 2747–2750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> The last two equations are two forms of the Bellman optimality equation for v⇤. The
> Bellman optimality equation for q⇤is
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b03 · lines 2754–2756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> Rt+1 + γ max
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b04 · lines 2760–2764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> q⇤(s, a)
> =
> E
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b05 · lines 2768–2770 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> a0 q⇤(St+1, a0)
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b06 · lines 2774–2776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> h
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b07 · lines 2780–2782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> =
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b08 · lines 2786–2788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> r + γ max
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b09 · lines 2792–2795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> .
> (3.20)
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b10 · lines 2799–2802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> 444 St = s, At = a
> i
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b11 · lines 2806–2808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> a0 q⇤(s0, a0)
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b12 · lines 2812–2814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b13 · lines 2818–2820 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> s0,r
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b14 · lines 2824–2826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> h
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b15 · lines 2830–2832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> i
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b16 · lines 2836–2838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> X
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b17 · lines 2842–2850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> The backup diagrams in the ﬁgure below show graphically the spans of future states
> and actions considered in the Bellman optimality equations for v⇤and q⇤. These are the
> same as the backup diagrams for v⇡and q⇡presented earlier except that arcs have been
> added at the agent’s choice points to represent that the maximum over that choice is
> taken rather than the expected value given some policy. The backup diagram on the left
> graphically represents the Bellman optimality equation (3.19) and the backup diagram
> on the right graphically represents (3.20).
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b18 · lines 2854–2856 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> s, a
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b19 · lines 2860–2862 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> s
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b20 · lines 2866–2869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> (v⇤)
> (q⇤)
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b21 · lines 2873–2875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> r
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b22 · lines 2879–2881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> max
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b23 · lines 2885–2887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> a
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b24 · lines 2891–2893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> s0
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b25 · lines 2897–2899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> max
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b26 · lines 2903–2905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> r
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b27 · lines 2909–2911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> s0
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b28 · lines 2915–2917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> a0
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b29 · lines 2921–2923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> Figure 3.4: Backup diagrams for v⇤and q⇤
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b30 · lines 2927–2934 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> For ﬁnite MDPs, the Bellman optimality equation for v⇤(3.19) has a unique solution.
> The Bellman optimality equation is actually a system of equations, one for each state, so
> if there are n states, then there are n equations in n unknowns. If the dynamics p of the
> environment are known, then in principle one can solve this system of equations for v⇤
> using any one of a variety of methods for solving systems of nonlinear equations. One
> can solve a related set of equations for q⇤.
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · b31 · lines 2938–2954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> ````text
> Once one has v⇤, it is relatively easy to determine an optimal policy. For each state
> s, there will be one or more actions at which the maximum is obtained in the Bellman
> optimality equation. Any policy that assigns nonzero probability only to these actions is
> an optimal policy. You can think of this as a one-step search. If you have the optimal
> value function, v⇤, then the actions that appear best after a one-step search will be optimal
> actions. Another way of saying this is that any policy that is greedy with respect to the
> optimal evaluation function v⇤is an optimal policy. The term greedy is used in computer
> science to describe any search or decision procedure that selects alternatives based only
> on local or immediate considerations, without considering the possibility that such a
> selection may prevent future access to even better alternatives. Consequently, it describes
> policies that select actions based only on their short-term consequences. The beauty of v⇤
> is that if one uses it to evaluate the short-term consequences of actions—speciﬁcally, the
> one-step consequences—then a greedy policy is actually optimal in the long-term sense in
> which we are interested because v⇤already takes into account the reward consequences of
> all possible future behavior. By means of v⇤, the optimal expected long-term return is
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 86 · book page 64 · visual evidence · lines 2958–2958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=86|PDF page 86]]

> Page inventory records 0 embedded image placements and 85 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=86|View original page]]

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b02 · lines 2969–2972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> turned into a quantity that is locally and immediately available for each state. Hence, a
> one-step-ahead search yields the long-term optimal actions.
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b03 · lines 2976–2986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> Having q⇤makes choosing optimal actions even easier. With q⇤, the agent does not
> even have to do a one-step-ahead search: for any state s, it can simply ﬁnd any action
> that maximizes q⇤(s, a). The action-value function e↵ectively caches the results of all
> one-step-ahead searches. It provides the optimal expected long-term return as a value
> that is locally and immediately available for each state–action pair. Hence, at the cost of
> representing a function of state–action pairs, instead of just of states, the optimal action-
> value function allows optimal actions to be selected without having to know anything
> about possible successor states and their values, that is, without having to know anything
> about the environment’s dynamics.
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b04 · lines 2990–2997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> Example 3.8: Solving the Gridworld Suppose we solve the Bellman equation for v⇤
> for the simple grid task introduced in Example 3.5 and shown again in Figure 3.5 (left).
> Recall that state A is followed by a reward of +10 and transition to state A0, while state
> B is followed by a reward of +5 and transition to state B0. Figure 3.5 (middle) shows the
> optimal value function, and Figure 3.5 (right) shows the corresponding optimal policies.
> Where there are multiple arrows in a cell, all of the corresponding actions are optimal.
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b05 · lines 3001–3003 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 22.0 24.4 22.0 19.4 17.5
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b06 · lines 3007–3010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> A
> B
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b07 · lines 3014–3016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> +5
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b08 · lines 3020–3022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 19.8 22.0 19.8 17.8 16.0
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b09 · lines 3026–3028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 17.8 19.8 17.8 16.0 14.4
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b10 · lines 3032–3035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> B'
> +10
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b11 · lines 3039–3041 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 16.0 17.8 16.0 14.4 13.0
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b12 · lines 3045–3047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 14.4 16.0 14.4 13.0 11.7
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b13 · lines 3051–3053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> A'
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b14 · lines 3057–3061 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> a) gridworld
> b) V*
> c) !*
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b15 · lines 3065–3071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> v*
> π*
> Gridworld
> v⇤
> ⇡⇤
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b16 · lines 3075–3077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> Figure 3.5: Optimal solutions to the gridworld example.
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b17 · lines 3081–3085 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> Example 3.9: Bellman Optimality Equations for the Recycling Robot
> Using
> (3.19), we can explicitly give the Bellman optimality equation for the recycling robot
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b18 · lines 3089–3094 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> example. To make things more compact, we abbreviate the states high and low, and the
> actions search, wait, and recharge respectively by h, l, s, w, and re. Because there are
> only two states, the Bellman optimality equation consists of two equations. The equation
> for v⇤(h) can be written as follows:
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b19 · lines 3098–3102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> v⇤(h)
> =
> max
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b20 · lines 3106–3108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> p(h|h, w)[r(h, w, h) + γv⇤(h)] + p(l|h, w)[r(h, w, l) + γv⇤(l)]
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b21 · lines 3112–3114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> ⇢p(h|h, s)[r(h, s, h) + γv⇤(h)] + p(l|h, s)[r(h, s, l) + γv⇤(l)],
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b22 · lines 3118–3120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 5
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b23 · lines 3124–3127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> =
> max
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b24 · lines 3131–3134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> ↵[rs + γv⇤(h)] + (1 −↵)[rs + γv⇤(l)],
> 1[rw + γv⇤(h)] + 0[rw + γv⇤(l)]
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b25 · lines 3138–3140 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> ⇢
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b26 · lines 3144–3146 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 5
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b27 · lines 3150–3153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> =
> max
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b28 · lines 3157–3159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> rw + γv⇤(h)
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b29 · lines 3163–3165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> ⇢rs + γ[↵v⇤(h) + (1 −↵)v⇤(l)],
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · b30 · lines 3169–3172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> ````text
> 5
> .
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 87 · book page 65 · visual evidence · lines 3176–3176 · [[AI Engineer - Attachments/RLbook2020.pdf#page=87|PDF page 87]]

> Page inventory records 0 embedded image placements and 127 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=87|View original page]]

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b02 · lines 3187–3189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> Following the same procedure for v⇤(l) yields the equation
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b03 · lines 3193–3195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> v⇤(l) = max
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b04 · lines 3199–3202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> 8
> <
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b05 · lines 3206–3209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> 9
> =
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b06 · lines 3213–3217 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> βrs −3(1 −β) + γ[(1 −β)v⇤(h) + βv⇤(l)],
> rw + γv⇤(l),
> γv⇤(h)
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b07 · lines 3221–3223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> :
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b08 · lines 3227–3229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> ; .
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b09 · lines 3233–3237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> For any choice of rs, rw, ↵, β, and γ, with 0 γ < 1, 0 ↵, β 1, there is exactly
> one pair of numbers, v⇤(h) and v⇤(l), that simultaneously satisfy these two nonlinear
> equations.
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b10 · lines 3241–3256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> Explicitly solving the Bellman optimality equation provides one route to ﬁnding an
> optimal policy, and thus to solving the reinforcement learning problem. However, this
> solution is rarely directly useful. It is akin to an exhaustive search, looking ahead at
> all possibilities, computing their probabilities of occurrence and their desirabilities in
> terms of expected rewards. This solution relies on at least three assumptions that are
> rarely true in practice: (1) the dynamics of the environment are accurately known; (2)
> computational resources are suﬃcient to complete the calculation; and (3) the states
> have the Markov property. For the kinds of tasks in which we are interested, one is
> generally not able to implement this solution exactly because various combinations of
> these assumptions are violated. For example, although the ﬁrst and third assumptions
> present no problems for the game of backgammon, the second is a major impediment.
> Because the game has about 1020 states, it would take thousands of years on today’s
> fastest computers to solve the Bellman equation for v⇤, and the same is true for ﬁnding
> q⇤. In reinforcement learning one typically has to settle for approximate solutions.
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b11 · lines 3260–3271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> Many di↵erent decision-making methods can be viewed as ways of approximately
> solving the Bellman optimality equation. For example, heuristic search methods can be
> viewed as expanding the right-hand side of (3.19) several times, up to some depth, forming
> a “tree” of possibilities, and then using a heuristic evaluation function to approximate
> v⇤at the “leaf” nodes. (Heuristic search methods such as A⇤are almost always based
> on the episodic case.) The methods of dynamic programming can be related even more
> closely to the Bellman optimality equation. Many reinforcement learning methods can
> be clearly understood as approximately solving the Bellman optimality equation, using
> actual experienced transitions in place of knowledge of the expected transitions. We
> consider a variety of such methods in the following chapters.
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b12 · lines 3275–3277 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> Exercise 3.20 Draw or describe the optimal state-value function for the golf example. ⇤
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b13 · lines 3281–3283 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> Exercise 3.21 Draw or describe the contours of the optimal action-value function for
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b14 · lines 3287–3290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> putting, q⇤(s, putter), for the golf example.
> ⇤
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b15 · lines 3294–3299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> +2
> 0
> 0
> +1
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · b16 · lines 3303–3314 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> ````text
> left
> right
> Exercise 3.22 Consider the continuing MDP shown to the
> right. The only decision to be made is that in the top state,
> where two actions are available, left and right. The numbers
> show the rewards that are received deterministically after
> each action. There are exactly two deterministic policies,
> ⇡left and ⇡right. What policy is optimal if γ = 0? If γ = 0.9?
> If γ = 0.5?
> ⇤
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 88 · book page 66 · visual evidence · lines 3318–3318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=88|PDF page 88]]

> Page inventory records 0 embedded image placements and 40 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=88|View original page]]

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b02 · lines 3329–3332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.23 Give the Bellman equation for q⇤for the recycling robot.
> ⇤
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b03 · lines 3336–3341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.24 Figure 3.5 gives the optimal value of the best state of the gridworld as
> 24.4, to one decimal place. Use your knowledge of the optimal policy and (3.8) to express
> this value symbolically, and then to compute it to three decimal places.
> ⇤
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b04 · lines 3345–3348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.25 Give an equation for v⇤in terms of q⇤.
> ⇤
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b05 · lines 3352–3355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.26 Give an equation for q⇤in terms of v⇤and the four-argument p.
> ⇤
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b06 · lines 3359–3362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.27 Give an equation for ⇡⇤in terms of q⇤.
> ⇤
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b07 · lines 3366–3369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.28 Give an equation for ⇡⇤in terms of v⇤and the four-argument p.
> ⇤
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b08 · lines 3373–3375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Exercise 3.29 Rewrite the four Bellman equations for the four value functions (v⇡, v⇤, q⇡,
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b09 · lines 3379–3383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> and q⇤) in terms of the three argument function p (3.4) and the two-argument function r
> (3.5).
> ⇤
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b11 · lines 3394–3396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> We have deﬁned optimal value functions and optimal policies. Clearly, an agent that
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b12 · lines 3400–3413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> learns an optimal policy has done very well, but in practice this rarely happens. For
> the kinds of tasks in which we are interested, optimal policies can be generated only
> with extreme computational cost. A well-deﬁned notion of optimality organizes the
> approach to learning we describe in this book and provides a way to understand the
> theoretical properties of various learning algorithms, but it is an ideal that agents can
> only approximate. As we discussed above, even if we have a complete and accurate model
> of the environment’s dynamics, it is usually not possible to simply compute an optimal
> policy by solving the Bellman optimality equation. For example, board games such as
> chess are a tiny fraction of human experience, yet large, custom-designed computers still
> cannot compute the optimal moves. A critical aspect of the problem facing the agent is
> always the computational power available to it, in particular, the amount of computation
> it can perform in a single time step.
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b13 · lines 3417–3423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> The memory available is also an important constraint. A large amount of memory
> is often required to build up approximations of value functions, policies, and models.
> In tasks with small, ﬁnite state sets, it is possible to form these approximations using
> arrays or tables with one entry for each state (or state–action pair). This we call the
> tabular case, and the corresponding methods we call tabular methods. In many cases
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b14 · lines 3427–3431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> of practical interest, however, there are far more states than could possibly be entries
> in a table. In these cases the functions must be approximated, using some sort of more
> compact parameterized function representation.
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 89 · book page 67 · b15 · lines 3435–3443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=89|PDF page 89]]

> ````text
> Our framing of the reinforcement learning problem forces us to settle for approxi-
> mations. However, it also presents us with some unique opportunities for achieving
> useful approximations.
> For example, in approximating optimal behavior, there may be
> many states that the agent faces with such a low probability that selecting suboptimal
> actions for them has little impact on the amount of reward the agent receives. Tesauro’s
> backgammon player, for example, plays with exceptional skill even though it might make
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b02 · lines 3458–3466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> very bad decisions on board conﬁgurations that never occur in games against experts. In
> fact, it is possible that TD-Gammon makes bad decisions for a large fraction of the game’s
> state set. The online nature of reinforcement learning makes it possible to approximate
> optimal policies in ways that put more e↵ort into learning to make good decisions for
> frequently encountered states, at the expense of less e↵ort for infrequently encountered
> states. This is one key property that distinguishes reinforcement learning from other
> approaches to approximately solving MDPs.
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b04 · lines 3477–3482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> Let us summarize the elements of the reinforcement learning problem that we have
> presented in this chapter. Reinforcement learning is about learning from interaction
> how to behave in order to achieve a goal. The reinforcement learning agent and its
> environment interact over a sequence of discrete time steps. The speciﬁcation of their
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b05 · lines 3486–3489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> interface deﬁnes a particular task: the actions are the choices made by the agent; the
> states are the basis for making the choices; and the rewards are the basis for evaluating
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b06 · lines 3493–3498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> the choices. Everything inside the agent is known and controllable. Its environment, on
> the other hand, is incompletely controllable and may or may not be completely known.
> A policy is a stochastic rule by which the agent selects actions as a function of states.
> The agent’s objective is to maximize the amount of reward it receives over time.
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b07 · lines 3502–3508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> When the reinforcement learning setup described above is formulated with well deﬁned
> transition probabilities it constitutes a Markov decision process (MDP). A ﬁnite MDP is
> an MDP with ﬁnite state, action, and (as we formulate it here) reward sets. Much of the
> current theory of reinforcement learning is restricted to ﬁnite MDPs, but the methods
> and ideas apply more generally.
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b08 · lines 3512–3521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> The return is the function of future rewards that the agent seeks to maximize (in
> expected value). It has several di↵erent deﬁnitions depending upon the nature of the
> task and whether one wishes to discount delayed reward. The undiscounted formulation
> is appropriate for episodic tasks, in which the agent–environment interaction breaks
> naturally into episodes; the discounted formulation is appropriate for tabular continuing
> tasks, in which the interaction does not naturally break into episodes but continues
> without limit (but see Sections 10.3–4). We try to deﬁne the returns for the two kinds of
> tasks such that one set of equations can apply to both the episodic and continuing cases.
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 90 · book page 68 · b09 · lines 3525–3536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=90|PDF page 90]]

> ````text
> A policy’s value functions (v⇡and q⇡) assign to each state, or state–action pair, the
> expected return from that state, or state–action pair, given that the agent uses the
> policy. The optimal value functions (v⇤and q⇤) assign to each state, or state–action pair,
> the largest expected return achievable by any policy. A policy whose value functions
> are optimal is an optimal policy. Whereas the optimal value functions for states and
> state–action pairs are unique for a given MDP, there can be many optimal policies. Any
> policy that is greedy with respect to the optimal value functions must be an optimal
> policy. The Bellman optimality equations are special consistency conditions that the
> optimal value functions must satisfy and that can, in principle, be solved for the optimal
> value functions, from which an optimal policy can be determined with relative ease.
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b02 · lines 3551–3558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> A reinforcement learning problem can be posed in a variety of di↵erent ways depending
> on assumptions about the level of knowledge initially available to the agent. In problems
> of complete knowledge, the agent has a complete and accurate model of the environment’s
> dynamics. If the environment is an MDP, then such a model consists of the complete four-
> argument dynamics function p (3.2). In problems of incomplete knowledge, a complete
> and perfect model of the environment is not available.
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b03 · lines 3562–3569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> Even if the agent had a complete and accurate environment model, the agent would
> typically be unable to fully use it because of limitations on its memory and computation
> per time step. In particular, extensive memory may be required to build up accurate
> approximations of value functions, policies, and models. In most cases of practical interest
> there are far more states than could possibly be entries in a table, and approximations
> must be made.
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b04 · lines 3573–3579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> A well-deﬁned notion of optimality organizes the approach to learning we describe in
> this book and provides a way to understand the theoretical properties of various learning
> algorithms, but it is an ideal that reinforcement learning agents can only approximate
> to varying degrees. In reinforcement learning we are very much concerned with cases in
> which optimal solutions cannot be found but must be approximated in some way.
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b06 · lines 3589–3600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> The reinforcement learning problem is deeply indebted to the idea of Markov decision
> processes (MDPs) from the ﬁeld of optimal control. These historical inﬂuences and other
> major inﬂuences from psychology are described in the brief history given in Chapter 1.
> Reinforcement learning adds to MDPs a focus on approximation and incomplete infor-
> mation for realistically large problems. MDPs and the reinforcement learning problem
> are only weakly linked to traditional learning and decision-making problems in artiﬁcial
> intelligence. However, artiﬁcial intelligence is now vigorously exploring MDP formulations
> for planning and decision making from a variety of perspectives. MDPs are more general
> than previous formulations used in artiﬁcial intelligence in that they permit more general
> kinds of goals and uncertainty.
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b07 · lines 3604–3607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> The theory of MDPs is treated by, for example, Bertsekas (2005), White (1969), Whittle
> (1982, 1983), and Puterman (1994). A particularly compact treatment of the ﬁnite case
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b08 · lines 3611–3615 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> is given by Ross (1983). MDPs are also studied under the heading of stochastic optimal
> control, where adaptive optimal control methods are most closely related to reinforcement
> learning (e.g., Kumar, 1985; Kumar and Varaiya, 1986).
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b09 · lines 3619–3627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> The theory of MDPs evolved from e↵orts to understand the problem of making sequences
> of decisions under uncertainty, where each decision can depend on the previous decisions
> and their outcomes. It is sometimes called the theory of multistage decision processes,
> or sequential decision processes, and has roots in the statistical literature on sequential
> sampling beginning with the papers by Thompson (1933, 1934) and Robbins (1952) that
> we cited in Chapter 2 in connection with bandit problems (which are prototypical MDPs
> if formulated as multiple-situation problems).
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 91 · book page 69 · b10 · lines 3631–3634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=91|PDF page 91]]

> ````text
> The earliest instance (that we are aware of) in which reinforcement learning was
> discussed using the MDP formalism is Andreae’s (1969) description of a uniﬁed view of
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b02 · lines 3649–3659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> learning machines. Witten and Corbin (1973) experimented with a reinforcement learning
> system later analyzed by Witten (1977, 1976a) using the MDP formalism. Although
> he did not explicitly mention MDPs, Werbos (1977) suggested approximate solution
> methods for stochastic optimal control problems that are related to modern reinforcement
> learning methods (see also Werbos, 1982, 1987, 1988, 1989, 1992). Although Werbos’s
> ideas were not widely recognized at the time, they were prescient in emphasizing the
> importance of approximately solving optimal control problems in a variety of domains,
> including artiﬁcial intelligence. The most inﬂuential integration of reinforcement learning
> and MDPs is due to Watkins (1989).
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b03 · lines 3663–3674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> 3.1
> Our characterization of the dynamics of an MDP in terms of p(s0, r|s, a) is
> slightly unusual. It is more common in the MDP literature to describe the
> dynamics in terms of the state transition probabilities p(s0|s, a) and expected
> next rewards r(s, a). In reinforcement learning, however, we more often have
> to refer to individual actual or sample rewards (rather than just their expected
> values). Our notation also makes it plainer that St and Rt are in general jointly
> determined, and thus must have the same time index. In teaching reinforcement
> learning, we have found our notation to be more straightforward conceptually
> and easier to understand.
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b04 · lines 3678–3681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> For a good intuitive discussion of the system-theoretic concept of state, see
> Minsky (1967).
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b05 · lines 3685–3688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> The bioreactor example is based on the work of Ungar (1990) and Miller and
> Williams (1992). The recycling robot example was inspired by the can-collecting
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b06 · lines 3692–3695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> robot built by Jonathan Connell (1989). Kober and Peters (2012) present a
> collection of robotics applications of reinforcement learning.
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b07 · lines 3699–3703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> 3.2
> An explicit statement of the reward hypothesis was suggested by Michael Littman
> (personal communication).
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b08 · lines 3707–3716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> 3.3–4
> The terminology of episodic and continuing tasks is di↵erent from that usually
> used in the MDP literature.
> In that literature it is common to distinguish
> three types of tasks: (1) ﬁnite-horizon tasks, in which interaction terminates
> after a particular ﬁxed number of time steps; (2) indeﬁnite-horizon tasks, in
> which interaction can last arbitrarily long but must eventually terminate; and
> (3) inﬁnite-horizon tasks, in which interaction does not terminate. Our episodic
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b09 · lines 3720–3728 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> and continuing tasks are similar to indeﬁnite-horizon and inﬁnite-horizon tasks,
> respectively, but we prefer to emphasize the di↵erence in the nature of the
> interaction. This di↵erence seems more fundamental than the di↵erence in the
> objective functions emphasized by the usual terms. Often episodic tasks use
> an indeﬁnite-horizon objective function and continuing tasks an inﬁnite-horizon
> objective function, but we see this as a common coincidence rather than a
> fundamental di↵erence.
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 92 · book page 70 · b10 · lines 3732–3735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=92|PDF page 92]]

> ````text
> The pole-balancing example is from Michie and Chambers (1968) and Barto,
> Sutton, and Anderson (1983).
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 93 · book page 71 · b02 · lines 3750–3761 · [[AI Engineer - Attachments/RLbook2020.pdf#page=93|PDF page 93]]

> ````text
> 3.5–6
> Assigning value on the basis of what is good or bad in the long run has ancient
> roots.
> In control theory, mapping states to numerical values representing the
> long-term consequences of control decisions is a key part of optimal control theory,
> which was developed in the 1950s by extending nineteenth century state-function
> theories of classical mechanics (see, for example, Schultz and Melsa, 1967). In
> describing how a computer could be programmed to play chess, Shannon (1950)
> suggested using an evaluation function that took into account the long-term
> advantages and disadvantages of chess positions.
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 93 · book page 71 · b03 · lines 3765–3778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=93|PDF page 93]]

> ````text
> Watkins’s (1989) Q-learning algorithm for estimating q⇤(Chapter 6) made action-
> value functions an important part of reinforcement learning, and consequently
> these functions are often called “Q-functions.” But the idea of an action-value
> function is much older than this. Shannon (1950) suggested that a function
> h(P, M) could be used by a chess-playing program to decide whether a move M
> in position P is worth exploring. Michie’s (1961, 1963) MENACE system and
> Michie and Chambers’s (1968) BOXES system can be understood as estimating
> action-value functions. In classical physics, Hamilton’s principal function is
> an action-value function; Newtonian dynamics are greedy with respect to this
> function (e.g., Goldstein, 1957). Action-value functions also played a central role
> in Denardo’s (1967) theoretical treatment of dynamic programming in terms of
> contraction mappings.
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 93 · book page 71 · b04 · lines 3782–3785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=93|PDF page 93]]

> ````text
> The Bellman optimality equation (for v⇤) was popularized by Richard Bellman
> (1957a), who called it the “basic functional equation.” The counterpart of the
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 93 · book page 71 · b05 · lines 3789–3793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=93|PDF page 93]]

> ````text
> Bellman optimality equation for continuous time and state problems is known
> as the Hamilton–Jacobi–Bellman equation (or often just the Hamilton–Jacobi
> equation), indicating its roots in classical physics (e.g., Schultz and Melsa, 1967).
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes|Source note]] · PDF page 93 · book page 71 · b06 · lines 3797–3799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=93|PDF page 93]]

> ````text
> The golf example was suggested by Chris Watkins.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch03",
  "raw": "Sutton and Barto — RLbook — CH03 Finite Markov Decision Processes.md",
  "title": "Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 69,
    "last": 94
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-mdp-chapter": [
      "Sutton and Barto Chapter 3 on finite MDPs",
      "artifact",
      "Defines the agent–environment formalism, returns, policies and Bellman equations."
    ],
    "rl-markov-property": [
      "Markov property for control",
      "rule",
      "The current state and action contain enough information to determine the distribution of the next state and reward."
    ],
    "rl-agent-environment-cycle": [
      "MDP agent–environment interaction",
      "process",
      "Choose an action given state, draw next state and reward, and repeat."
    ],
    "rl-agent-choose-action": [
      "Choose an action under current policy",
      "step",
      "Use the observed current state as the conditioning input for the policy."
    ],
    "rl-environment-respond": [
      "Produce next state and reward",
      "step",
      "Use the transition and reward dynamics to respond to the selected action."
    ],
    "rl-agent-receive-feedback": [
      "Observe successor and scalar feedback",
      "step",
      "Advance the interaction using the new state and reward."
    ],
    "rl-reward-hypothesis": [
      "Reward hypothesis",
      "concept",
      "In the chapter's framing, a goal can be represented by maximizing expected cumulative scalar reward."
    ],
    "episodic-rl-task": [
      "Episodic task",
      "task",
      "Interaction divides into episodes with a terminal state and an appropriate reset."
    ],
    "continuing-rl-task": [
      "Continuing task",
      "task",
      "Interaction proceeds indefinitely without a natural separate episode boundary."
    ],
    "rl-discount-factor": [
      "Discount factor",
      "concept",
      "Weight gamma controls the contribution of later rewards to a discounted return."
    ],
    "bellman-policy-equation": [
      "Bellman expectation equation",
      "artifact",
      "Value of a state equals the expectation under the policy and dynamics of immediate reward plus discounted next-state value."
    ],
    "bellman-optimality-equation": [
      "Bellman optimality equation",
      "artifact",
      "At optimal value, select the best action rather than averaging the current policy's choices."
    ],
    "rl-optimal-policy": [
      "Optimal policy for a finite MDP",
      "concept",
      "A policy whose expected return is at least that of every competing policy for each state."
    ],
    "rl-optimal-state-value": [
      "Optimal state value",
      "concept",
      "Maximum achievable value over policies for each state."
    ],
    "rl-optimal-action-value": [
      "Optimal action value",
      "concept",
      "Maximum achievable return after first taking a specified action and then behaving optimally."
    ],
    "rlbook-recycling-robot": [
      "Sutton and Barto recycling robot",
      "artifact",
      "Finite MDP example with an energy-level state, search/wait/recharge choices and different costs."
    ],
    "rlbook-gridworld-mdp": [
      "Sutton and Barto gridworld MDP",
      "artifact",
      "Finite grid example including exceptional source states, transition rewards and policy value diagrams."
    ],
    "rl-approximate-optimality": [
      "Approximate optimality",
      "concept",
      "Finite compute, incomplete models and limited experience constrain performance relative to the optimum."
    ],
    "rlbook-bioreactor-control": [
      "Bioreactor control example",
      "environment",
      "An illustrative formulation with target temperature and stirring rate, sensor and symbolic inputs, and a production-rate reward."
    ],
    "rlbook-pick-and-place": [
      "Pick-and-place robot example",
      "environment",
      "An illustrative motor-control problem shaped by successful placement and movement smoothness."
    ],
    "rlbook-pole-balancing": [
      "Pole-balancing example",
      "environment",
      "Apply forces to a cart to balance its hinged pole subject to angle and track constraints."
    ],
    "rlbook-golf": [
      "Golf club-selection example",
      "environment",
      "An illustrative grid of ball locations with an action choice of driver or putter and a per-stroke cost."
    ],
    "rl-agent-environment-boundary": [
      "Agent–environment boundary",
      "concept",
      "The interface between an agent’s decisions and the feedback and dynamics outside its control."
    ],
    "rl-tabular-representation": [
      "Tabular value representation",
      "implementation",
      "Stores one estimate for each state or state–action pair."
    ],
    "rl-recycling-robot-dynamics": [
      "Recycling robot transition table",
      "artifact",
      "Transition probabilities and conditional expected rewards for two battery states and state-dependent actions."
    ],
    "rl-mdp-transition-graph": [
      "MDP transition graph",
      "artifact",
      "An explicit alternating graph of state nodes and state–action nodes whose output arrows carry transition probabilities and expected rewards."
    ],
    "rl-recycling-robot-rescue": [
      "Battery depletion and rescue",
      "step",
      "A depleted robot stops and is rescued and recharged to the high-battery state."
    ],
    "rl-environment-trajectory": [
      "Agent–environment trajectory",
      "artifact",
      "The ordered sequence of states, actions, and next rewards produced by an agent interacting with an environment."
    ],
    "rl-policy-backup-diagram": [
      "Expected policy backup diagram",
      "artifact",
      "A state–action–successor diagram showing the probability-weighted terms of a Bellman expectation backup."
    ],
    "rl-optimality-backup-diagram": [
      "Optimality backup diagram",
      "artifact",
      "A backup diagram that maximizes at a decision node and averages over environmental outcomes."
    ],
    "rl-value-action-exercises": [
      "State and action value backup exercises",
      "task",
      "Two exercises asking for expected and explicit forms of the state–action value relationships."
    ],
    "rlbook-mdp-exercises": [
      "Finite MDP exercises",
      "task",
      "Problems on modeling, returns, Bellman equations and gridworld."
    ],
    "rl-absorbing-terminal-state": [
      "Absorbing terminal state",
      "concept",
      "A terminal state modeled as a zero-reward self-loop."
    ],
    "hamilton-jacobi-bellman-equation": [
      "Hamilton–Jacobi–Bellman equation",
      "rule",
      "The continuous optimal-control counterpart of Bellman's optimality equation."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-mdp-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "finite-markov-decision-process",
      "has_part",
      "rl-transition-model",
      "definition",
      [
        "r03",
        "r04",
        "r20",
        "r35",
        "r36"
      ]
    ],
    [
      "rl-transition-model",
      "has_constraint",
      "rl-markov-property",
      "definition",
      [
        "r35",
        "r60"
      ]
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "p(s′,r given s,a) = Pr(S(t+1)=s′ and R(t+1)=r given S(t)=s and A(t)=a)",
        "datatype": "math"
      },
      "definition",
      [
        "r20",
        "r35"
      ]
    ],
    [
      "finite-markov-decision-process",
      "implements",
      "rl-agent-environment-cycle",
      "description",
      [
        "r05",
        "r06",
        "r08",
        "r16",
        "r17"
      ]
    ],
    [
      "rl-agent-choose-action",
      "uses",
      "rl-policy",
      "description",
      [
        "r17"
      ]
    ],
    [
      "rl-environment-respond",
      "uses",
      "rl-transition-model",
      "description",
      [
        "r20",
        "r35"
      ]
    ],
    [
      "rl-environment-respond",
      "produces",
      "rl-reward-signal",
      "description",
      [
        "r08",
        "r17"
      ]
    ],
    [
      "rl-agent-receive-feedback",
      "consumes",
      "rl-state",
      "description",
      [
        "r17"
      ]
    ],
    [
      "rl-environment",
      "has_constraint",
      "rl-markov-property",
      "description",
      [
        "r35",
        "r61",
        "r62"
      ],
      {
        "scope": "Chapter 3 MDP abstraction. Boundary follows what the agent can change directly."
      }
    ],
    [
      "rlbook-mdp-chapter",
      "uses",
      "rlbook-recycling-robot",
      "illustration",
      [
        "r80",
        "r81",
        "r82",
        "r83",
        "r99"
      ]
    ],
    [
      "rlbook-recycling-robot",
      "applies",
      "finite-markov-decision-process",
      "illustration",
      [
        "r82",
        "r83",
        "r99"
      ]
    ],
    [
      "rlbook-mdp-chapter",
      "uses",
      "rl-reward-hypothesis",
      "description",
      [
        "r101",
        "r102",
        "r110"
      ]
    ],
    [
      "rl-reward-signal",
      "supports",
      "rl-return",
      "definition",
      [
        "r112",
        "r114"
      ]
    ],
    [
      "episodic-rl-task",
      "uses",
      "rl-return",
      "definition",
      [
        "r111",
        "r112",
        "r114"
      ]
    ],
    [
      "continuing-rl-task",
      "uses",
      "rl-discount-factor",
      "definition",
      [
        "r121",
        "r127"
      ]
    ],
    [
      "rl-return",
      "has_value",
      {
        "value": "G(t) = R(t+1) + γG(t+1)",
        "datatype": "math"
      },
      "definition",
      [
        "r121",
        "r127",
        "r135"
      ],
      {
        "condition": "Discounted recurrence, with terminal return zero when applying it to an episode."
      }
    ],
    [
      "rl-state-value",
      "uses",
      "rl-policy",
      "definition",
      [
        "r179",
        "r203"
      ]
    ],
    [
      "rl-action-value",
      "uses",
      "rl-policy",
      "definition",
      [
        "r201",
        "r312"
      ]
    ],
    [
      "rl-state-value",
      "has_constraint",
      "bellman-policy-equation",
      "definition",
      [
        "r203",
        "r240"
      ]
    ],
    [
      "bellman-policy-equation",
      "has_value",
      {
        "value": "vπ(s) = Σ_a π(a given s) Σ_{s′,r} p(s′,r given s,a)[r + γvπ(s′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r203",
        "r240"
      ]
    ],
    [
      "rlbook-mdp-chapter",
      "uses",
      "rlbook-gridworld-mdp",
      "illustration",
      [
        "r241",
        "r252",
        "r391"
      ]
    ],
    [
      "rl-optimal-policy",
      "optimizes",
      "rl-optimal-state-value",
      "definition",
      [
        "r323",
        "r333"
      ]
    ],
    [
      "rl-optimal-policy",
      "uses",
      "rl-optimal-action-value",
      "definition",
      [
        "r333",
        "r390"
      ]
    ],
    [
      "rl-optimal-state-value",
      "has_constraint",
      "bellman-optimality-equation",
      "definition",
      [
        "r336",
        "r372",
        "r384",
        "r385"
      ]
    ],
    [
      "rl-optimal-action-value",
      "has_constraint",
      "bellman-optimality-equation",
      "definition",
      [
        "r336",
        "r384"
      ]
    ],
    [
      "rl-optimal-policy",
      "uses",
      "bellman-optimality-equation",
      "description",
      [
        "r385",
        "r386",
        "r390",
        "r428",
        "r429"
      ]
    ],
    [
      "reinforcement-learning",
      "addresses",
      "rl-approximate-optimality",
      "description",
      [
        "r453",
        "r455",
        "r456",
        "r463",
        "r464",
        "r465"
      ]
    ],
    [
      "rl-agent-environment-cycle",
      "has_step",
      "rl-agent-choose-action",
      "description",
      [
        "r17"
      ]
    ],
    [
      "rl-agent-environment-cycle",
      "has_step",
      "rl-environment-respond",
      "description",
      [
        "r08",
        "r17"
      ]
    ],
    [
      "rl-agent-environment-cycle",
      "has_step",
      "rl-agent-receive-feedback",
      "description",
      [
        "r17"
      ]
    ],
    [
      "rl-agent-choose-action",
      "precedes",
      "rl-environment-respond",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "rl-agent-environment-cycle"
      }
    ],
    [
      "rl-environment-respond",
      "precedes",
      "rl-agent-receive-feedback",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "rl-agent-environment-cycle"
      }
    ],
    [
      "rl-agent-receive-feedback",
      "repeats",
      "rl-agent-choose-action",
      "description",
      [
        "r17"
      ],
      {
        "workflow": "rl-agent-environment-cycle",
        "condition": "Interaction continues with the successor state."
      }
    ],
    [
      "rlbook-mdp-chapter",
      "contains",
      "rlbook-bioreactor-control",
      "illustration",
      [
        "r69"
      ]
    ],
    [
      "rlbook-bioreactor-control",
      "uses",
      "rl-state",
      "illustration",
      [
        "r69"
      ],
      {
        "state": "Sensor readings plus symbolic ingredient and target-chemical inputs"
      }
    ],
    [
      "rlbook-bioreactor-control",
      "uses",
      "rl-reward-signal",
      "illustration",
      [
        "r69"
      ],
      {
        "reward": "Rate of useful chemical production",
        "actions": "Temperature and stirring setpoints passed to lower-level control"
      }
    ],
    [
      "rlbook-mdp-chapter",
      "contains",
      "rlbook-pick-and-place",
      "illustration",
      [
        "r70"
      ]
    ],
    [
      "rlbook-pick-and-place",
      "uses",
      "rl-state",
      "illustration",
      [
        "r70"
      ],
      {
        "state": "Current joint angles and velocities",
        "actions": "Joint motor voltages"
      }
    ],
    [
      "rlbook-pick-and-place",
      "uses",
      "rl-reward-signal",
      "illustration",
      [
        "r70"
      ],
      {
        "reward": "+1 per placement success and possible negative per-step movement jerk penalty"
      }
    ],
    [
      "rlbook-mdp-chapter",
      "contains",
      "rlbook-pole-balancing",
      "illustration",
      [
        "r145"
      ]
    ],
    [
      "rlbook-pole-balancing",
      "instance_of",
      "episodic-rl-task",
      "illustration",
      [
        "r145"
      ],
      {
        "condition": "Each balance attempt forms an episode and each nonfailure step can receive +1"
      }
    ],
    [
      "rlbook-mdp-chapter",
      "contains",
      "rlbook-golf",
      "illustration",
      [
        "r263",
        "r335"
      ]
    ],
    [
      "rlbook-golf",
      "uses",
      "rl-reward-signal",
      "illustration",
      [
        "r263"
      ],
      {
        "reward": "−1 per stroke until the hole"
      }
    ],
    [
      "rlbook-golf",
      "uses",
      "rl-optimal-action-value",
      "illustration",
      [
        "r335"
      ],
      {
        "condition": "First use the driver, then select the better club for each later stroke"
      }
    ],
    [
      "rlbook-gridworld-mdp",
      "uses",
      "bellman-optimality-equation",
      "illustration",
      [
        "r391"
      ],
      {
        "transitions": "From A to A′ with +10 and from B to B′ with +5",
        "result": "Multiple arrows indicate ties among optimal actions."
      }
    ],
    [
      "finite-markov-decision-process",
      "subtype_of",
      "markov-decision-process",
      "definition",
      [
        "r03",
        "r04",
        "r20",
        "r35",
        "r36"
      ]
    ],
    [
      "finite-markov-decision-process",
      "has_constraint",
      {
        "value": "Finite state, action, and reward sets in the textbook’s formulation",
        "datatype": "text"
      },
      "definition",
      [
        "r458"
      ]
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "p(s′, r ∣ s, a)",
        "datatype": "math"
      },
      "definition",
      [
        "r22",
        "r26",
        "r475"
      ],
      {
        "meaning": "Joint probability of next state and reward conditional on current state and action"
      }
    ],
    [
      "markov-decision-process",
      "uses",
      "rl-agent-environment-boundary",
      "description",
      [
        "r57",
        "r63",
        "r64",
        "r65"
      ],
      {
        "scope": "The interface may be chosen differently for each hierarchical agent and each task representation."
      }
    ],
    [
      "rlbook-pole-balancing",
      "instance_of",
      "continuing-rl-task",
      "illustration",
      [
        "r146"
      ],
      {
        "alternative": "Negative unit reward at failure, zero otherwise, with discounted return"
      }
    ],
    [
      "rl-reward-hypothesis",
      "uses",
      "rl-reward-signal",
      "definition",
      [
        "r103",
        "r105",
        "r106",
        "r107"
      ],
      {
        "scope": "Convey the goal through a cumulative scalar signal."
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "implements",
      "rl-transition-model",
      "illustration",
      [
        "r93",
        "r96",
        "r97"
      ]
    ],
    [
      "rlbook-recycling-robot",
      "has_part",
      "rl-recycling-robot-dynamics",
      "illustration",
      [
        "r83",
        "r93",
        "r96"
      ]
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_constraint",
      {
        "value": "High: search, wait. Low: search, wait, recharge.",
        "datatype": "text"
      },
      "illustration",
      [
        "r83",
        "r93"
      ]
    ],
    [
      "rl-tabular-representation",
      "uses",
      "rl-state-value",
      "description",
      [
        "r448",
        "r449"
      ]
    ],
    [
      "value-function-approximation",
      "addresses",
      "rl-approximate-optimality",
      "description",
      [
        "r448",
        "r449",
        "r450"
      ],
      {
        "constraint": "Too many states for one estimate per state. Rarely visited states may have less effect on achieved return."
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "α",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "high",
        "action": "search",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "r_search",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "high",
        "action": "search",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "1−α",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "high",
        "action": "search",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "r_search",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "high",
        "action": "search",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "1−β",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "search",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": -3,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "low",
        "action": "search",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "β",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "search",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "r_search",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "low",
        "action": "search",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 1,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "high",
        "action": "wait",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "r_wait",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "high",
        "action": "wait",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 0,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "high",
        "action": "wait",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 0,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "wait",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 1,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "wait",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": "r_wait",
        "datatype": "math"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "low",
        "action": "wait",
        "next_state": "low"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 1,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "recharge",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 0,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Expected reward given transition",
        "state": "low",
        "action": "recharge",
        "next_state": "high"
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "has_value",
      {
        "value": 0,
        "datatype": "integer"
      },
      "illustration",
      [
        "r93",
        "r96"
      ],
      {
        "quantity": "Transition probability",
        "state": "low",
        "action": "recharge",
        "next_state": "low"
      }
    ],
    [
      "rlbook-recycling-robot",
      "instance_of",
      "finite-markov-decision-process",
      "illustration",
      [
        "r80",
        "r81",
        "r83"
      ],
      {
        "states": "High and low battery charge",
        "agent": "High-level can-search decisions",
        "environment_detail": "Office, sensors and arm with a gripper and onboard collection bin"
      }
    ],
    [
      "rlbook-recycling-robot",
      "uses",
      "rl-reward-signal",
      "illustration",
      [
        "r82",
        "r83"
      ],
      {
        "can_collected": 1,
        "battery_depletion": -3,
        "wait_reward": "r_wait",
        "search_reward": "r_search > r_wait unless depleted",
        "recharge_reward": 0
      }
    ],
    [
      "rlbook-recycling-robot",
      "contains",
      "rl-recycling-robot-rescue",
      "illustration",
      [
        "r81",
        "r82",
        "r83",
        "r86"
      ],
      {
        "condition": "Search while low depletes the battery with probability 1−β."
      }
    ],
    [
      "rl-recycling-robot-dynamics",
      "supports",
      "rl-mdp-transition-graph",
      "illustration",
      [
        "r84",
        "r85",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90",
        "r91",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97",
        "r99"
      ],
      {
        "graph": "A state points to each available action. For any state and action, outgoing arrows to possible next states carry probability and conditional expected reward."
      }
    ],
    [
      "rl-mdp-transition-graph",
      "has_constraint",
      {
        "value": "Outgoing probabilities from each state–action node sum to 1.",
        "datatype": "text"
      },
      "definition",
      [
        "r99"
      ]
    ],
    [
      "rl-agent-environment-cycle",
      "produces",
      "rl-environment-trajectory",
      "definition",
      [
        "r08",
        "r09",
        "r10",
        "r11",
        "r12",
        "r13",
        "r14",
        "r15",
        "r16",
        "r17",
        "r18",
        "r19",
        "r27"
      ],
      {
        "alternation": "The agent receives state and reward, selects an action and the environment responds with the following state and reward."
      }
    ],
    [
      "rl-environment-trajectory",
      "has_value",
      {
        "value": "S₀, A₀, R₁, S₁, A₁, R₂, S₂, A₂, R₃, …",
        "datatype": "math"
      },
      "definition",
      [
        "r17",
        "r18",
        "r19"
      ],
      {
        "equation": "3.1"
      }
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "p(s′,r ∣ s,a) = Pr{Sₜ=s′, Rₜ=r ∣ Sₜ₋₁=s, Aₜ₋₁=a}",
        "datatype": "math"
      },
      "definition",
      [
        "r20",
        "r21",
        "r22",
        "r26"
      ],
      {
        "equation": "3.2",
        "scope": "Current-model convention labels reward from Aₜ as Rₜ₊₁."
      }
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "Σ_s′ Σ_r p(s′,r ∣ s,a) = 1",
        "datatype": "math"
      },
      "definition",
      [
        "r29",
        "r30",
        "r31",
        "r32",
        "r33",
        "r34",
        "r35"
      ],
      {
        "equation": "3.3",
        "domain": "Every state s and each available action a"
      }
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "p(s′ ∣ s,a) = Σ_r p(s′,r ∣ s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r36",
        "r37",
        "r38",
        "r39",
        "r40"
      ],
      {
        "equation": "3.4"
      }
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "r(s,a) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a] = Σ_r r Σ_s′ p(s′,r ∣ s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46",
        "r47",
        "r48",
        "r49"
      ],
      {
        "equation": "3.5"
      }
    ],
    [
      "rl-transition-model",
      "has_value",
      {
        "value": "r(s,a,s′) = E[Rₜ ∣ Sₜ₋₁=s, Aₜ₋₁=a, Sₜ=s′] = Σ_r r p(s′,r ∣ s,a) / p(s′ ∣ s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r50",
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56"
      ],
      {
        "equation": "3.6",
        "domain": "Next state with positive probability under the state–action pair"
      }
    ],
    [
      "rl-return",
      "has_value",
      {
        "value": "Gₜ = Σ_{k=0}^∞ γᵏ Rₜ₊ₖ₊₁",
        "datatype": "math"
      },
      "definition",
      [
        "r119",
        "r120",
        "r121",
        "r122",
        "r123",
        "r124",
        "r125",
        "r126",
        "r127"
      ],
      {
        "equation": "3.8",
        "condition": "For bounded rewards and γ<1, the infinite series has a finite value. γ=0 considers only immediate reward."
      }
    ],
    [
      "rl-return",
      "has_value",
      {
        "value": "Gₜ = Rₜ₊₁ + γGₜ₊₁",
        "datatype": "math"
      },
      "definition",
      [
        "r128",
        "r129",
        "r130",
        "r131",
        "r132",
        "r133",
        "r134",
        "r135"
      ],
      {
        "equation": "3.9",
        "condition": "At terminal time T, G_T=0."
      }
    ],
    [
      "rl-return",
      "has_value",
      {
        "value": "Gₜ = 1/(1−γ)",
        "datatype": "math"
      },
      "definition",
      [
        "r136",
        "r137",
        "r138",
        "r139",
        "r140"
      ],
      {
        "equation": "3.10",
        "condition": "Every subsequent reward is +1 and γ<1."
      }
    ],
    [
      "rl-state-value",
      "has_value",
      {
        "value": "v_π(s) = E_π[Gₜ ∣ Sₜ=s]",
        "datatype": "math"
      },
      "definition",
      [
        "r175",
        "r176",
        "r177",
        "r179",
        "r180",
        "r181",
        "r182",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187"
      ],
      {
        "equation": "3.12",
        "condition": "The continuation policy is π; terminal state value is zero."
      }
    ],
    [
      "rl-action-value",
      "has_value",
      {
        "value": "q_π(s,a) = E_π[Gₜ ∣ Sₜ=s,Aₜ=a]",
        "datatype": "math"
      },
      "definition",
      [
        "r188",
        "r189",
        "r190",
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196"
      ],
      {
        "equation": "3.13",
        "condition": "Take the specified action first and then follow π."
      }
    ],
    [
      "bellman-policy-equation",
      "has_value",
      {
        "value": "v_π(s) = Σ_a π(a∣s) Σ_{s′,r} p(s′,r∣s,a)[r+γv_π(s′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r203",
        "r204",
        "r205",
        "r206",
        "r207",
        "r208",
        "r209",
        "r210",
        "r211",
        "r212",
        "r213",
        "r214",
        "r215",
        "r216",
        "r217",
        "r218",
        "r219",
        "r220",
        "r221",
        "r222",
        "r223",
        "r224",
        "r225",
        "r226",
        "r227",
        "r228",
        "r229"
      ],
      {
        "equation": "3.14"
      }
    ],
    [
      "rl-policy-backup-diagram",
      "implements",
      "bellman-policy-equation",
      "illustration",
      [
        "r230",
        "r231",
        "r232",
        "r233",
        "r234",
        "r235",
        "r236",
        "r237",
        "r238"
      ],
      {
        "graphic": "Open circles denote state nodes, solid circles state–action pairs."
      }
    ],
    [
      "rl-value-action-exercises",
      "addresses",
      "rl-state-value",
      "illustration",
      [
        "r306",
        "r307",
        "r308",
        "r309",
        "r310",
        "r328"
      ],
      {
        "task": "Express v_π as an expectation of q_π over π and then as an explicit sum."
      }
    ],
    [
      "rl-value-action-exercises",
      "addresses",
      "rl-action-value",
      "illustration",
      [
        "r311",
        "r312",
        "r313",
        "r314",
        "r315",
        "r316",
        "r317",
        "r318",
        "r319",
        "r320",
        "r321",
        "r322",
        "r328"
      ],
      {
        "task": "Express q_π as the expected next reward plus discounted successor value, then expand with transition probabilities."
      }
    ],
    [
      "rl-optimal-state-value",
      "has_value",
      {
        "value": "v_*(s) = max_π v_π(s)",
        "datatype": "math"
      },
      "definition",
      [
        "r323",
        "r324",
        "r325",
        "r326",
        "r327"
      ],
      {
        "equation": "3.15",
        "scope": "All optimal policies share this value even when more than one policy is optimal."
      }
    ],
    [
      "rl-optimal-action-value",
      "has_value",
      {
        "value": "q_*(s,a) = max_π q_π(s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r330",
        "r331",
        "r332",
        "r333"
      ],
      {
        "equation": "3.16"
      }
    ],
    [
      "rl-optimal-action-value",
      "has_value",
      {
        "value": "q_*(s,a) = E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a]",
        "datatype": "math"
      },
      "definition",
      [
        "r333",
        "r334"
      ],
      {
        "equation": "3.17"
      }
    ],
    [
      "bellman-optimality-equation",
      "has_value",
      {
        "value": "v_*(s) = max_a E[Rₜ₊₁ + γv_*(Sₜ₊₁) ∣ Sₜ=s,Aₜ=a]",
        "datatype": "math"
      },
      "definition",
      [
        "r336",
        "r337",
        "r338",
        "r339",
        "r340",
        "r341",
        "r342",
        "r343",
        "r344",
        "r345"
      ],
      {
        "equation": "3.18"
      }
    ],
    [
      "bellman-optimality-equation",
      "has_value",
      {
        "value": "v_*(s) = max_a Σ_{s′,r} p(s′,r∣s,a)[r+γv_*(s′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r346",
        "r347",
        "r348",
        "r349",
        "r350",
        "r351",
        "r352",
        "r353",
        "r354"
      ],
      {
        "equation": "3.19"
      }
    ],
    [
      "bellman-optimality-equation",
      "has_value",
      {
        "value": "q_*(s,a) = Σ_{s′,r} p(s′,r∣s,a)[r+γ max_a′ q_*(s′,a′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r357",
        "r358",
        "r359",
        "r360",
        "r361",
        "r362",
        "r363",
        "r364",
        "r365",
        "r366",
        "r367",
        "r368",
        "r369",
        "r370",
        "r371"
      ],
      {
        "equation": "3.20"
      }
    ],
    [
      "rl-optimality-backup-diagram",
      "implements",
      "bellman-optimality-equation",
      "illustration",
      [
        "r372",
        "r373",
        "r374",
        "r375",
        "r376",
        "r377",
        "r378",
        "r379",
        "r380",
        "r381",
        "r382",
        "r383",
        "r384",
        "r387"
      ],
      {
        "diagram": "v_* diagram maximizes at the root. q_* diagram first averages possible successor outcomes and maximizes over actions at each successor."
      }
    ],
    [
      "bellman-optimality-equation",
      "has_outcome",
      "rl-optimal-policy",
      "definition",
      [
        "r385",
        "r386"
      ],
      {
        "condition": "If v_* is known, the policy assigns probability only to actions that attain the Bellman maximum."
      }
    ],
    [
      "finite-markov-decision-process",
      "has_value",
      {
        "value": "Agent, environment, and action correspond to controller, plant, and control signal. The book emphasizes discrete time and can use a common action set A when available actions agree.",
        "datatype": "text"
      },
      "description",
      [
        "r23",
        "r24",
        "r25",
        "r68"
      ],
      {}
    ],
    [
      "rl-reward-hypothesis",
      "has_value",
      {
        "value": "Reward specifies the goal; prior knowledge can instead inform initial values or policy. Episodes are also called trials.",
        "datatype": "text"
      },
      "description",
      [
        "r104",
        "r110",
        "r116"
      ],
      {}
    ],
    [
      "rl-return",
      "has_value",
      {
        "value": "Gₜ=Σₖ₌ₜ₊₁ᵀγᵏ⁻ᵗ⁻¹Rₖ",
        "datatype": "math"
      },
      "definition",
      [
        "r112",
        "r113",
        "r114",
        "r115",
        "r157",
        "r158",
        "r159",
        "r160",
        "r161",
        "r162",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r172",
        "r174"
      ],
      {
        "equations": "3.7 and 3.11",
        "scope": "Undiscounted finite episodes or convergent discounted continuing tasks. Time restarts each episode; episode index is often suppressed."
      }
    ],
    [
      "episodic-rl-task",
      "uses",
      "rl-absorbing-terminal-state",
      "illustration",
      [
        "r158",
        "r159",
        "r160",
        "r161",
        "r162",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r172"
      ],
      {
        "example": "Three +1 rewards then a zero-reward self-loop give the same finite or infinite total."
      }
    ],
    [
      "rlbook-pole-balancing",
      "compares",
      "continuing-rl-task",
      "illustration",
      [
        "r145",
        "r146",
        "r147",
        "r155"
      ],
      {
        "example": "+1 per successful step until terminal failure versus a continuing −1 failure reward with reset."
      }
    ],
    [
      "rl-state-value",
      "has_value",
      {
        "value": "Average sampled returns for vπ or qπ. A large state set calls for approximation with fewer parameters; the discounted value uniquely solves the Bellman expectation equation.",
        "datatype": "text"
      },
      "description",
      [
        "r198",
        "r201",
        "r202",
        "r240"
      ],
      {}
    ],
    [
      "rlbook-gridworld-mdp",
      "uses",
      "bellman-policy-equation",
      "illustration",
      [
        "r241",
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r258"
      ],
      {
        "figure": "3.2",
        "scope": "Four equiprobable cardinal moves, γ=.9. Boundary attempts stay in place for −1; A sends to A′ for +10 and B to B′ for +5."
      }
    ],
    [
      "rlbook-gridworld-mdp",
      "has_value",
      {
        "value": [
          [
            3.3,
            8.8,
            4.4,
            5.3,
            1.5
          ],
          [
            1.5,
            3,
            2.3,
            1.9,
            0.5
          ],
          [
            0.1,
            0.7,
            0.7,
            0.4,
            -0.4
          ],
          [
            -1,
            -0.4,
            -0.4,
            -0.6,
            -1.2
          ],
          [
            -1.9,
            -1.3,
            -1.2,
            -1.4,
            -2
          ]
        ],
        "datatype": "matrix"
      },
      "observation",
      [
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r258"
      ],
      {
        "quantity": "Random-policy value grid",
        "discount": 0.9
      }
    ],
    [
      "rlbook-golf",
      "uses",
      "rl-optimal-action-value",
      "illustration",
      [
        "r263",
        "r264",
        "r265",
        "r266",
        "r267",
        "r268",
        "r269",
        "r270",
        "r271",
        "r272",
        "r273",
        "r274",
        "r275",
        "r276",
        "r277",
        "r278",
        "r279",
        "r280",
        "r281",
        "r282",
        "r283",
        "r284",
        "r285",
        "r286",
        "r287",
        "r288",
        "r289",
        "r290",
        "r291",
        "r292",
        "r293",
        "r294",
        "r295",
        "r296",
        "r304"
      ],
      {
        "figure": "3.3",
        "scope": "Each stroke costs one. Putt-only value is 0 in the hole, −1 on the green, −∞ in sand; farther contours count required strokes. First use the driver and then follow optimal play when evaluating q*."
      }
    ],
    [
      "rl-optimal-action-value",
      "supports",
      "rl-optimal-policy",
      "description",
      [
        "r389",
        "r390",
        "r428",
        "r429",
        "r446",
        "r447",
        "r453"
      ],
      {
        "scope": "Knowing q* avoids successor search at selection. Exact solving requires suitable representation, dynamics and computation. Approximate planning, DP and sampled learning relax requirements."
      }
    ],
    [
      "rlbook-gridworld-mdp",
      "has_value",
      {
        "value": [
          [
            22,
            24.4,
            22,
            19.4,
            17.5
          ],
          [
            19.8,
            22,
            19.8,
            17.8,
            16
          ],
          [
            17.8,
            19.8,
            17.8,
            16,
            14.4
          ],
          [
            16,
            17.8,
            16,
            14.4,
            13
          ],
          [
            14.4,
            16,
            14.4,
            13,
            11.7
          ]
        ],
        "datatype": "matrix"
      },
      "observation",
      [
        "r391",
        "r392",
        "r393",
        "r394",
        "r395",
        "r396",
        "r397",
        "r398",
        "r399",
        "r400",
        "r401",
        "r402",
        "r403",
        "r418"
      ],
      {
        "figure": "3.5",
        "quantity": "Illustrated optimal value. Multiple pictured arrows are tied optimal actions."
      }
    ],
    [
      "rlbook-recycling-robot",
      "has_value",
      {
        "value": "v*(h)=max{r_s+γ[αv*(h)+(1−α)v*(l)], r_w+γv*(h)}; v*(l)=max{βr_s−3(1−β)+γ[(1−β)v*(h)+βv*(l)], r_w+γv*(l), γv*(h)}",
        "datatype": "math"
      },
      "definition",
      [
        "r404",
        "r405",
        "r406",
        "r407",
        "r408",
        "r409",
        "r410",
        "r411",
        "r412",
        "r413",
        "r414",
        "r415",
        "r416",
        "r417",
        "r420",
        "r421",
        "r422",
        "r423",
        "r424",
        "r425",
        "r426",
        "r427"
      ],
      {
        "example": "3.9",
        "scope": "Unique joint solution for 0≤γ<1 and probabilities α,β in [0,1]."
      }
    ],
    [
      "rlbook-mdp-chapter",
      "has_value",
      {
        "value": "The policy selects actions, environment supplies state and reward, and expected return defines value. Optimality guides practical approximation.",
        "datatype": "text"
      },
      "description",
      [
        "r455",
        "r456",
        "r457",
        "r458",
        "r459",
        "r460",
        "r463",
        "r464",
        "r465"
      ],
      {}
    ],
    [
      "markov-decision-process",
      "has_value",
      {
        "value": "Sequential decisions under uncertainty are tied to stochastic optimal control. The cited RL history starts with Andreae and Witten. Episodic and continuing interaction differ from the classification by finite, indefinite, or infinite objectives.",
        "datatype": "text"
      },
      "reported",
      [
        "r467",
        "r468",
        "r469",
        "r470",
        "r471",
        "r474",
        "r476",
        "r480",
        "r481"
      ],
      {}
    ],
    [
      "rlbook-mdp-chapter",
      "has_value",
      {
        "value": "Examples and definitions are attributed to Ungar, Miller and Williams for bioreactors, Connell for recycling robot, Littman for reward hypothesis, Michie and Chambers and Barto et al. for balancing, and the cited contributor for golf.",
        "datatype": "text"
      },
      "reported",
      [
        "r477",
        "r478",
        "r479",
        "r482",
        "r489"
      ],
      {}
    ],
    [
      "hamilton-jacobi-bellman-equation",
      "compares",
      "bellman-optimality-equation",
      "reported",
      [
        "r485",
        "r486",
        "r487",
        "r488"
      ],
      {
        "history": "Bellman popularized the discrete equation. Watkins popularized Q functions in RL; Shannon discussed earlier move evaluation."
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Construct three MDP representations and test their limits.",
        "datatype": "text"
      },
      "description",
      [
        "r71",
        "r72"
      ],
      {
        "exercise": "3.1"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Assess if MDPs can represent every goal-directed task.",
        "datatype": "text"
      },
      "description",
      [
        "r73",
        "r74"
      ],
      {
        "exercise": "3.2"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Compare boundaries for driving at commands, tire forces and muscle activity.",
        "datatype": "text"
      },
      "description",
      [
        "r75",
        "r76",
        "r77"
      ],
      {
        "exercise": "3.3"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Tabulate all nonzero recycling joint outcomes.",
        "datatype": "text"
      },
      "description",
      [
        "r100"
      ],
      {
        "exercise": "3.4"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Adapt normalization for episodic MDPs.",
        "datatype": "text"
      },
      "description",
      [
        "r141",
        "r142"
      ],
      {
        "exercise": "3.5"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Contrast episodic and continuing discounted failure penalties.",
        "datatype": "text"
      },
      "description",
      [
        "r147"
      ],
      {
        "exercise": "3.6"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Explain why +1 only upon escape fails to reward speed.",
        "datatype": "text"
      },
      "description",
      [
        "r148",
        "r149"
      ],
      {
        "exercise": "3.7"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Calculate five-step episode returns backward with γ=.5.",
        "datatype": "text"
      },
      "description",
      [
        "r150",
        "r151"
      ],
      {
        "exercise": "3.8"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Compute returns for an initial 2 then sevens with γ=.9.",
        "datatype": "text"
      },
      "description",
      [
        "r152",
        "r153"
      ],
      {
        "exercise": "3.9"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Prove the geometric-series equality.",
        "datatype": "text"
      },
      "description",
      [
        "r154"
      ],
      {
        "exercise": "3.10"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Compute next reward expectation using π and joint p.",
        "datatype": "text"
      },
      "description",
      [
        "r178",
        "r179"
      ],
      {
        "exercise": "3.11"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Express vπ using qπ and π.",
        "datatype": "text"
      },
      "description",
      [
        "r197"
      ],
      {
        "exercise": "3.12"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Express qπ using vπ and p.",
        "datatype": "text"
      },
      "description",
      [
        "r198"
      ],
      {
        "exercise": "3.13"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Check the center gridworld backup with rounded neighbor values.",
        "datatype": "text"
      },
      "description",
      [
        "r256",
        "r257"
      ],
      {
        "exercise": "3.14"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Find the constant value shift caused by translating continuing rewards.",
        "datatype": "text"
      },
      "description",
      [
        "r260"
      ],
      {
        "exercise": "3.15"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Test the effect of a constant reward shift on variable episode lengths.",
        "datatype": "text"
      },
      "description",
      [
        "r261",
        "r262"
      ],
      {
        "exercise": "3.16"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Derive action-value expectation recursion using the depicted p and π branches.",
        "datatype": "text"
      },
      "description",
      [
        "r297",
        "r298",
        "r299",
        "r300",
        "r301",
        "r302",
        "r303",
        "r304"
      ],
      {
        "exercise": "3.17"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Draw optimal state value on the golf course.",
        "datatype": "text"
      },
      "description",
      [
        "r430"
      ],
      {
        "exercise": "3.20"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Draw optimal action value for using putter first.",
        "datatype": "text"
      },
      "description",
      [
        "r431",
        "r432"
      ],
      {
        "exercise": "3.21"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Compare the illustrated two deterministic continuing policies at γ=0, .9, and .5.",
        "datatype": "text"
      },
      "description",
      [
        "r433",
        "r434",
        "r435"
      ],
      {
        "exercise": "3.22"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Derive the recycling optimal action Bellman equation.",
        "datatype": "text"
      },
      "description",
      [
        "r437"
      ],
      {
        "exercise": "3.23"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Derive the best gridworld value shown as 24.4.",
        "datatype": "text"
      },
      "description",
      [
        "r438"
      ],
      {
        "exercise": "3.24"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Express optimal greedy policy using q*.",
        "datatype": "text"
      },
      "description",
      [
        "r439"
      ],
      {
        "exercise": "3.25"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Give a greedy rule from v* and dynamics.",
        "datatype": "text"
      },
      "description",
      [
        "r440"
      ],
      {
        "exercise": "3.26"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Relate optimal state and action values.",
        "datatype": "text"
      },
      "description",
      [
        "r441"
      ],
      {
        "exercise": "3.27"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Write the action optimum using the state optimum.",
        "datatype": "text"
      },
      "description",
      [
        "r442"
      ],
      {
        "exercise": "3.28"
      }
    ],
    [
      "rlbook-mdp-exercises",
      "has_value",
      {
        "value": "Rewrite four Bellman equations using separate transition probability and expected reward.",
        "datatype": "text"
      },
      "description",
      [
        "r443",
        "r444"
      ],
      {
        "exercise": "3.29"
      }
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter, section, or bibliography heading."
    ],
    "r07": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r28": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r58": [
      "metadata",
      "The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks."
    ],
    "r59": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r66": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r67": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r78": [
      "metadata",
      "Typography and rules for prose and footnotes. The prose is anchored separately."
    ],
    "r79": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r98": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r108": [
      "metadata",
      "Typography and rules for prose and footnotes. The prose is anchored separately."
    ],
    "r109": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r117": [
      "metadata",
      "Typography and rules for prose and footnotes. The prose is anchored separately."
    ],
    "r118": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r143": [
      "metadata",
      "The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks."
    ],
    "r144": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r156": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r173": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r199": [
      "metadata",
      "The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks."
    ],
    "r200": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r239": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r259": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r305": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r329": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r355": [
      "metadata",
      "The rendered page was inspected. Its vector paths are typographic rules and equation glyphs whose content is captured with the equation blocks."
    ],
    "r356": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r388": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r419": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r436": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r445": [
      "navigation",
      "Chapter, section, or bibliography heading."
    ],
    "r451": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r452": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r454": [
      "navigation",
      "Chapter, section, or bibliography heading."
    ],
    "r461": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r462": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r466": [
      "navigation",
      "Chapter, section, or bibliography heading."
    ],
    "r472": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r473": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r483": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r484": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r490": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r491": [
      "metadata",
      "The original rendered page was visually verified as blank."
    ],
    "s01": [
      "navigation",
      "Book index or original PDF link."
    ],
    "s02": [
      "navigation",
      "Book index or original PDF link."
    ]
  },
  "raw_sha256": "a5c0024b2d7bcdc570cc4fdc908af4068748eec0a8868175135b2c126d12dc7a",
  "summary_sha256": "89add4e0457427deb8fee03a84856ddc8a145e9caa47c1c9ed4dabd1f2e67e94"
}
-->
