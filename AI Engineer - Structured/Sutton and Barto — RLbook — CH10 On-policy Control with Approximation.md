# On-policy Control with Approximation

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=265|Original PDF pages 265–278]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# On-policy Control with Approximation

### PDF page 265 · book page 243 · b01

````text
Chapter 10
````

### PDF page 265 · book page 243 · b02

````text
On-policy Control with
Approximation
````

### PDF page 265 · book page 243 · b03

````text
In this chapter we return to the control problem, now with parametric approximation of
the action-value function ˆq(s, a, w) ⇡q⇤(s, a), where w 2 Rd is a ﬁnite-dimensional weight
vector. We continue to restrict attention to the on-policy case, leaving o↵-policy methods
to Chapter 11. The present chapter features the semi-gradient Sarsa algorithm, the
natural extension of semi-gradient TD(0) (last chapter) to action values and to on-policy
control. In the episodic case, the extension is straightforward, but in the continuing case
we have to take a few steps backward and re-examine how we have used discounting to
deﬁne an optimal policy. Surprisingly, once we have genuine function approximation we
have to give up discounting and switch to a new “average-reward” formulation of the
control problem, with new “di↵erential” value functions.
````

### PDF page 265 · book page 243 · b04

````text
Starting ﬁrst in the episodic case, we extend the function approximation ideas presented
in the last chapter from state values to action values. Then we extend them to control
following the general pattern of on-policy GPI, using "-greedy for action selection. We
show results for n-step linear Sarsa on the Mountain Car problem. Then we turn to the
continuing case and repeat the development of these ideas for the average-reward case
with di↵erential values.
````

### PDF page 265 · book page 243 · b05

````text
10.1
Episodic Semi-gradient Control
````

### PDF page 265 · book page 243 · b06

````text
The extension of the semi-gradient prediction methods of Chapter 9 to action values is
straightforward. In this case it is the approximate action-value function, ˆq ⇡q⇡, that is
represented as a parameterized functional form with weight vector w. Whereas before we
considered random training examples of the form St 7! Ut, now we consider examples
of the form St, At 7! Ut. The update target Ut can be any approximation of q⇡(St, At),
including the usual backed-up values such as the full Monte Carlo return (Gt) or any
of the n-step Sarsa returns (7.4). The general gradient-descent update for action-value
````

### PDF page 266 · book page 244 · b01

````text
244
Chapter 10: On-policy Control with Approximation
````

### PDF page 266 · book page 244 · b02

````text
prediction is
````

### PDF page 266 · book page 244 · b03

````text
wt+1 .= wt + ↵
````

### PDF page 266 · book page 244 · b04

````text
rˆq(St, At, wt).
(10.1)
````

### PDF page 266 · book page 244 · b05

````text
Ut −ˆq(St, At, wt)
````

### PDF page 266 · book page 244 · b06

````text
h
````

### PDF page 266 · book page 244 · b07

````text
i
````

### PDF page 266 · book page 244 · b08

````text
For example, the update for the one-step Sarsa method is
````

### PDF page 266 · book page 244 · b09

````text
wt+1 .= wt + ↵
````

### PDF page 266 · book page 244 · b10

````text
Rt+1 + γˆq(St+1, At+1, wt) −ˆq(St, At, wt)
````

### PDF page 266 · book page 244 · b11

````text
rˆq(St, At, wt).
(10.2)
````

### PDF page 266 · book page 244 · b12

````text
h
````

### PDF page 266 · book page 244 · b13

````text
i
````

### PDF page 266 · book page 244 · b14

````text
We call this method episodic semi-gradient one-step Sarsa. For a constant policy, this
````

### PDF page 266 · book page 244 · b15

````text
method converges in the same way that TD(0) does, with the same kind of error bound
(9.14).
````

### PDF page 266 · book page 244 · b16

````text
To form control methods, we need to couple such action-value prediction methods with
techniques for policy improvement and action selection. Suitable techniques applicable to
continuous actions, or to actions from large discrete sets, are a topic of ongoing research
with as yet no clear resolution. On the other hand, if the action set is discrete and not too
large, then we can use the techniques already developed in previous chapters. That is, for
each possible action a available in the next state St+1, we can compute ˆq(St+1, a, wt) and
then ﬁnd the greedy action A⇤
````

### PDF page 266 · book page 244 · b17

````text
t+1 = argmaxa ˆq(St+1, a, wt). Policy improvement is then
done (in the on-policy case treated in this chapter) by changing the estimation policy to a
soft approximation of the greedy policy such as the "-greedy policy. Actions are selected
according to this same policy. Pseudocode for the complete algorithm is given in the box.
````

### PDF page 266 · book page 244 · b18

````text
Episodic Semi-gradient Sarsa for Estimating ˆq ⇡q⇤
````

### PDF page 266 · book page 244 · b19

````text
Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
Algorithm parameters: step size ↵> 0, small " > 0
Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
````

### PDF page 266 · book page 244 · b20

````text
Loop for each episode:
````

### PDF page 266 · book page 244 · b21

````text
S, A initial state and action of episode (e.g., "-greedy)
Loop for each step of episode:
````

### PDF page 266 · book page 244 · b22

````text
Take action A, observe R, S0
````

### PDF page 266 · book page 244 · b23

````text
If S0 is terminal:
````

### PDF page 266 · book page 244 · b24

````text
w w + ↵
````

### PDF page 266 · book page 244 · b25

````text
R −ˆq(S, A, w)
````

### PDF page 266 · book page 244 · b26

````text
⇥
````

### PDF page 266 · book page 244 · b27

````text
⇤
````

### PDF page 266 · book page 244 · b28

````text
rˆq(S, A, w)
Go to next episode
Choose A0 as a function of ˆq(S0, ·, w) (e.g., "-greedy)
w w + ↵
````

### PDF page 266 · book page 244 · b29

````text
R + γˆq(S0, A0, w) −ˆq(S, A, w)
````

### PDF page 266 · book page 244 · b30

````text
⇥
````

### PDF page 266 · book page 244 · b31

````text
⇤
````

### PDF page 266 · book page 244 · b32

````text
rˆq(S, A, w)
S S0
````

### PDF page 266 · book page 244 · b33

````text
A A0
````

### PDF page 266 · book page 244 · b34

````text
Example 10.1: Mountain Car Task
Consider the task of driving an underpowered
car up a steep mountain road, as suggested by the diagram in the upper left of Figure 10.1.
The diﬃculty is that gravity is stronger than the car’s engine, and even at full throttle
the car cannot accelerate up the steep slope. The only solution is to ﬁrst move away from
the goal and up the opposite slope on the left. Then, by applying full throttle the car
````

### PDF page 266 · book page 244 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=266|View original page]]

### PDF page 267 · book page 245 · b01

````text
10.1. Episodic Semi-gradient Control
245
````

### PDF page 267 · book page 245 · b02

````text
Goal
````

### PDF page 267 · book page 245 · b03

````text
MOUNTAIN   CAR
Goal
````

### PDF page 267 · book page 245 · b04

````text
Step 428
````

### PDF page 267 · book page 245 · b05

````text
Episode 12
````

### PDF page 267 · book page 245 · b06

````text
4
````

### PDF page 267 · book page 245 · b07

````text
27
````

### PDF page 267 · book page 245 · b08

````text
0
````

### PDF page 267 · book page 245 · b09

````text
0
````

### PDF page 267 · book page 245 · b10

````text
Velocity
````

### PDF page 267 · book page 245 · b11

````text
Position
````

### PDF page 267 · book page 245 · b12

````text
!.07
.07
Velocity
Velocity
````

### PDF page 267 · book page 245 · b13

````text
!1.2
Position
0.6
````

### PDF page 267 · book page 245 · b14

````text
Episode 104
Episode 1000
Episode 9000
````

### PDF page 267 · book page 245 · b15

````text
46
````

### PDF page 267 · book page 245 · b16

````text
104
````

### PDF page 267 · book page 245 · b17

````text
120
````

### PDF page 267 · book page 245 · b18

````text
0
````

### PDF page 267 · book page 245 · b19

````text
0
````

### PDF page 267 · book page 245 · b20

````text
0
````

### PDF page 267 · book page 245 · b21

````text
Velocity
````

### PDF page 267 · book page 245 · b22

````text
Velocity
````

### PDF page 267 · book page 245 · b23

````text
Velocity
````

### PDF page 267 · book page 245 · b24

````text
Position
````

### PDF page 267 · book page 245 · b25

````text
Position
````

### PDF page 267 · book page 245 · b26

````text
Position
````

### PDF page 267 · book page 245 · b27

````text
Figure 10.1:
The Mountain Car task (upper left panel) and the cost-to-go function
(−maxa ˆq(s, a, w)) learned during one run.
````

### PDF page 267 · book page 245 · b28

````text
can build up enough inertia to carry it up the steep slope even though it is slowing down
the whole way. This is a simple example of a continuous control task where things have
to get worse in a sense (farther from the goal) before they can get better. Many control
methodologies have great diﬃculties with tasks of this kind unless explicitly aided by a
human designer.
````

### PDF page 267 · book page 245 · b29

````text
The reward in this problem is −1 on all time steps until the car moves past its goal
position at the top of the mountain, which ends the episode. There are three possible
actions: full throttle forward (+1), full throttle reverse (−1), and zero throttle (0). The
car moves according to a simpliﬁed physics. Its position, xt, and velocity, ˙xt, are updated
by
````

### PDF page 267 · book page 245 · b30

````text
xt+1 .= bound
````

### PDF page 267 · book page 245 · b31

````text
xt + ˙xt+1
````

### PDF page 267 · book page 245 · b32

````text
⇥
````

### PDF page 267 · book page 245 · b33

````text
⇤
````

### PDF page 267 · book page 245 · b34

````text
,
````

### PDF page 267 · book page 245 · b35

````text
˙xt+1 .= bound
````

### PDF page 267 · book page 245 · b36

````text
˙xt + 0.001At −0.0025 cos(3xt)
````

### PDF page 267 · book page 245 · b37

````text
⇥
````

### PDF page 267 · book page 245 · b38

````text
⇤
````

### PDF page 267 · book page 245 · b39

````text
where the bound operation enforces −1.2 xt+1 0.5 and −0.07 ˙xt+1 0.07. In
addition, when xt+1 reached the left bound, ˙xt+1 was reset to zero. When it reached
the right bound, the goal was reached and the episode was terminated. Each episode
started from a random position xt 2 [−0.6, −0.4) and zero velocity. To convert the two
continuous state variables to binary features, we used grid-tilings as in Figure 9.9. We
used 8 tilings, with each tile covering 1/8th of the bounded distance in each dimension,
````

### PDF page 267 · book page 245 · visual evidence

Page inventory records 1 embedded image placements and 27 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=267|View original page]]

### PDF page 268 · book page 246 · b01

````text
246
Chapter 10: On-policy Control with Approximation
````

### PDF page 268 · book page 246 · b02

````text
and asymmetrical o↵sets as described in Section 9.5.4.1 The feature vectors x(s, a) created
by tile coding were then combined linearly with the parameter vector to approximate the
action-value function:
````

### PDF page 268 · book page 246 · b03

````text
ˆq(s, a, w) .= w>x(s, a) =
````

### PDF page 268 · book page 246 · b04

````text
wi · xi(s, a),
(10.3)
````

### PDF page 268 · book page 246 · b05

````text
i=1
````

### PDF page 268 · book page 246 · b06

````text
d
X
````

### PDF page 268 · book page 246 · b07

````text
for each pair of state, s, and action, a.
````

### PDF page 268 · book page 246 · b08

````text
Figure 10.1 shows what typically happens while learning to solve this task with this
form of function approximation.2 Shown is the negative of the value function (the cost-
to-go function) learned on a single run. The initial action values were all zero, which was
````

### PDF page 268 · book page 246 · b09

````text
optimistic (all true values are negative in this task), causing extensive exploration to occur
even though the exploration parameter, ", was 0. This can be seen in the middle-top panel
of the ﬁgure, labeled “Step 428”. At this time not even one episode had been completed,
but the car has oscillated back and forth in the valley, following circular trajectories in
state space. All the states visited frequently are valued worse than unexplored states,
because the actual rewards have been worse than what was (unrealistically) expected.
This continually drives the agent away from wherever it has been, to explore new states,
until a solution is found.
````

### PDF page 268 · book page 246 · b10

````text
Figure 10.2 shows several learning curves for semi-gradient Sarsa on this problem, with
various step sizes.
````

### PDF page 268 · book page 246 · b11

````text
1000
````

### PDF page 268 · book page 246 · b12

````text
400
````

### PDF page 268 · book page 246 · b13

````text
↵=0.1/8
````

### PDF page 268 · book page 246 · b14

````text
Mountain Car
Steps per episode
````

### PDF page 268 · book page 246 · b15

````text
↵=0.2/8
````

### PDF page 268 · book page 246 · b16

````text
200
````

### PDF page 268 · book page 246 · b17

````text
log scale
averaged over 100 runs
````

### PDF page 268 · book page 246 · b18

````text
↵=0.5/8
````

### PDF page 268 · book page 246 · b19

````text
100
````

### PDF page 268 · book page 246 · b20

````text
500
````

### PDF page 268 · book page 246 · b21

````text
0
````

### PDF page 268 · book page 246 · b22

````text
Episode
````

### PDF page 268 · book page 246 · b23

````text
Figure 10.2: Mountain Car learning curves for the semi-gradient Sarsa method with tile-coding
function approximation and "-greedy action selection.
````

### PDF page 268 · book page 246 · b24

````text
1In particular, we used the tile-coding software, available at http://incompleteideas.net/tiles/
tiles3.html, with iht=IHT(4096) and tiles(iht,8,[8*x/(0.5+1.2),8*xdot/(0.07+0.07)],[A]) to get
the indices of the ones in the feature vector for state (x, xdot) and action A.
````

### PDF page 268 · book page 246 · b25

````text
2This data is actually from the “semi-gradient Sarsa(λ)” algorithm that we will not meet until
Chapter 12, but semi-gradient Sarsa would behave similarly.
````

### PDF page 268 · book page 246 · visual evidence

Page inventory records 1 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=268|View original page]]

### PDF page 269 · book page 247 · b01

````text
10.2. Semi-gradient n-step Sarsa
247
````

### PDF page 269 · book page 247 · b02

````text
10.2
Semi-gradient n-step Sarsa
````

### PDF page 269 · book page 247 · b03

````text
We can obtain an n-step version of episodic semi-gradient Sarsa by using an n-step return
````

### PDF page 269 · book page 247 · b04

````text
as the update target in the semi-gradient Sarsa update equation (10.1). The n-step return
immediately generalizes from its tabular form (7.4) to a function approximation form:
````

### PDF page 269 · book page 247 · b05

````text
Gt:t+n .= Rt+1+γRt+2+· · ·+γn−1Rt+n+γnˆq(St+n, At+n, wt+n−1),
t+n < T, (10.4)
````

### PDF page 269 · book page 247 · b06

````text
with Gt:t+n .= Gt if t + n ≥T, as usual. The n-step update equation is
````

### PDF page 269 · book page 247 · b07

````text
wt+n .= wt+n−1 + ↵[Gt:t+n −ˆq(St, At, wt+n−1)] rˆq(St, At, wt+n−1),
0 t < T.
````

### PDF page 269 · book page 247 · b08

````text
(10.5)
````

### PDF page 269 · book page 247 · b09

````text
Complete pseudocode is given in the box below.
````

### PDF page 269 · book page 247 · b10

````text
Episodic semi-gradient n-step Sarsa for estimating ˆq ⇡q⇤or q⇡
````

### PDF page 269 · book page 247 · b11

````text
Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
Input: a policy ⇡(if estimating q⇡)
Algorithm parameters: step size ↵> 0, small " > 0, a positive integer n
Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
All store and access operations (St, At, and Rt) can take their index mod n + 1
````

### PDF page 269 · book page 247 · b12

````text
Loop for each episode:
````

### PDF page 269 · book page 247 · b13

````text
Initialize and store S0 6= terminal
Select and store an action A0 ⇠⇡(·|S0) or "-greedy wrt ˆq(S0, ·, w)
T 1
Loop for t = 0, 1, 2, . . . :
|
If t < T, then:
|
Take action At
|
Observe and store the next reward as Rt+1 and the next state as St+1
|
If St+1 is terminal, then:
|
T t + 1
|
else:
|
Select and store At+1 ⇠⇡(·|St+1) or "-greedy wrt ˆq(St+1, ·, w)
|
⌧ t −n + 1
(⌧is the time whose estimate is being updated)
|
If ⌧≥0:
|
G Pmin(⌧+n,T )
````

### PDF page 269 · book page 247 · b14

````text
i=⌧+1
γi−⌧−1Ri
|
If ⌧+ n < T, then G G + γnˆq(S⌧+n, A⌧+n, w)
(G⌧:⌧+n)
|
w w + ↵[G −ˆq(S⌧, A⌧, w)] rˆq(S⌧, A⌧, w)
Until ⌧= T −1
````

### PDF page 269 · book page 247 · b15

````text
As we have seen before, performance is best if an intermediate level of bootstrapping
is used, corresponding to an n larger than 1. Figure 10.3 shows how this algorithm tends
to learn faster and obtain a better asymptotic performance at n=8 than at n=1 on the
Mountain Car task. Figure 10.4 shows the results of a more detailed study of the e↵ect
of the parameters ↵and n on the rate of learning on this task.
````

### PDF page 269 · book page 247 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=269|View original page]]

### PDF page 270 · book page 248 · b01

````text
248
Chapter 10: On-policy Control with Approximation
````

### PDF page 270 · book page 248 · b02

````text
1000
````

### PDF page 270 · book page 248 · b03

````text
400
````

### PDF page 270 · book page 248 · b04

````text
Mountain Car
Steps per episode
````

### PDF page 270 · book page 248 · b05

````text
200
````

### PDF page 270 · book page 248 · b06

````text
log scale
averaged over 100 runs
````

### PDF page 270 · book page 248 · b07

````text
n=1
````

### PDF page 270 · book page 248 · b08

````text
n=8
````

### PDF page 270 · book page 248 · b09

````text
100
````

### PDF page 270 · book page 248 · b10

````text
500
````

### PDF page 270 · book page 248 · b11

````text
0
````

### PDF page 270 · book page 248 · b12

````text
Episode
````

### PDF page 270 · book page 248 · b13

````text
Figure 10.3: Performance of one-step vs 8-step semi-gradient Sarsa on the Mountain Car task.
Good step sizes were used: ↵= 0.5/8 for n = 1 and ↵= 0.3/8 for n = 8.
````

### PDF page 270 · book page 248 · b14

````text
300
````

### PDF page 270 · book page 248 · b15

````text
n=16
n=1
````

### PDF page 270 · book page 248 · b16

````text
n=8
````

### PDF page 270 · book page 248 · b17

````text
280
````

### PDF page 270 · book page 248 · b18

````text
n=4
````

### PDF page 270 · book page 248 · b19

````text
260
````

### PDF page 270 · book page 248 · b20

````text
Mountain Car
Steps per episode
````

### PDF page 270 · book page 248 · b21

````text
n=2
````

### PDF page 270 · book page 248 · b22

````text
averaged over
ﬁrst 50 episodes
````

### PDF page 270 · book page 248 · b23

````text
n=16
````

### PDF page 270 · book page 248 · b24

````text
240
````

### PDF page 270 · book page 248 · b25

````text
and 100 runs
````

### PDF page 270 · book page 248 · b26

````text
n=1
n=2
n=4
n=8
````

### PDF page 270 · book page 248 · b27

````text
220
````

### PDF page 270 · book page 248 · b28

````text
0
0.5
1
1.5
````

### PDF page 270 · book page 248 · b29

````text
↵×  number of tilings (8)
````

### PDF page 270 · book page 248 · b30

````text
Figure 10.4: E↵ect of the ↵and n on early performance of n-step semi-gradient Sarsa and
tile-coding function approximation on the Mountain Car task. As usual, an intermediate level of
bootstrapping (n = 4) performed best. These results are for selected ↵values, on a log scale,
and then connected by straight lines. The standard errors ranged from 0.5 (less than the line
width) for n = 1 to about 4 for n = 16, so the main e↵ects are all statistically signiﬁcant.
````

### PDF page 270 · book page 248 · b31

````text
Exercise 10.1 We have not explicitly considered or given pseudocode for any Monte Carlo
````

### PDF page 270 · book page 248 · b32

````text
methods in this chapter. What would they be like? Why is it reasonable not to give
pseudocode for them? How would they perform on the Mountain Car task?
⇤
````

### PDF page 270 · book page 248 · b33

````text
Exercise 10.2 Give pseudocode for semi-gradient one-step Expected Sarsa for control. ⇤
````

### PDF page 270 · book page 248 · b34

````text
Exercise 10.3 Why do the results shown in Figure 10.4 have higher standard errors at
````

### PDF page 270 · book page 248 · b35

````text
large n than at small n?
⇤
````

### PDF page 270 · book page 248 · visual evidence

Page inventory records 2 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=270|View original page]]

### PDF page 271 · book page 249 · b01

````text
10.3. Average Reward: A New Problem Setting for Continuing Tasks
249
````

### PDF page 271 · book page 249 · b02

````text
10.3
Average Reward: A New Problem Setting for
Continuing Tasks
````

### PDF page 271 · book page 249 · b03

````text
We now introduce a third classical setting—alongside the episodic and discounted settings—
````

### PDF page 271 · book page 249 · b04

````text
for formulating the goal in Markov decision problems (MDPs). Like the discounted
setting, the average reward setting applies to continuing problems, problems for which the
interaction between agent and environment goes on and on forever without termination
or start states. Unlike that setting, however, there is no discounting—the agent cares just
as much about delayed rewards as it does about immediate reward. The average-reward
setting is one of the major settings commonly considered in the classical theory of dynamic
programming and less-commonly in reinforcement learning. As we discuss in the next
section, the discounted setting is problematic with function approximation, and thus the
average-reward setting is needed to replace it.
````

### PDF page 271 · book page 249 · b05

````text
In the average-reward setting, the quality of a policy ⇡is deﬁned as the average rate of
reward, or simply average reward, while following that policy, which we denote as r(⇡):
````

### PDF page 271 · book page 249 · b06

````text
r(⇡) .= lim
````

### PDF page 271 · book page 249 · b07

````text
1
h
````

### PDF page 271 · book page 249 · b08

````text
E[Rt | S0, A0:t−1 ⇠⇡]
(10.6)
````

### PDF page 271 · book page 249 · b09

````text
h!1
````

### PDF page 271 · book page 249 · b10

````text
t=1
````

### PDF page 271 · book page 249 · b11

````text
h
X
````

### PDF page 271 · book page 249 · b12

````text
= lim
````

### PDF page 271 · book page 249 · b13

````text
t!1 E[Rt | S0, A0:t−1 ⇠⇡] ,
(10.7)
````

### PDF page 271 · book page 249 · b14

````text
=
````

### PDF page 271 · book page 249 · b15

````text
µ⇡(s)
````

### PDF page 271 · book page 249 · b16

````text
⇡(a|s)
````

### PDF page 271 · book page 249 · b17

````text
p(s0, r|s, a)r,
````

### PDF page 271 · book page 249 · b18

````text
s
````

### PDF page 271 · book page 249 · b19

````text
a
````

### PDF page 271 · book page 249 · b20

````text
s0,r
````

### PDF page 271 · book page 249 · b21

````text
X
````

### PDF page 271 · book page 249 · b22

````text
X
````

### PDF page 271 · book page 249 · b23

````text
X
````

### PDF page 271 · book page 249 · b24

````text
where the expectations are conditioned on the initial state, S0, and on the subsequent
actions, A0, A1, . . . , At−1, being taken according to ⇡. The second and third equations
hold if the steady-state distribution, µ⇡(s) .= limt!1 Pr{St =s |A0:t−1 ⇠⇡}, exists and
is independent of S0, in other words, if the MDP is ergodic. In an ergodic MDP, the
starting state and any early decision made by the agent can have only a temporary e↵ect;
in the long run the expectation of being in a state depends only on the policy and the
MDP transition probabilities. Ergodicity is suﬃcient but not necessary to guarantee the
existence of the limit in (10.6).
````

### PDF page 271 · book page 249 · b25

````text
There are subtle distinctions that can be drawn between di↵erent kinds of optimality
in the undiscounted continuing case. Nevertheless, for most practical purposes it may
be adequate simply to order policies according to their average reward per time step,
in other words, according to their r(⇡). This quantity is essentially the average reward
under ⇡, as suggested by (10.7), or the reward rate. In particular, we consider all policies
that attain the maximal value of r(⇡) to be optimal.
````

### PDF page 271 · book page 249 · b26

````text
Note that the steady state distribution µ⇡is the special distribution under which, if
you select actions according to ⇡, you remain in the same distribution. That is, for which
````

### PDF page 271 · book page 249 · b27

````text
µ⇡(s)
````

### PDF page 271 · book page 249 · b28

````text
⇡(a|s)p(s0|s, a) = µ⇡(s0).
(10.8)
````

### PDF page 271 · book page 249 · b29

````text
s
````

### PDF page 271 · book page 249 · b30

````text
a
````

### PDF page 271 · book page 249 · b31

````text
X
````

### PDF page 271 · book page 249 · b32

````text
X
````

### PDF page 271 · book page 249 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=271|View original page]]

### PDF page 272 · book page 250 · b01

````text
250
Chapter 10: On-policy Control with Approximation
````

### PDF page 272 · book page 250 · b02

````text
In the average-reward setting, returns are deﬁned in terms of di↵erences between
rewards and the average reward:
````

### PDF page 272 · book page 250 · b03

````text
Gt
.= Rt+1 −r(⇡) + Rt+2 −r(⇡) + Rt+3 −r(⇡) + · · · .
(10.9)
````

### PDF page 272 · book page 250 · b04

````text
This is known as the di↵erential return, and the corresponding value functions are
known as di↵erential value functions. Di↵erential value functions are deﬁned in terms
of the new return just as conventional value functions were deﬁned in terms of the
discounted return; thus we will use the same notation, v⇡(s)
.= E⇡[Gt|St = s] and
q⇡(s, a) .= E⇡[Gt|St = s, At = a] (similarly for v⇤and q⇤), for di↵erential value functions.
Di↵erential value functions also have Bellman equations, just slightly di↵erent from those
we have seen earlier. We simply remove all γs and replace all rewards by the di↵erence
between the reward and the true average reward:
````

### PDF page 272 · book page 250 · b05

````text
,
````

### PDF page 272 · book page 250 · b06

````text
v⇡(s) =
````

### PDF page 272 · book page 250 · b07

````text
⇡(a|s)
````

### PDF page 272 · book page 250 · b08

````text
p(s0, r|s, a)
````

### PDF page 272 · book page 250 · b09

````text
r −r(⇡) + v⇡(s0)
````

### PDF page 272 · book page 250 · b10

````text
a
````

### PDF page 272 · book page 250 · b11

````text
r,s0
````

### PDF page 272 · book page 250 · b12

````text
h
````

### PDF page 272 · book page 250 · b13

````text
i
````

### PDF page 272 · book page 250 · b14

````text
X
````

### PDF page 272 · book page 250 · b15

````text
X
````

### PDF page 272 · book page 250 · b16

````text
,
````

### PDF page 272 · book page 250 · b17

````text
q⇡(s, a) =
````

### PDF page 272 · book page 250 · b18

````text
p(s0, r|s, a)
````

### PDF page 272 · book page 250 · b19

````text
r −r(⇡) +
````

### PDF page 272 · book page 250 · b20

````text
⇡(a0|s0)q⇡(s0, a0)
````

### PDF page 272 · book page 250 · b21

````text
r,s0
````

### PDF page 272 · book page 250 · b22

````text
a0
````

### PDF page 272 · book page 250 · b23

````text
h
````

### PDF page 272 · book page 250 · b24

````text
i
````

### PDF page 272 · book page 250 · b25

````text
X
````

### PDF page 272 · book page 250 · b26

````text
X
````

### PDF page 272 · book page 250 · b27

````text
, and
````

### PDF page 272 · book page 250 · b28

````text
a
````

### PDF page 272 · book page 250 · b29

````text
v⇤(s) = max
````

### PDF page 272 · book page 250 · b30

````text
⇡
r(⇡) + v⇤(s0)
````

### PDF page 272 · book page 250 · b31

````text
p(s0, r|s, a)
````

### PDF page 272 · book page 250 · b32

````text
r −max
````

### PDF page 272 · book page 250 · b33

````text
r,s0
````

### PDF page 272 · book page 250 · b34

````text
h
````

### PDF page 272 · book page 250 · b35

````text
i
````

### PDF page 272 · book page 250 · b36

````text
X
````

### PDF page 272 · book page 250 · b37

````text
⇡
r(⇡) + max
````

### PDF page 272 · book page 250 · b38

````text
q⇤(s, a) =
````

### PDF page 272 · book page 250 · b39

````text
a0 q⇤(s0, a0)
````

### PDF page 272 · book page 250 · b40

````text
p(s0, r|s, a)
````

### PDF page 272 · book page 250 · b41

````text
r −max
````

### PDF page 272 · book page 250 · b42

````text
r,s0
````

### PDF page 272 · book page 250 · b43

````text
h
````

### PDF page 272 · book page 250 · b44

````text
i
````

### PDF page 272 · book page 250 · b45

````text
X
````

### PDF page 272 · book page 250 · b46

````text
(cf. (3.14), Exercise 3.17, (3.19), and (3.20)).
````

### PDF page 272 · book page 250 · b47

````text
There is also a di↵erential form of the two TD errors:
````

### PDF page 272 · book page 250 · b48

````text
δt
.= Rt+1−¯Rt + ˆv(St+1,wt) −ˆv(St,wt),
(10.10)
````

### PDF page 272 · book page 250 · b49

````text
and
````

### PDF page 272 · book page 250 · b50

````text
δt
.= Rt+1−¯Rt + ˆq(St+1, At+1, wt) −ˆq(St, At, wt),
(10.11)
````

### PDF page 272 · book page 250 · b51

````text
where ¯Rt is an estimate at time t of the average reward r(⇡). With these alternate
deﬁnitions, most of our algorithms and many theoretical results carry through to the
average-reward setting without change.
````

### PDF page 272 · book page 250 · b52

````text
For example, an average reward version of semi-gradient Sarsa could be deﬁned just as
in (10.2) except with the di↵erential version of the TD error. That is, by
````

### PDF page 272 · book page 250 · b53

````text
wt+1 .= wt + ↵δtrˆq(St, At, wt),
(10.12)
````

### PDF page 272 · book page 250 · b54

````text
with δt given by (10.11). Pseudocode for a complete algorithm is given in the box on the
next page. One limitation of this algorithm is that it does not converge to the di↵erential
values but to the di↵erential values plus an arbitrary o↵set. Notice that the Bellman
equations and TD errors given above are una↵ected if all the values are shifted by the
same amount. Thus, the o↵set may not matter in practice. How this algorithm could be
changed to eliminate the o↵set is an interesting question for future research.
````

### PDF page 272 · book page 250 · b55

````text
Exercise 10.4 Give pseudocode for a di↵erential version of semi-gradient Q-learning. ⇤
Exercise 10.5
What equations are needed (beyond 10.10) to specify the di↵erential
version of TD(0)?
⇤
````

### PDF page 272 · book page 250 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=272|View original page]]

### PDF page 273 · book page 251 · b01

````text
10.3. Average Reward: A New Problem Setting for Continuing Tasks
251
````

### PDF page 273 · book page 251 · b02

````text
Di↵erential semi-gradient Sarsa for estimating ˆq ⇡q⇤
````

### PDF page 273 · book page 251 · b03

````text
Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
Algorithm parameters: step sizes ↵, β > 0, small " > 0
Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
Initialize average reward estimate ¯R 2 R arbitrarily (e.g., ¯R = 0)
````

### PDF page 273 · book page 251 · b04

````text
Initialize state S, and action A
Loop for each step:
````

### PDF page 273 · book page 251 · b05

````text
Take action A, observe R, S0
````

### PDF page 273 · book page 251 · b06

````text
Choose A0 as a function of ˆq(S0, ·, w) (e.g., "-greedy)
δ R −¯R + ˆq(S0, A0, w) −ˆq(S, A, w)
````

### PDF page 273 · book page 251 · b07

````text
¯R ¯R + βδ
w w + ↵δrˆq(S, A, w)
S S0
````

### PDF page 273 · book page 251 · b08

````text
A A0
````

### PDF page 273 · book page 251 · b09

````text
Exercise 10.6 Suppose there is an MDP that under any policy produces the deterministic
````

### PDF page 273 · book page 251 · b10

````text
sequence of rewards +1, 0, +1, 0, +1, 0, . . . going on forever. Technically, this violates
ergodicity; there is no stationary limiting distribution µ⇡and the limit (10.7) does not
exist. Nevertheless, the average reward (10.6) is well deﬁned. What is it? Now consider
two states in this MDP. From A, the reward sequence is exactly as described above,
starting with a +1, whereas, from B, the reward sequence starts with a 0 and then
continues with +1, 0, +1, 0, . . .. We would like to compute the di↵erential values of A and
B. Unfortunately, the di↵erential return (10.9) is not well deﬁned when starting from
these states as the implicit limit does not exist. To repair this, one could alternatively
deﬁne the di↵erential value of a state as
````

### PDF page 273 · book page 251 · b11

````text
.
(10.13)
````

### PDF page 273 · book page 251 · b12

````text
E⇡[Rt+1|S0 =s] −r(⇡)
````

### PDF page 273 · book page 251 · b13

````text
v⇡(s) .= lim
γ!1 lim
````

### PDF page 273 · book page 251 · b14

````text
h!1
````

### PDF page 273 · book page 251 · b15

````text
t=0
````

### PDF page 273 · book page 251 · b16

````text
γt⇣
````

### PDF page 273 · book page 251 · b17

````text
⌘
````

### PDF page 273 · book page 251 · b18

````text
h
X
````

### PDF page 273 · book page 251 · b19

````text
Under this deﬁnition, what are the di↵erential values of states A and B?
⇤
````

### PDF page 273 · book page 251 · b20

````text
Exercise 10.7 Consider a Markov reward process consisting of a ring of three states A, B,
````

### PDF page 273 · book page 251 · b21

````text
and C, with state transitions going deterministically around the ring. A reward of +1 is
received upon arrival in A and otherwise the reward is 0. What are the di↵erential values
of the three states, using (10.13)?
⇤
````

### PDF page 273 · book page 251 · b22

````text
Exercise 10.8 The pseudocode in the box on page 251 updates ¯Rt using δt as an error
````

### PDF page 273 · book page 251 · b23

````text
rather than simply Rt+1 −¯Rt. Both errors work, but using δt is better. To see why,
consider the ring MRP of three states from Exercise 10.7. The estimate of the average
reward should tend towards its true value of 1
````

### PDF page 273 · book page 251 · b24

````text
3. Suppose it was already there and was
held stuck there. What would the sequence of Rt+1 −¯Rt errors be? What would the
sequence of δt errors be (using Equation 10.10)? Which error sequence would produce
a more stable estimate of the average reward if the estimate were allowed to change in
response to the errors? Why?
⇤
````

### PDF page 273 · book page 251 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=273|View original page]]

### PDF page 274 · book page 252 · b01

````text
252
Chapter 10: On-policy Control with Approximation
````

### PDF page 274 · book page 252 · b02

````text
Example 10.2: An Access-Control Queuing Task
This is a decision task involving
access control to a set of 10 servers. Customers of four di↵erent priorities arrive at a
single queue. If given access to a server, the customers pay a reward of 1, 2, 4, or 8 to
the server, depending on their priority, with higher priority customers paying more. In
each time step, the customer at the head of the queue is either accepted (assigned to one
of the servers) or rejected (removed from the queue, with a reward of zero). In either
case, on the next time step the next customer in the queue is considered. The queue
never empties, and the priorities of the customers in the queue are uniformly randomly
distributed. Of course a customer cannot be served if there is no free server; the customer
is always rejected in this case. Each busy server becomes free with probability p = 0.06
on each time step. Although we have just described them for deﬁniteness, let us assume
the statistics of arrivals and departures are unknown. The task is to decide on each step
whether to accept or reject the next customer, on the basis of his priority and the number
of free servers, so as to maximize long-term reward without discounting.
````

### PDF page 274 · book page 252 · b03

````text
In this example we consider a tabular solution to this problem. Although there is no
generalization between states, we can still consider it in the general function approximation
setting as this setting generalizes the tabular setting. Thus we have a di↵erential action-
value estimate for each pair of state (number of free servers and priority of the customer
at the head of the queue) and action (accept or reject). Figure 10.5 shows the solution
found by di↵erential semi-gradient Sarsa with parameters ↵= 0.01, β = 0.01, and " = 0.1.
The initial action values and ¯R were zero.
````

### PDF page 274 · book page 252 · b04

````text
1
````

### PDF page 274 · book page 252 · b05

````text
REJECT
````

### PDF page 274 · book page 252 · b06

````text
2
````

### PDF page 274 · book page 252 · b07

````text
Priority
````

### PDF page 274 · book page 252 · b08

````text
POLICY
````

### PDF page 274 · book page 252 · b09

````text
4
````

### PDF page 274 · book page 252 · b10

````text
8
ACCEPT
````

### PDF page 274 · book page 252 · b11

````text
1
2
3
4
5
6
7
8
9
10
Number of free servers
````

### PDF page 274 · book page 252 · b12

````text
priority 8
````

### PDF page 274 · book page 252 · b13

````text
10
````

### PDF page 274 · book page 252 · b14

````text
priority 4
````

### PDF page 274 · book page 252 · b15

````text
5
````

### PDF page 274 · book page 252 · b16

````text
priority 2
````

### PDF page 274 · book page 252 · b17

````text
Diﬀerential
````

### PDF page 274 · book page 252 · b18

````text
0
````

### PDF page 274 · book page 252 · b19

````text
priority 1
````

### PDF page 274 · book page 252 · b20

````text
VALUE
FUNCTION
````

### PDF page 274 · book page 252 · b21

````text
value of 
best action
````

### PDF page 274 · book page 252 · b22

````text
-5
````

### PDF page 274 · book page 252 · b23

````text
-10
````

### PDF page 274 · book page 252 · b24

````text
0
````

### PDF page 274 · book page 252 · b25

````text
1
2
3
4
5
6
7
8
9
10
````

### PDF page 274 · book page 252 · b26

````text
Number of free servers
````

### PDF page 274 · book page 252 · b27

````text
Figure 10.5: The policy and value function found by di↵erential semi-gradient one-step Sarsa
on the access-control queuing task after 2 million steps. The drop on the right of the graph
is probably due to insuﬃcient data; many of these states were never experienced. The value
learned for ¯R was about 2.31. (Note that priority 1 here is the lowest priority.)
````

### PDF page 274 · book page 252 · visual evidence

Page inventory records 1 embedded image placements and 27 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=274|View original page]]

### PDF page 275 · book page 253 · b01

````text
10.4. Deprecating the Discounted Setting
253
````

### PDF page 275 · book page 253 · b02

````text
10.4
Deprecating the Discounted Setting
````

### PDF page 275 · book page 253 · b03

````text
The continuing, discounted problem formulation has been very useful in the tabular case,
in which the returns from each state can be separately identiﬁed and averaged. But in the
approximate case it is questionable whether one should ever use this problem formulation.
````

### PDF page 275 · book page 253 · b04

````text
To see why, consider an inﬁnite sequence of returns with no beginning or end, and no
clearly identiﬁed states. The states might be represented only by feature vectors, which
may do little to distinguish the states from each other. As a special case, all of the feature
vectors may be the same. Thus one really has only the reward sequence (and the actions),
and performance has to be assessed purely from these. How could it be done? One way
is by averaging the rewards over a long interval—this is the idea of the average-reward
setting. How could discounting be used? Well, for each time step we could measure
the discounted return. Some returns would be small and some big, so again we would
have to average them over a suﬃciently large time interval. In the continuing setting
there are no starts and ends, and no special time steps, so there is nothing else that
could be done. However, if you do this, it turns out that the average of the discounted
returns is proportional to the average reward. In fact, for policy ⇡, the average of the
discounted returns is always r(⇡)/(1 −γ), that is, it is essentially the average reward,
r(⇡). In particular, the ordering of all policies in the average discounted return setting
would be exactly the same as in the average-reward setting. The discount rate γ thus has
no e↵ect on the problem formulation. It could in fact be zero and the ranking would be
unchanged.
````

### PDF page 275 · book page 253 · b05

````text
This surprising fact is proven in the box on the next page, but the basic idea can
be seen via a symmetry argument. Each time step is exactly the same as every other.
With discounting, every reward will appear exactly once in each position in some return.
The tth reward will appear undiscounted in the t −1st return, discounted once in the
t −2nd return, and discounted 999 times in the t −1000th return. The weight on the
tth reward is thus 1 + γ + γ2 + γ3 + · · · = 1/(1 −γ). Because all states are the same,
they are all weighted by this, and thus the average of the returns will be this times the
average reward, or r(⇡)/(1 −γ).
````

### PDF page 275 · book page 253 · b06

````text
This example and the more general argument in the box show that if we optimized
discounted value over the on-policy distribution, then the e↵ect would be identical to
optimizing undiscounted average reward; the actual value of γ would have no e↵ect. This
strongly suggests that discounting has no role to play in the deﬁnition of the control
problem with function approximation. One can nevertheless go ahead and use discounting
in solution methods. The discounting parameter γ changes from a problem parameter
to a solution method parameter! Unfortunately, discounting algorithms with function
approximation do not optimize discounted value over the on-policy distribution, and thus
are not guaranteed to optimize average reward.
````

### PDF page 275 · book page 253 · b07

````text
The root cause of the diﬃculties with the discounted control setting is that with
function approximation we have lost the policy improvement theorem (Section 4.2). It is
no longer true that if we change the policy to improve the discounted value of one state
then we are guaranteed to have improved the overall policy in any useful sense. That
guarantee was key to the theory of our reinforcement learning control methods. With
````

### PDF page 275 · book page 253 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=275|View original page]]

### PDF page 276 · book page 254 · b01

````text
254
Chapter 10: On-policy Control with Approximation
````

### PDF page 276 · book page 254 · b02

````text
The Futility of Discounting in Continuing Problems
````

### PDF page 276 · book page 254 · b03

````text
Perhaps discounting can be saved by choosing an objective that sums discounted
values over the distribution with which states occur under the policy:
````

### PDF page 276 · book page 254 · b04

````text
J(⇡) =
````

### PDF page 276 · book page 254 · b05

````text
µ⇡(s)vγ
````

### PDF page 276 · book page 254 · b06

````text
⇡(s)
(where vγ
````

### PDF page 276 · book page 254 · b07

````text
⇡is the discounted value function)
````

### PDF page 276 · book page 254 · b08

````text
s
````

### PDF page 276 · book page 254 · b09

````text
X
````

### PDF page 276 · book page 254 · b10

````text
=
````

### PDF page 276 · book page 254 · b11

````text
µ⇡(s)
````

### PDF page 276 · book page 254 · b12

````text
⇡(s0)]
(Bellman Eq.)
````

### PDF page 276 · book page 254 · b13

````text
⇡(a|s)
````

### PDF page 276 · book page 254 · b14

````text
p(s0, r|s, a) [r + γvγ
````

### PDF page 276 · book page 254 · b15

````text
s
````

### PDF page 276 · book page 254 · b16

````text
a
````

### PDF page 276 · book page 254 · b17

````text
r
````

### PDF page 276 · book page 254 · b18

````text
s0
````

### PDF page 276 · book page 254 · b19

````text
X
````

### PDF page 276 · book page 254 · b20

````text
X
````

### PDF page 276 · book page 254 · b21

````text
X
````

### PDF page 276 · book page 254 · b22

````text
X
````

### PDF page 276 · book page 254 · b23

````text
= r(⇡) +
````

### PDF page 276 · book page 254 · b24

````text
µ⇡(s)
````

### PDF page 276 · book page 254 · b25

````text
⇡(s0)
(from (10.7))
````

### PDF page 276 · book page 254 · b26

````text
⇡(a|s)
````

### PDF page 276 · book page 254 · b27

````text
p(s0, r|s, a)γvγ
````

### PDF page 276 · book page 254 · b28

````text
s
````

### PDF page 276 · book page 254 · b29

````text
a
````

### PDF page 276 · book page 254 · b30

````text
r
````

### PDF page 276 · book page 254 · b31

````text
s0
````

### PDF page 276 · book page 254 · b32

````text
X
````

### PDF page 276 · book page 254 · b33

````text
X
````

### PDF page 276 · book page 254 · b34

````text
X
````

### PDF page 276 · book page 254 · b35

````text
X
````

### PDF page 276 · book page 254 · b36

````text
= r(⇡) + γ
````

### PDF page 276 · book page 254 · b37

````text
vγ
````

### PDF page 276 · book page 254 · b38

````text
µ⇡(s)
````

### PDF page 276 · book page 254 · b39

````text
⇡(s0)
````

### PDF page 276 · book page 254 · b40

````text
⇡(a|s)p(s0|s, a)
(from (3.4))
````

### PDF page 276 · book page 254 · b41

````text
s
````

### PDF page 276 · book page 254 · b42

````text
a
````

### PDF page 276 · book page 254 · b43

````text
s0
````

### PDF page 276 · book page 254 · b44

````text
X
````

### PDF page 276 · book page 254 · b45

````text
X
````

### PDF page 276 · book page 254 · b46

````text
X
````

### PDF page 276 · book page 254 · b47

````text
= r(⇡) + γ
````

### PDF page 276 · book page 254 · b48

````text
vγ
````

### PDF page 276 · book page 254 · b49

````text
⇡(s0)µ⇡(s0)
(from (10.8))
````

### PDF page 276 · book page 254 · b50

````text
s0
````

### PDF page 276 · book page 254 · b51

````text
X
````

### PDF page 276 · book page 254 · b52

````text
= r(⇡) + γJ(⇡)
````

### PDF page 276 · book page 254 · b53

````text
= r(⇡) + γr(⇡) + γ2J(⇡)
````

### PDF page 276 · book page 254 · b54

````text
= r(⇡) + γr(⇡) + γ2r(⇡) + γ3r(⇡) + · · ·
````

### PDF page 276 · book page 254 · b55

````text
=
1
1 −γ r(⇡).
````

### PDF page 276 · book page 254 · b56

````text
The proposed discounted objective orders policies identically to the undiscounted
(average reward) objective. The discount rate γ does not inﬂuence the ordering!
````

### PDF page 276 · book page 254 · b57

````text
function approximation we have lost it!
````

### PDF page 276 · book page 254 · b58

````text
In fact, the lack of a policy improvement theorem is also a theoretical lacuna for the
total-episodic and average-reward settings. Once we introduce function approximation
we can no longer guarantee improvement for any setting. In Chapter 13 we introduce an
alternative class of reinforcement learning algorithms based on parameterized policies,
and there we have a theoretical guarantee called the “policy-gradient theorem” which
plays a similar role as the policy improvement theorem. But for methods that learn
action values we seem to be currently without a local improvement guarantee (possibly
the approach taken by Perkins and Precup (2003) may provide a part of the answer). We
do know that "-greediﬁcation may sometimes result in an inferior policy, as policies may
chatter among good policies rather than converge (Gordon, 1996a). This is an area with
multiple open theoretical questions.
````

### PDF page 276 · book page 254 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=276|View original page]]

### PDF page 277 · book page 255 · b01

````text
10.5. Di↵erential Semi-gradient n-step Sarsa
255
````

### PDF page 277 · book page 255 · b02

````text
10.5
Di↵erential Semi-gradient n-step Sarsa
````

### PDF page 277 · book page 255 · b03

````text
In order to generalize to n-step bootstrapping, we need an n-step version of the TD error.
We begin by generalizing the n-step return (7.4) to its di↵erential form, with function
````

### PDF page 277 · book page 255 · b04

````text
approximation:
````

### PDF page 277 · book page 255 · b05

````text
Gt:t+n .= Rt+1−¯Rt+n−1 + · · · + Rt+n−¯Rt+n−1 + ˆq(St+n, At+n, wt+n−1),
(10.14)
````

### PDF page 277 · book page 255 · b06

````text
where ¯R is an estimate of r(⇡), n ≥1, and t + n < T. If t + n ≥T, then we deﬁne
Gt:t+n .= Gt as usual. The n-step TD error is then
````

### PDF page 277 · book page 255 · b07

````text
δt .= Gt:t+n −ˆq(St, At, w),
(10.15)
````

### PDF page 277 · book page 255 · b08

````text
after which we can apply our usual semi-gradient Sarsa update (10.12). Pseudocode for
the complete algorithm is given in the box.
````

### PDF page 277 · book page 255 · b09

````text
Di↵erential semi-gradient n-step Sarsa for estimating ˆq ⇡q⇡or q⇤
````

### PDF page 277 · book page 255 · b10

````text
Input: a di↵erentiable function ˆq : S ⇥A ⇥Rd ! R, a policy ⇡
Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
Initialize average-reward estimate ¯R 2 R arbitrarily (e.g., ¯R = 0)
Algorithm parameters: step sizes ↵, β > 0, small " > 0, a positive integer n
All store and access operations (St, At, and Rt) can take their index mod n + 1
````

### PDF page 277 · book page 255 · b11

````text
Initialize and store S0 and A0
Loop for each step, t = 0, 1, 2, . . . :
````

### PDF page 277 · book page 255 · b12

````text
Take action At
Observe and store the next reward as Rt+1 and the next state as St+1
Select and store an action At+1 ⇠⇡(·|St+1), or "-greedy wrt ˆq(St+1, ·, w)
⌧ t −n + 1
(⌧is the time whose estimate is being updated)
If ⌧≥0:
````

### PDF page 277 · book page 255 · b13

````text
δ P⌧+n
````

### PDF page 277 · book page 255 · b14

````text
i=⌧+1(Ri −¯R) + ˆq(S⌧+n, A⌧+n, w) −ˆq(S⌧, A⌧, w)
¯R ¯R + βδ
w w + ↵δrˆq(S⌧, A⌧, w)
````

### PDF page 277 · book page 255 · b15

````text
Exercise 10.9
In the di↵erential semi-gradient n-step Sarsa algorithm, the step-size
parameter on the average reward, β, needs to be quite small so that ¯R becomes a good
long-term estimate of the average reward. Unfortunately, ¯R will then be biased by its
initial value for many steps, which may make learning ineﬃcient. Alternatively, one could
use a sample average of the observed rewards for ¯R. That would initially adapt rapidly
but in the long run would also adapt slowly. As the policy slowly changed, ¯R would also
change; the potential for such long-term nonstationarity makes sample-average methods
ill-suited. In fact, the step-size parameter on the average reward is a perfect place to use
the unbiased constant-step-size trick from Exercise 2.7. Describe the speciﬁc changes
needed to the boxed algorithm for di↵erential semi-gradient n-step Sarsa to use this
trick.
⇤
````

### PDF page 277 · book page 255 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=277|View original page]]

### PDF page 278 · book page 256 · b01

````text
256
Chapter 10: On-policy Control with Approximation
````

### PDF page 278 · book page 256 · b02

````text
10.6
Summary
````

### PDF page 278 · book page 256 · b03

````text
In this chapter we have extended the ideas of parameterized function approximation and
semi-gradient descent, introduced in the previous chapter, to control. The extension is
immediate for the episodic case, but for the continuing case we have to introduce a whole
new problem formulation based on maximizing the average reward setting per time step.
Surprisingly, the discounted formulation cannot be carried over to control in the presence
of approximations. In the approximate case most policies cannot be represented by a
value function. The arbitrary policies that remain need to be ranked, and the scalar
average reward r(⇡) provides an e↵ective way to do this.
````

### PDF page 278 · book page 256 · b04

````text
The average reward formulation involves new di↵erential versions of value functions,
Bellman equations, and TD errors, but all of these parallel the old ones, and the
conceptual changes are small. There is also a new parallel set of di↵erential algorithms
for the average-reward case.
````

### PDF page 278 · book page 256 · b05

````text
Bibliographical and Historical Remarks
````

### PDF page 278 · book page 256 · b06

````text
10.1
Semi-gradient Sarsa with function approximation was ﬁrst explored by Rummery
and Niranjan (1994). Linear semi-gradient Sarsa with "-greedy action selection
does not converge in the usual sense, but does enter a bounded region near
the best solution (Gordon, 1996a, 2001). Precup and Perkins (2003) showed
convergence in a di↵erentiable action selection setting. See also Perkins and
Pendrith (2002) and Melo, Meyn, and Ribeiro (2008). The mountain–car example
is based on a similar task studied by Moore (1990), but the exact form used here
is from Sutton (1996).
````

### PDF page 278 · book page 256 · b07

````text
10.2
Episodic n-step semi-gradient Sarsa is based on the forward Sarsa(λ) algorithm
of van Seijen (2016). The empirical results shown here are new to the second
edition of this text.
````

### PDF page 278 · book page 256 · b08

````text
10.3
The average-reward formulation has been described for dynamic programming
(e.g., Puterman, 1994) and from the point of view of reinforcement learning
(Mahadevan, 1996; Tadepalli and Ok, 1994; Bertsekas and Tsitsiklis, 1996;
````

### PDF page 278 · book page 256 · b09

````text
Tsitsiklis and Van Roy, 1999). The algorithm described here is the on-policy
analog of the “R-learning” algorithm introduced by Schwartz (1993). The name
R-learning was probably meant to be the alphabetic successor to Q-learning,
but we prefer to think of it as a reference to the learning of di↵erential or
relative values. The access-control queuing example was suggested by the work
````

### PDF page 278 · book page 256 · b10

````text
of Carlstr¨om and Nordstr¨om (1997).
````

### PDF page 278 · book page 256 · b11

````text
10.4
The recognition of the limitations of discounting as a formulation of the rein-
forcement learning problem with function approximation became apparent to
the authors shortly after the publication of the ﬁrst edition of this text. Singh,
Jaakkola, and Jordan (1994) may have been the ﬁrst to observe it in print.
````

### PDF page 278 · book page 256 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=278|View original page]]
