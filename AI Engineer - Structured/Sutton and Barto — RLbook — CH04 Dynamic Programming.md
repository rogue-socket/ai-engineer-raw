# Dynamic Programming

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=95|Original PDF pages 95–112]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Dynamic Programming

### PDF page 95 · book page 73 · b01

````text
Chapter 4
````

### PDF page 95 · book page 73 · b02

````text
Dynamic Programming
````

### PDF page 95 · book page 73 · b03

````text
The term dynamic programming (DP) refers to a collection of algorithms that can be
used to compute optimal policies given a perfect model of the environment as a Markov
decision process (MDP). Classical DP algorithms are of limited utility in reinforcement
learning both because of their assumption of a perfect model and because of their great
computational expense, but they are still important theoretically. DP provides an essential
foundation for the understanding of the methods presented in the rest of this book. In
fact, all of these methods can be viewed as attempts to achieve much the same e↵ect as
DP, only with less computation and without assuming a perfect model of the environment.
````

### PDF page 95 · book page 73 · b04

````text
Starting with this chapter, we usually assume that the environment is a ﬁnite MDP.
That is, we assume that its state, action, and reward sets, S, A, and R, are ﬁnite, and
that its dynamics are given by a set of probabilities p(s0, r|s, a), for all s 2 S, a 2 A(s),
r 2 R, and s0 2 S+ (S+ is S plus a terminal state if the problem is episodic). Although
DP ideas can be applied to problems with continuous state and action spaces, exact
solutions are possible only in special cases. A common way of obtaining approximate
solutions for tasks with continuous states and actions is to quantize the state and action
spaces and then apply ﬁnite-state DP methods. The methods we explore in Part II are
applicable to continuous problems and are a signiﬁcant extension of that approach.
````

### PDF page 95 · book page 73 · b05

````text
The key idea of DP, and of reinforcement learning generally, is the use of value functions
to organize and structure the search for good policies. In this chapter we show how DP
can be used to compute the value functions deﬁned in Chapter 3. As discussed there, we
can easily obtain optimal policies once we have found the optimal value functions, v⇤or
q⇤, which satisfy the Bellman optimality equations:
````

### PDF page 95 · book page 73 · b06

````text
v⇤(s) = max
````

### PDF page 95 · book page 73 · b07

````text
a
E[Rt+1 + γv⇤(St+1) | St =s, At =a]
````

### PDF page 95 · book page 73 · b08

````text
= max
````

### PDF page 95 · book page 73 · b09

````text
,
(4.1)
````

### PDF page 95 · book page 73 · b10

````text
a
````

### PDF page 95 · book page 73 · b11

````text
r + γv⇤(s0)
````

### PDF page 95 · book page 73 · b12

````text
p(s0, r|s, a)
````

### PDF page 95 · book page 73 · b13

````text
s0,r
````

### PDF page 95 · book page 73 · b14

````text
h
````

### PDF page 95 · book page 73 · b15

````text
i
````

### PDF page 95 · book page 73 · b16

````text
X
````

### PDF page 95 · book page 73 · b17

````text
or
````

### PDF page 95 · book page 73 · b18

````text
Rt+1 + γ max
````

### PDF page 95 · book page 73 · b19

````text
q⇤(s, a) = E
````

### PDF page 95 · book page 73 · b20

````text
a0 q⇤(St+1, a0)
````

### PDF page 95 · book page 73 · b21

````text
h
````

### PDF page 95 · book page 73 · b22

````text
=
````

### PDF page 95 · book page 73 · b23

````text
r + γ max
````

### PDF page 95 · book page 73 · b24

````text
,
(4.2)
````

### PDF page 95 · book page 73 · b25

````text
444 St =s, At =a
i
````

### PDF page 95 · book page 73 · b26

````text
a0 q⇤(s0, a0)
````

### PDF page 95 · book page 73 · b27

````text
p(s0, r|s, a)
````

### PDF page 95 · book page 73 · b28

````text
s0,r
````

### PDF page 95 · book page 73 · b29

````text
h
````

### PDF page 95 · book page 73 · b30

````text
i
````

### PDF page 95 · book page 73 · b31

````text
X
````

### PDF page 96 · book page 74 · b01

````text
74
Chapter 4: Dynamic Programming
````

### PDF page 96 · book page 74 · b02

````text
for all s 2 S, a 2 A(s), and s0 2 S+. As we shall see, DP algorithms are obtained by
turning Bellman equations such as these into assignments, that is, into update rules for
improving approximations of the desired value functions.
````

### PDF page 96 · book page 74 · b03

````text
4.1
Policy Evaluation (Prediction)
````

### PDF page 96 · book page 74 · b04

````text
First we consider how to compute the state-value function v⇡for an arbitrary policy ⇡.
This is called policy evaluation in the DP literature. We also refer to it as the prediction
problem. Recall from Chapter 3 that, for all s 2 S,
````

### PDF page 96 · book page 74 · b05

````text
v⇡(s) .= E⇡[Gt | St =s]
````

### PDF page 96 · book page 74 · b06

````text
= E⇡[Rt+1 + γGt+1 | St =s]
(from (3.9))
````

### PDF page 96 · book page 74 · b07

````text
= E⇡[Rt+1 + γv⇡(St+1) | St =s]
(4.3)
````

### PDF page 96 · book page 74 · b08

````text
=
````

### PDF page 96 · book page 74 · b09

````text
,
(4.4)
````

### PDF page 96 · book page 74 · b10

````text
r + γv⇡(s0)
````

### PDF page 96 · book page 74 · b11

````text
⇡(a|s)
````

### PDF page 96 · book page 74 · b12

````text
p(s0, r|s, a)
````

### PDF page 96 · book page 74 · b13

````text
a
````

### PDF page 96 · book page 74 · b14

````text
s0,r
````

### PDF page 96 · book page 74 · b15

````text
h
````

### PDF page 96 · book page 74 · b16

````text
i
````

### PDF page 96 · book page 74 · b17

````text
X
````

### PDF page 96 · book page 74 · b18

````text
X
````

### PDF page 96 · book page 74 · b19

````text
where ⇡(a|s) is the probability of taking action a in state s under policy ⇡, and the
expectations are subscripted by ⇡to indicate that they are conditional on ⇡being followed.
The existence and uniqueness of v⇡are guaranteed as long as either γ < 1 or eventual
termination is guaranteed from all states under the policy ⇡.
````

### PDF page 96 · book page 74 · b20

````text
If the environment’s dynamics are completely known, then (4.4) is a system of |S|
simultaneous linear equations in |S| unknowns (the v⇡(s), s 2 S). In principle, its solution
is a straightforward, if tedious, computation. For our purposes, iterative solution methods
are most suitable. Consider a sequence of approximate value functions v0, v1, v2, . . .,
each mapping S+ to R (the real numbers). The initial approximation, v0, is chosen
arbitrarily (except that the terminal state, if any, must be given value 0), and each
successive approximation is obtained by using the Bellman equation for v⇡(4.4) as an
update rule:
````

### PDF page 96 · book page 74 · b21

````text
vk+1(s)
.=
E⇡[Rt+1 + γvk(St+1) | St =s]
````

### PDF page 96 · book page 74 · b22

````text
=
````

### PDF page 96 · book page 74 · b23

````text
,
(4.5)
````

### PDF page 96 · book page 74 · b24

````text
r + γvk(s0)
````

### PDF page 96 · book page 74 · b25

````text
⇡(a|s)
````

### PDF page 96 · book page 74 · b26

````text
p(s0, r|s, a)
````

### PDF page 96 · book page 74 · b27

````text
a
````

### PDF page 96 · book page 74 · b28

````text
s0,r
````

### PDF page 96 · book page 74 · b29

````text
h
````

### PDF page 96 · book page 74 · b30

````text
i
````

### PDF page 96 · book page 74 · b31

````text
X
````

### PDF page 96 · book page 74 · b32

````text
X
````

### PDF page 96 · book page 74 · b33

````text
for all s 2 S. Clearly, vk = v⇡is a ﬁxed point for this update rule because the Bellman
equation for v⇡assures us of equality in this case. Indeed, the sequence {vk} can be
shown in general to converge to v⇡as k ! 1 under the same conditions that guarantee
the existence of v⇡. This algorithm is called iterative policy evaluation.
````

### PDF page 96 · book page 74 · b34

````text
To produce each successive approximation, vk+1 from vk, iterative policy evaluation
applies the same operation to each state s: it replaces the old value of s with a new value
obtained from the old values of the successor states of s, and the expected immediate
rewards, along all the one-step transitions possible under the policy being evaluated. We
call this kind of operation an expected update. Each iteration of iterative policy evaluation
updates the value of every state once to produce the new approximate value function
````

### PDF page 96 · book page 74 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=96|View original page]]

### PDF page 97 · book page 75 · b01

````text
4.1. Policy Evaluation (Prediction)
75
````

### PDF page 97 · book page 75 · b02

````text
vk+1. There are several di↵erent kinds of expected updates, depending on whether a
state (as here) or a state–action pair is being updated, and depending on the precise way
the estimated values of the successor states are combined. All the updates done in DP
algorithms are called expected updates because they are based on an expectation over all
possible next states rather than on a sample next state. The nature of an update can
be expressed in an equation, as above, or in a backup diagram like those introduced in
Chapter 3. For example, the backup diagram corresponding to the expected update used
in iterative policy evaluation is shown on page 59.
````

### PDF page 97 · book page 75 · b03

````text
To write a sequential computer program to implement iterative policy evaluation as
given by (4.5) you would have to use two arrays, one for the old values, vk(s), and one
for the new values, vk+1(s). With two arrays, the new values can be computed one by
one from the old values without the old values being changed. Alternatively, you could
use one array and update the values “in place,” that is, with each new value immediately
overwriting the old one. Then, depending on the order in which the states are updated,
sometimes new values are used instead of old ones on the right-hand side of (4.5). This
in-place algorithm also converges to v⇡; in fact, it usually converges faster than the
two-array version, as you might expect, because it uses new data as soon as they are
available. We think of the updates as being done in a sweep through the state space. For
the in-place algorithm, the order in which states have their values updated during the
sweep has a signiﬁcant inﬂuence on the rate of convergence. We usually have the in-place
version in mind when we think of DP algorithms.
````

### PDF page 97 · book page 75 · b04

````text
A complete in-place version of iterative policy evaluation is shown in pseudocode in
the box below. Note how it handles termination. Formally, iterative policy evaluation
converges only in the limit, but in practice it must be halted short of this. The pseudocode
tests the quantity maxs2S |vk+1(s)−vk(s)| after each sweep and stops when it is suﬃciently
small.
````

### PDF page 97 · book page 75 · b05

````text
Iterative Policy Evaluation, for estimating V ⇡v⇡
````

### PDF page 97 · book page 75 · b06

````text
Input ⇡, the policy to be evaluated
Algorithm parameter: a small threshold ✓> 0 determining accuracy of estimation
Initialize V (s) arbitrarily, for s 2 S, and V (terminal) to 0
````

### PDF page 97 · book page 75 · b07

````text
Loop:
````

### PDF page 97 · book page 75 · b08

````text
∆ 0
Loop for each s 2 S:
````

### PDF page 97 · book page 75 · b09

````text
r + γV (s0)
````

### PDF page 97 · book page 75 · b10

````text
s0,r p(s0, r|s, a)
````

### PDF page 97 · book page 75 · b11

````text
⇥
````

### PDF page 97 · book page 75 · b12

````text
⇤
````

### PDF page 97 · book page 75 · b13

````text
v V (s)
V (s) P
````

### PDF page 97 · book page 75 · b14

````text
∆ max(∆, |v −V (s)|)
until ∆< ✓
````

### PDF page 97 · book page 75 · b15

````text
a ⇡(a|s) P
````

### PDF page 97 · book page 75 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=97|View original page]]

### PDF page 98 · book page 76 · b01

````text
76
Chapter 4: Dynamic Programming
````

### PDF page 98 · book page 76 · b02

````text
Example 4.1 Consider the 4⇥4 gridworld shown below.
````

### PDF page 98 · book page 76 · b03

````text
1
2
3
````

### PDF page 98 · book page 76 · b04

````text
4
5
6
7
````

### PDF page 98 · book page 76 · b05

````text
Rt = −1
````

### PDF page 98 · book page 76 · b06

````text
r  =  !1
on all transitions
````

### PDF page 98 · book page 76 · b07

````text
8
9
10
11
````

### PDF page 98 · book page 76 · b08

````text
actions
````

### PDF page 98 · book page 76 · b09

````text
12
13
14
````

### PDF page 98 · book page 76 · b10

````text
The nonterminal states are S = {1, 2, . . . , 14}. There are four actions possible in each
state, A = {up, down, right, left}, which deterministically cause the corresponding
state transitions, except that actions that would take the agent o↵the grid in fact leave
the state unchanged. Thus, for instance, p(6, −1|5, right) = 1, p(7, −1|7, right) = 1,
and p(10, r|5, right) = 0 for all r 2 R. This is an undiscounted, episodic task. The
reward is −1 on all transitions until the terminal state is reached. The terminal state is
shaded in the ﬁgure (although it is shown in two places, it is formally one state). The
expected reward function is thus r(s, a, s0) = −1 for all states s, s0 and actions a. Suppose
the agent follows the equiprobable random policy (all actions equally likely). The left side
of Figure 4.1 shows the sequence of value functions {vk} computed by iterative policy
evaluation. The ﬁnal estimate is in fact v⇡, which in this case gives for each state the
negation of the expected number of steps from that state until termination.
````

### PDF page 98 · book page 76 · b11

````text
Exercise 4.1 In Example 4.1, if ⇡is the equiprobable random policy, what is q⇡(11, down)?
What is q⇡(7, down)?
⇤
````

### PDF page 98 · book page 76 · b12

````text
Exercise 4.2 In Example 4.1, suppose a new state 15 is added to the gridworld just below
````

### PDF page 98 · book page 76 · b13

````text
state 13, and its actions, left, up, right, and down, take the agent to states 12, 13, 14,
and 15, respectively. Assume that the transitions from the original states are unchanged.
What, then, is v⇡(15) for the equiprobable random policy? Now suppose the dynamics of
````

### PDF page 98 · book page 76 · b14

````text
state 13 are also changed, such that action down from state 13 takes the agent to the new
state 15. What is v⇡(15) for the equiprobable random policy in this case?
⇤
````

### PDF page 98 · book page 76 · b15

````text
Exercise 4.3 What are the equations analogous to (4.3), (4.4), and (4.5), but for action-
value functions instead of state-value functions?
⇤
````

### PDF page 98 · book page 76 · b16

````text
4.2
Policy Improvement
````

### PDF page 98 · book page 76 · b17

````text
Our reason for computing the value function for a policy is to help ﬁnd better policies.
Suppose we have determined the value function v⇡for an arbitrary deterministic policy
⇡. For some state s we would like to know whether or not we should change the policy
to deterministically choose an action a 6= ⇡(s). We know how good it is to follow the
current policy from s—that is v⇡(s)—but would it be better or worse to change to the
new policy? One way to answer this question is to consider selecting a in s and thereafter
````

### PDF page 98 · book page 76 · visual evidence

Page inventory records 0 embedded image placements and 11 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=98|View original page]]

### PDF page 99 · book page 77 · b01

````text
4.2. Policy Improvement
77
````

### PDF page 99 · book page 77 · b02

````text
Greedy Policy
````

### PDF page 99 · book page 77 · b03

````text
vk
      for the
random policy
````

### PDF page 99 · book page 77 · b04

````text
Vk  for the
Random Policy
````

### PDF page 99 · book page 77 · b05

````text
vk
greedy policy
    w.r.t. vk
````

### PDF page 99 · book page 77 · b06

````text
w.r.t. Vk
````

### PDF page 99 · book page 77 · b07

````text
 0.0
````

### PDF page 99 · book page 77 · b08

````text
 0.0 0.0 0.0
````

### PDF page 99 · book page 77 · b09

````text
 0.0 0.0 0.0 0.0
````

### PDF page 99 · book page 77 · b10

````text
k = 0
````

### PDF page 99 · book page 77 · b11

````text
random 
policy
````

### PDF page 99 · book page 77 · b12

````text
 0.0 0.0 0.0 0.0
````

### PDF page 99 · book page 77 · b13

````text
 0.0
````

### PDF page 99 · book page 77 · b14

````text
 0.0 0.0 0.0
````

### PDF page 99 · book page 77 · b15

````text
-1.0 -1.0 -1.0
````

### PDF page 99 · book page 77 · b16

````text
 0.0
````

### PDF page 99 · book page 77 · b17

````text
-1.0 -1.0 -1.0 -1.0
````

### PDF page 99 · book page 77 · b18

````text
k = 1
````

### PDF page 99 · book page 77 · b19

````text
-1.0 -1.0 -1.0 -1.0
````

### PDF page 99 · book page 77 · b20

````text
-1.0 -1.0 -1.0
````

### PDF page 99 · book page 77 · b21

````text
 0.0
````

### PDF page 99 · book page 77 · b22

````text
-1.7 -2.0 -2.0
````

### PDF page 99 · book page 77 · b23

````text
 0.0
````

### PDF page 99 · book page 77 · b24

````text
-1.7 -2.0 -2.0 -2.0
````

### PDF page 99 · book page 77 · b25

````text
k = 2
````

### PDF page 99 · book page 77 · b26

````text
-2.0 -2.0 -2.0 -1.7
````

### PDF page 99 · book page 77 · b27

````text
-2.0 -2.0 -1.7
````

### PDF page 99 · book page 77 · b28

````text
 0.0
````

### PDF page 99 · book page 77 · b29

````text
-2.4 -2.9 -3.0
````

### PDF page 99 · book page 77 · b30

````text
 0.0
````

### PDF page 99 · book page 77 · b31

````text
-2.4 -2.9 -3.0 -2.9
````

### PDF page 99 · book page 77 · b32

````text
k = 3
````

### PDF page 99 · book page 77 · b33

````text
-2.9 -3.0 -2.9 -2.4
````

### PDF page 99 · book page 77 · b34

````text
-3.0 -2.9 -2.4
````

### PDF page 99 · book page 77 · b35

````text
 0.0
````

### PDF page 99 · book page 77 · b36

````text
-6.1 -8.4 -9.0
````

### PDF page 99 · book page 77 · b37

````text
 0.0
````

### PDF page 99 · book page 77 · b38

````text
-6.1 -7.7 -8.4 -8.4
````

### PDF page 99 · book page 77 · b39

````text
k = 10
````

### PDF page 99 · book page 77 · b40

````text
optimal 
policy
````

### PDF page 99 · book page 77 · b41

````text
-8.4 -8.4 -7.7 -6.1
````

### PDF page 99 · book page 77 · b42

````text
-9.0 -8.4 -6.1
````

### PDF page 99 · book page 77 · b43

````text
 0.0
````

### PDF page 99 · book page 77 · b44

````text
-14. -20. -22.
````

### PDF page 99 · book page 77 · b45

````text
 0.0
````

### PDF page 99 · book page 77 · b46

````text
-14. -18. -20. -20.
````

### PDF page 99 · book page 77 · b47

````text
k = !
````

### PDF page 99 · book page 77 · b48

````text
-20. -20. -18. -14.
````

### PDF page 99 · book page 77 · b49

````text
-22. -20. -14.
````

### PDF page 99 · book page 77 · b50

````text
 0.0
````

### PDF page 99 · book page 77 · b51

````text
Figure 4.1: Convergence of iterative policy evaluation on a small gridworld. The left column is
the sequence of approximations of the state-value function for the random policy (all actions
equally likely). The right column is the sequence of greedy policies corresponding to the value
function estimates (arrows are shown for all actions achieving the maximum, and the numbers
shown are rounded to two signiﬁcant digits). The last policy is guaranteed only to be an
improvement over the random policy, but in this case it, and all policies after the third iteration,
are optimal.
````

### PDF page 99 · book page 77 · visual evidence

Page inventory records 0 embedded image placements and 39 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=99|View original page]]

### PDF page 100 · book page 78 · b01

````text
78
Chapter 4: Dynamic Programming
````

### PDF page 100 · book page 78 · b02

````text
following the existing policy, ⇡. The value of this way of behaving is
````

### PDF page 100 · book page 78 · b03

````text
q⇡(s, a)
.=
E[Rt+1 + γv⇡(St+1) | St =s, At =a]
(4.6)
````

### PDF page 100 · book page 78 · b04

````text
=
````

### PDF page 100 · book page 78 · b05

````text
.
````

### PDF page 100 · book page 78 · b06

````text
r + γv⇡(s0)
````

### PDF page 100 · book page 78 · b07

````text
p(s0, r|s, a)
````

### PDF page 100 · book page 78 · b08

````text
s0,r
````

### PDF page 100 · book page 78 · b09

````text
h
````

### PDF page 100 · book page 78 · b10

````text
i
````

### PDF page 100 · book page 78 · b11

````text
X
````

### PDF page 100 · book page 78 · b12

````text
The key criterion is whether this is greater than or less than v⇡(s). If it is greater—that
is, if it is better to select a once in s and thereafter follow ⇡than it would be to follow
⇡all the time—then one would expect it to be better still to select a every time s is
encountered, and that the new policy would in fact be a better one overall.
````

### PDF page 100 · book page 78 · b13

````text
That this is true is a special case of a general result called the policy improvement
theorem. Let ⇡and ⇡0 be any pair of deterministic policies such that, for all s 2 S,
````

### PDF page 100 · book page 78 · b14

````text
q⇡(s, ⇡0(s)) ≥v⇡(s).
(4.7)
````

### PDF page 100 · book page 78 · b15

````text
Then the policy ⇡0 must be as good as, or better than, ⇡. That is, it must obtain greater
or equal expected return from all states s 2 S:
````

### PDF page 100 · book page 78 · b16

````text
v⇡0(s) ≥v⇡(s).
(4.8)
````

### PDF page 100 · book page 78 · b17

````text
Moreover, if there is strict inequality of (4.7) at any state, then there must be strict
inequality of (4.8) at that state.
````

### PDF page 100 · book page 78 · b18

````text
The policy improvement theorem applies to the two policies that we considered at the
beginning of this section: an original deterministic policy, ⇡, and a changed policy, ⇡0,
that is identical to ⇡except that ⇡0(s) = a 6= ⇡(s). For states other than s, (4.7) holds
because the two sides are equal. Thus, if q⇡(s, a) > v⇡(s), then the changed policy is
indeed better than ⇡.
````

### PDF page 100 · book page 78 · b19

````text
The idea behind the proof of the policy improvement theorem is easy to understand.
Starting from (4.7), we keep expanding the q⇡side with (4.6) and reapplying (4.7) until
we get v⇡0(s):
````

### PDF page 100 · book page 78 · b20

````text
v⇡(s) q⇡(s, ⇡0(s))
````

### PDF page 100 · book page 78 · b21

````text
= E[Rt+1 + γv⇡(St+1) | St =s, At =⇡0(s)]
(by (4.6))
````

### PDF page 100 · book page 78 · b22

````text
= E⇡0[Rt+1 + γv⇡(St+1) | St =s]
````

### PDF page 100 · book page 78 · b23

````text
E⇡0[Rt+1 + γq⇡(St+1, ⇡0(St+1)) | St =s]
(by (4.7))
````

### PDF page 100 · book page 78 · b24

````text
= E⇡0[Rt+1 + γE[Rt+2 + γv⇡(St+2)|St+1, At+1 =⇡0(St+1)] | St =s]
````

### PDF page 100 · book page 78 · b25

````text
Rt+1 + γRt+2 + γ2v⇡(St+2)
````

### PDF page 100 · book page 78 · b26

````text
Rt+1 + γRt+2 + γ2Rt+3 + γ3v⇡(St+3)
````

### PDF page 100 · book page 78 · b27

````text
= E⇡0⇥
````

### PDF page 100 · book page 78 · b28

````text
44 St =s
⇤
````

### PDF page 100 · book page 78 · b29

````text
E⇡0⇥
````

### PDF page 100 · book page 78 · b30

````text
...
````

### PDF page 100 · book page 78 · b31

````text
44 St =s
⇤
````

### PDF page 100 · book page 78 · b32

````text
Rt+1 + γRt+2 + γ2Rt+3 + γ3Rt+4 + · · ·
````

### PDF page 100 · book page 78 · b33

````text
= v⇡0(s).
````

### PDF page 100 · book page 78 · b34

````text
E⇡0⇥
````

### PDF page 100 · book page 78 · b35

````text
44 St =s
⇤
````

### PDF page 100 · book page 78 · b36

````text
So far we have seen how, given a policy and its value function, we can easily evaluate
a change in the policy at a single state. It is a natural extension to consider changes at
````

### PDF page 100 · book page 78 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=100|View original page]]

### PDF page 101 · book page 79 · b01

````text
4.2. Policy Improvement
79
````

### PDF page 101 · book page 79 · b02

````text
all states, selecting at each state the action that appears best according to q⇡(s, a). In
````

### PDF page 101 · book page 79 · b03

````text
other words, to consider the new greedy policy, ⇡0, given by
````

### PDF page 101 · book page 79 · b04

````text
⇡0(s)
.=
argmax
````

### PDF page 101 · book page 79 · b05

````text
a
q⇡(s, a)
````

### PDF page 101 · book page 79 · b06

````text
=
argmax
````

### PDF page 101 · book page 79 · b07

````text
a
E[Rt+1 + γv⇡(St+1) | St =s, At =a]
(4.9)
````

### PDF page 101 · book page 79 · b08

````text
=
argmax
````

### PDF page 101 · book page 79 · b09

````text
,
````

### PDF page 101 · book page 79 · b10

````text
r + γv⇡(s0)
````

### PDF page 101 · book page 79 · b11

````text
p(s0, r|s, a)
````

### PDF page 101 · book page 79 · b12

````text
a
````

### PDF page 101 · book page 79 · b13

````text
s0,r
````

### PDF page 101 · book page 79 · b14

````text
h
````

### PDF page 101 · book page 79 · b15

````text
i
````

### PDF page 101 · book page 79 · b16

````text
X
````

### PDF page 101 · book page 79 · b17

````text
where argmaxa denotes the value of a at which the expression that follows is maximized
(with ties broken arbitrarily). The greedy policy takes the action that looks best in the
````

### PDF page 101 · book page 79 · b18

````text
short term—after one step of lookahead—according to v⇡. By construction, the greedy
policy meets the conditions of the policy improvement theorem (4.7), so we know that it
is as good as, or better than, the original policy. The process of making a new policy that
improves on an original policy, by making it greedy with respect to the value function of
the original policy, is called policy improvement.
````

### PDF page 101 · book page 79 · b19

````text
Suppose the new greedy policy, ⇡0, is as good as, but not better than, the old policy ⇡.
Then v⇡= v⇡0, and from (4.9) it follows that for all s 2 S:
````

### PDF page 101 · book page 79 · b20

````text
v⇡0(s)
=
max
````

### PDF page 101 · book page 79 · b21

````text
a
E[Rt+1 + γv⇡0(St+1) | St =s, At =a]
````

### PDF page 101 · book page 79 · b22

````text
=
max
````

### PDF page 101 · book page 79 · b23

````text
.
````

### PDF page 101 · book page 79 · b24

````text
r + γv⇡0(s0)
````

### PDF page 101 · book page 79 · b25

````text
a
````

### PDF page 101 · book page 79 · b26

````text
p(s0, r|s, a)
````

### PDF page 101 · book page 79 · b27

````text
s0,r
````

### PDF page 101 · book page 79 · b28

````text
h
````

### PDF page 101 · book page 79 · b29

````text
i
````

### PDF page 101 · book page 79 · b30

````text
X
````

### PDF page 101 · book page 79 · b31

````text
But this is the same as the Bellman optimality equation (4.1), and therefore, v⇡0 must be
v⇤, and both ⇡and ⇡0 must be optimal policies. Policy improvement thus must give us a
strictly better policy except when the original policy is already optimal.
````

### PDF page 101 · book page 79 · b32

````text
So far in this section we have considered the special case of deterministic policies.
In the general case, a stochastic policy ⇡speciﬁes probabilities, ⇡(a|s), for taking each
action, a, in each state, s. We will not go through the details, but in fact all the ideas of
this section extend easily to stochastic policies. In particular, the policy improvement
theorem carries through as stated for the stochastic case. In addition, if there are ties in
policy improvement steps such as (4.9)—that is, if there are several actions at which the
maximum is achieved—then in the stochastic case we need not select a single action from
among them. Instead, each maximizing action can be given a portion of the probability
of being selected in the new greedy policy. Any apportioning scheme is allowed as long
as all submaximal actions are given zero probability.
````

### PDF page 101 · book page 79 · b33

````text
The last row of Figure 4.1 shows an example of policy improvement for stochastic
policies. Here the original policy, ⇡, is the equiprobable random policy, and the new
policy, ⇡0, is greedy with respect to v⇡. The value function v⇡is shown in the bottom-left
diagram and the set of possible ⇡0 is shown in the bottom-right diagram. The states
with multiple arrows in the ⇡0 diagram are those in which several actions achieve the
maximum in (4.9); any apportionment of probability among these actions is permitted.
For any such policy, its state values v⇡0(s) can be seen by inspection to be either −1, −2,
or −3, for all states s 2 S, whereas v⇡(s) is at most −14. Thus, v⇡0(s) ≥v⇡(s), for all
````

### PDF page 101 · book page 79 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=101|View original page]]

### PDF page 102 · book page 80 · b01

````text
80
Chapter 4: Dynamic Programming
````

### PDF page 102 · book page 80 · b02

````text
s 2 S, illustrating policy improvement. Although in this case the new policy ⇡0 happens
to be optimal, in general only an improvement is guaranteed.
````

### PDF page 102 · book page 80 · b03

````text
4.3
Policy Iteration
````

### PDF page 102 · book page 80 · b04

````text
Once a policy, ⇡, has been improved using v⇡to yield a better policy, ⇡0, we can then
compute v⇡0 and improve it again to yield an even better ⇡00. We can thus obtain a
sequence of monotonically improving policies and value functions:
````

### PDF page 102 · book page 80 · b05

````text
⇡0
````

### PDF page 102 · book page 80 · b06

````text
E
−! v⇡0
````

### PDF page 102 · book page 80 · b07

````text
I
−! ⇡1
````

### PDF page 102 · book page 80 · b08

````text
E
−! v⇡1
````

### PDF page 102 · book page 80 · b09

````text
I
−! ⇡2
````

### PDF page 102 · book page 80 · b10

````text
E
−! · · ·
````

### PDF page 102 · book page 80 · b11

````text
I
−! ⇡⇤
````

### PDF page 102 · book page 80 · b12

````text
E
−! v⇤,
````

### PDF page 102 · book page 80 · b13

````text
where
````

### PDF page 102 · book page 80 · b14

````text
E
−! denotes a policy evaluation and
````

### PDF page 102 · book page 80 · b15

````text
I
−! denotes a policy improvement. Each
policy is guaranteed to be a strict improvement over the previous one (unless it is already
optimal). Because a ﬁnite MDP has only a ﬁnite number of deterministic policies, this
process must converge to an optimal policy and the optimal value function in a ﬁnite
number of iterations.
````

### PDF page 102 · book page 80 · b16

````text
This way of ﬁnding an optimal policy is called policy iteration. A complete algorithm is
given in the box below. Note that each policy evaluation, itself an iterative computation,
is started with the value function for the previous policy. This typically results in a great
increase in the speed of convergence of policy evaluation (presumably because the value
function changes little from one policy to the next).
````

### PDF page 102 · book page 80 · b17

````text
Policy Iteration (using iterative policy evaluation) for estimating ⇡⇡⇡⇤
````

### PDF page 102 · book page 80 · b18

````text
1. Initialization
V (s) 2 R and ⇡(s) 2 A(s) arbitrarily for all s 2 S; V (terminal) .= 0
````

### PDF page 102 · book page 80 · b19

````text
2. Policy Evaluation
Loop:
````

### PDF page 102 · book page 80 · b20

````text
∆ 0
Loop for each s 2 S:
````

### PDF page 102 · book page 80 · b21

````text
r + γV (s0)
````

### PDF page 102 · book page 80 · b22

````text
s0,r p(s0, r|s, ⇡(s))
````

### PDF page 102 · book page 80 · b23

````text
⇥
````

### PDF page 102 · book page 80 · b24

````text
⇤
````

### PDF page 102 · book page 80 · b25

````text
v V (s)
V (s) P
````

### PDF page 102 · book page 80 · b26

````text
∆ max(∆, |v −V (s)|)
until ∆< ✓(a small positive number determining the accuracy of estimation)
````

### PDF page 102 · book page 80 · b27

````text
3. Policy Improvement
policy-stable true
For each s 2 S:
````

### PDF page 102 · book page 80 · b28

````text
r + γV (s0)
````

### PDF page 102 · book page 80 · b29

````text
old-action ⇡(s)
⇡(s) argmaxa
````

### PDF page 102 · book page 80 · b30

````text
s0,r p(s0, r|s, a)
````

### PDF page 102 · book page 80 · b31

````text
⇥
````

### PDF page 102 · book page 80 · b32

````text
⇤
````

### PDF page 102 · book page 80 · b33

````text
P
````

### PDF page 102 · book page 80 · b34

````text
If old-action 6= ⇡(s), then policy-stable false
If policy-stable, then stop and return V ⇡v⇤and ⇡⇡⇡⇤; else go to 2
````

### PDF page 102 · book page 80 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=102|View original page]]

### PDF page 103 · book page 81 · b01

````text
4.3. Policy Iteration
81
````

### PDF page 103 · book page 81 · b02

````text
Example 4.2: Jack’s Car Rental
Jack manages two locations for a nationwide car
rental company. Each day, some number of customers arrive at each location to rent cars.
If Jack has a car available, he rents it out and is credited $10 by the national company.
If he is out of cars at that location, then the business is lost. Cars become available for
renting the day after they are returned. To help ensure that cars are available where
they are needed, Jack can move them between the two locations overnight, at a cost of
$2 per car moved. We assume that the number of cars requested and returned at each
location are Poisson random variables, meaning that the probability that the number is
n is λn
````

### PDF page 103 · book page 81 · b03

````text
n! e−λ, where λ is the expected number. Suppose λ is 3 and 4 for rental requests at
the ﬁrst and second locations and 3 and 2 for returns. To simplify the problem slightly,
we assume that there can be no more than 20 cars at each location (any additional cars
are returned to the nationwide company, and thus disappear from the problem) and a
maximum of ﬁve cars can be moved from one location to the other in one night. We take
the discount rate to be γ = 0.9 and formulate this as a continuing ﬁnite MDP, where
the time steps are days, the state is the number of cars at each location at the end of
the day, and the actions are the net numbers of cars moved between the two locations
overnight. Figure 4.2 shows the sequence of policies found by policy iteration starting
from the policy that never moves any cars.
````

### PDF page 103 · book page 81 · b04

````text
1
0
2
````

### PDF page 103 · book page 81 · b05

````text
⇡0
⇡1
⇡2
````

### PDF page 103 · book page 81 · b06

````text
5
````

### PDF page 103 · book page 81 · b07

````text
5
````

### PDF page 103 · book page 81 · b08

````text
1
2
3
4
````

### PDF page 103 · book page 81 · b09

````text
4 3 2
````

### PDF page 103 · book page 81 · b10

````text
0
````

### PDF page 103 · book page 81 · b11

````text
0
````

### PDF page 103 · book page 81 · b12

````text
1
````

### PDF page 103 · book page 81 · b13

````text
4 3 2
````

### PDF page 103 · book page 81 · b14

````text
1
````

### PDF page 103 · book page 81 · b15

````text
0
````

### PDF page 103 · book page 81 · b16

````text
1
````

### PDF page 103 · book page 81 · b17

````text
1
````

### PDF page 103 · book page 81 · b18

````text
2
````

### PDF page 103 · book page 81 · b19

````text
3
````

### PDF page 103 · book page 81 · b20

````text
23 4
````

### PDF page 103 · book page 81 · b21

````text
-4
````

### PDF page 103 · book page 81 · b22

````text
⇡3
⇡4
````

### PDF page 103 · book page 81 · b23

````text
3
````

### PDF page 103 · book page 81 · b24

````text
4
````

### PDF page 103 · book page 81 · b25

````text
4V
````

### PDF page 103 · book page 81 · b26

````text
v⇡4
````

### PDF page 103 · book page 81 · b27

````text
5
````

### PDF page 103 · book page 81 · b28

````text
2
````

### PDF page 103 · book page 81 · b29

````text
1
3
4
5
````

### PDF page 103 · book page 81 · b30

````text
1
2
3
4
````

### PDF page 103 · book page 81 · b31

````text
612
````

### PDF page 103 · book page 81 · b32

````text
0
````

### PDF page 103 · book page 81 · b33

````text
0
````

### PDF page 103 · book page 81 · b34

````text
420
````

### PDF page 103 · book page 81 · b35

````text
#Cars at first location
````

### PDF page 103 · book page 81 · b36

````text
1
````

### PDF page 103 · book page 81 · b37

````text
1
````

### PDF page 103 · book page 81 · b38

````text
0
20
````

### PDF page 103 · book page 81 · b39

````text
4
3
2
````

### PDF page 103 · book page 81 · b40

````text
3
4
2
````

### PDF page 103 · book page 81 · b41

````text
20
````

### PDF page 103 · book page 81 · b42

````text
0
20
#Cars at first location
````

### PDF page 103 · book page 81 · b43

````text
#Cars at second location
0
````

### PDF page 103 · book page 81 · b44

````text
20
0
````

### PDF page 103 · book page 81 · b45

````text
#Cars at second location
````

### PDF page 103 · book page 81 · b46

````text
Figure 4.2: The sequence of policies found by policy iteration on Jack’s car rental problem,
and the ﬁnal state-value function. The ﬁrst ﬁve diagrams show, for each number of cars at
each location at the end of the day, the number of cars to be moved from the ﬁrst location to
the second (negative numbers indicate transfers from the second location to the ﬁrst). Each
successive policy is a strict improvement over the previous policy, and the last policy is optimal.
````

### PDF page 103 · book page 81 · visual evidence

Page inventory records 0 embedded image placements and 46 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=103|View original page]]

### PDF page 104 · book page 82 · b01

````text
82
Chapter 4: Dynamic Programming
````

### PDF page 104 · book page 82 · b02

````text
Policy iteration often converges in surprisingly few iterations, as illustrated in the
example of Jack’s car rental and in the example in Figure 4.1. The bottom-left diagram of
Figure 4.1 shows the value function for the equiprobable random policy, and the bottom-
right diagram shows a greedy policy for this value function. The policy improvement
theorem assures us that these policies are better than the original random policy. In this
case, however, these policies are not just better, but optimal, proceeding to the terminal
states in the minimum number of steps. In this example, policy iteration would ﬁnd the
optimal policy after just one iteration.
````

### PDF page 104 · book page 82 · b03

````text
Exercise 4.4 The policy iteration algorithm on page 80 has a subtle bug in that it may
````

### PDF page 104 · book page 82 · b04

````text
never terminate if the policy continually switches between two or more policies that are
equally good. This is okay for pedagogy, but not for actual use. Modify the pseudocode
so that convergence is guaranteed.
⇤
````

### PDF page 104 · book page 82 · b05

````text
Exercise 4.5 How would policy iteration be deﬁned for action values? Give a complete
````

### PDF page 104 · book page 82 · b06

````text
algorithm for computing q⇤, analogous to that on page 80 for computing v⇤. Please pay
special attention to this exercise, because the ideas involved will be used throughout the
rest of the book.
⇤
````

### PDF page 104 · book page 82 · b07

````text
Exercise 4.6
Suppose you are restricted to considering only policies that are "-soft,
meaning that the probability of selecting each action in each state, s, is at least "/|A(s)|.
Describe qualitatively the changes that would be required in each of the steps 3, 2, and 1,
in that order, of the policy iteration algorithm for v⇤on page 80.
⇤
````

### PDF page 104 · book page 82 · b08

````text
Exercise 4.7 (programming) Write a program for policy iteration and re-solve Jack’s car
````

### PDF page 104 · book page 82 · b09

````text
rental problem with the following changes. One of Jack’s employees at the ﬁrst location
rides a bus home each night and lives near the second location. She is happy to shuttle
one car to the second location for free. Each additional car still costs $2, as do all cars
moved in the other direction. In addition, Jack has limited parking space at each location.
If more than 10 cars are kept overnight at a location (after any moving of cars), then an
additional cost of $4 must be incurred to use a second parking lot (independent of how
many cars are kept there). These sorts of nonlinearities and arbitrary dynamics often
occur in real problems and cannot easily be handled by optimization methods other than
dynamic programming. To check your program, ﬁrst replicate the results given for the
original problem.
⇤
````

### PDF page 104 · book page 82 · b10

````text
4.4
Value Iteration
````

### PDF page 104 · book page 82 · b11

````text
One drawback to policy iteration is that each of its iterations involves policy evaluation,
which may itself be a protracted iterative computation requiring multiple sweeps through
the state set. If policy evaluation is done iteratively, then convergence exactly to v⇡
occurs only in the limit. Must we wait for exact convergence, or can we stop short of
that? The example in Figure 4.1 certainly suggests that it may be possible to truncate
policy evaluation. In that example, policy evaluation iterations beyond the ﬁrst three
have no e↵ect on the corresponding greedy policy.
````

### PDF page 104 · book page 82 · b12

````text
In fact, the policy evaluation step of policy iteration can be truncated in several ways
without losing the convergence guarantees of policy iteration. One important special
````

### PDF page 104 · book page 82 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=104|View original page]]

### PDF page 105 · book page 83 · b01

````text
4.4. Value Iteration
83
````

### PDF page 105 · book page 83 · b02

````text
case is when policy evaluation is stopped after just one sweep (one update of each state).
This algorithm is called value iteration. It can be written as a particularly simple update
operation that combines the policy improvement and truncated policy evaluation steps:
````

### PDF page 105 · book page 83 · b03

````text
vk+1(s)
.=
max
````

### PDF page 105 · book page 83 · b04

````text
a
E[Rt+1 + γvk(St+1) | St =s, At =a]
````

### PDF page 105 · book page 83 · b05

````text
=
max
````

### PDF page 105 · book page 83 · b06

````text
,
(4.10)
````

### PDF page 105 · book page 83 · b07

````text
r + γvk(s0)
````

### PDF page 105 · book page 83 · b08

````text
a
````

### PDF page 105 · book page 83 · b09

````text
p(s0, r|s, a)
````

### PDF page 105 · book page 83 · b10

````text
s0,r
````

### PDF page 105 · book page 83 · b11

````text
h
````

### PDF page 105 · book page 83 · b12

````text
i
````

### PDF page 105 · book page 83 · b13

````text
X
````

### PDF page 105 · book page 83 · b14

````text
for all s 2 S. For arbitrary v0, the sequence {vk} can be shown to converge to v⇤under
the same conditions that guarantee the existence of v⇤.
````

### PDF page 105 · book page 83 · b15

````text
Another way of understanding value iteration is by reference to the Bellman optimality
equation (4.1). Note that value iteration is obtained simply by turning the Bellman
optimality equation into an update rule. Also note how the value iteration update is
identical to the policy evaluation update (4.5) except that it requires the maximum to be
taken over all actions. Another way of seeing this close relationship is to compare the
backup diagrams for these algorithms on page 59 (policy evaluation) and on the left of
Figure 3.4 (value iteration). These two are the natural backup operations for computing
v⇡and v⇤.
````

### PDF page 105 · book page 83 · b16

````text
Finally, let us consider how value iteration terminates. Like policy evaluation, value
iteration formally requires an inﬁnite number of iterations to converge exactly to v⇤. In
practice, we stop once the value function changes by only a small amount in a sweep.
The box below shows a complete algorithm with this kind of termination condition.
````

### PDF page 105 · book page 83 · b17

````text
Value Iteration, for estimating ⇡⇡⇡⇤
````

### PDF page 105 · book page 83 · b18

````text
Algorithm parameter: a small threshold ✓> 0 determining accuracy of estimation
Initialize V (s), for all s 2 S+, arbitrarily except that V (terminal) = 0
````

### PDF page 105 · book page 83 · b19

````text
r + γV (s0)
````

### PDF page 105 · book page 83 · b20

````text
Loop:
|
∆ 0
|
Loop for each s 2 S:
|
v V (s)
|
V (s) maxa
````

### PDF page 105 · book page 83 · b21

````text
s0,r p(s0, r|s, a)
````

### PDF page 105 · book page 83 · b22

````text
⇥
````

### PDF page 105 · book page 83 · b23

````text
⇤
````

### PDF page 105 · book page 83 · b24

````text
P
````

### PDF page 105 · book page 83 · b25

````text
|
∆ max(∆, |v −V (s)|)
until ∆< ✓
````

### PDF page 105 · book page 83 · b26

````text
Output a deterministic policy, ⇡⇡⇡⇤, such that
````

### PDF page 105 · book page 83 · b27

````text
r + γV (s0)
````

### PDF page 105 · book page 83 · b28

````text
⇡(s) = argmaxa
````

### PDF page 105 · book page 83 · b29

````text
s0,r p(s0, r|s, a)
````

### PDF page 105 · book page 83 · b30

````text
⇥
````

### PDF page 105 · book page 83 · b31

````text
⇤
````

### PDF page 105 · book page 83 · b32

````text
P
````

### PDF page 105 · book page 83 · b33

````text
Value iteration e↵ectively combines, in each of its sweeps, one sweep of policy evaluation
and one sweep of policy improvement. Faster convergence is often achieved by interposing
multiple policy evaluation sweeps between each policy improvement sweep. In general,
the entire class of truncated policy iteration algorithms can be thought of as sequences
of sweeps, some of which use policy evaluation updates and some of which use value
iteration updates. Because the max operation in (4.10) is the only di↵erence between
````

### PDF page 105 · book page 83 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=105|View original page]]

### PDF page 106 · book page 84 · b01

````text
84
Chapter 4: Dynamic Programming
````

### PDF page 106 · book page 84 · b02

````text
these updates, this just means that the max operation is added to some sweeps of policy
evaluation. All of these algorithms converge to an optimal policy for discounted ﬁnite
MDPs.
````

### PDF page 106 · book page 84 · b03

````text
Example 4.3: Gambler’s Problem A gambler has the opportunity to make bets on the
outcomes of a sequence of coin ﬂips. If the coin comes up heads, he wins as many dollars as
he has staked on that ﬂip; if it is tails, he loses his stake. The game ends when the gambler
wins by reaching his goal of $100, or loses by running out of money. On each ﬂip, the gam-
bler must decide what portion of his capital to stake, in integer numbers of dollars. This
problem can be formulated as an undiscounted, episodic, ﬁnite MDP. The state is the gam-
bler’s capital, s 2 {1, 2, . . . , 99} and the actions are stakes, a 2 {0, 1, . . . , min(s, 100 −s)}.
````

### PDF page 106 · book page 84 · b04

````text
1
````

### PDF page 106 · book page 84 · b05

````text
Final value
````

### PDF page 106 · book page 84 · b06

````text
0.8
````

### PDF page 106 · book page 84 · b07

````text
function
````

### PDF page 106 · book page 84 · b08

````text
0.6
````

### PDF page 106 · book page 84 · b09

````text
sweep 32
````

### PDF page 106 · book page 84 · b10

````text
Value
estimates
````

### PDF page 106 · book page 84 · b11

````text
0.4
````

### PDF page 106 · book page 84 · b12

````text
sweep 1
````

### PDF page 106 · book page 84 · b13

````text
0.2
````

### PDF page 106 · book page 84 · b14

````text
sweep 2
sweep 3
````

### PDF page 106 · book page 84 · b15

````text
1
0
````

### PDF page 106 · book page 84 · b16

````text
25
50
75
99
````

### PDF page 106 · book page 84 · b17

````text
Capital
````

### PDF page 106 · book page 84 · b18

````text
50
````

### PDF page 106 · book page 84 · b19

````text
40
````

### PDF page 106 · book page 84 · b20

````text
30
````

### PDF page 106 · book page 84 · b21

````text
20
````

### PDF page 106 · book page 84 · b22

````text
Final
policy
(stake)
````

### PDF page 106 · book page 84 · b23

````text
1
10
````

### PDF page 106 · book page 84 · b24

````text
99
75
50
25
1
````

### PDF page 106 · book page 84 · b25

````text
Capital
````

### PDF page 106 · book page 84 · b26

````text
The reward is zero on all transi-
tions except those on which the gam-
bler reaches his goal, when it is +1.
The state-value function then gives
the probability of winning from each
state. A policy is a mapping from
levels of capital to stakes. The opti-
mal policy maximizes the probability
of reaching the goal. Let ph denote
the probability of the coin coming
up heads. If ph is known, then the
entire problem is known and it can
be solved, for instance, by value iter-
ation. Figure 4.3 shows the change
in the value function over successive
sweeps of value iteration, and the
ﬁnal policy found, for the case of
ph = 0.4. This policy is optimal, but
not unique. In fact, there is a whole
family of optimal policies, all corre-
sponding to ties for the argmax ac-
tion selection with respect to the op-
timal value function. Can you guess
what the entire family looks like?
````

### PDF page 106 · book page 84 · b27

````text
Figure 4.3: The solution to the gambler’s problem for
ph = 0.4. The upper graph shows the value function
found by successive sweeps of value iteration.
The
lower graph shows the ﬁnal policy.
````

### PDF page 106 · book page 84 · b28

````text
Exercise 4.8 Why does the optimal
````

### PDF page 106 · book page 84 · b29

````text
policy for the gambler’s problem have such a curious form? In particular, for capital of 50
it bets it all on one ﬂip, but for capital of 51 it does not. Why is this a good policy? ⇤
````

### PDF page 106 · book page 84 · b30

````text
Exercise 4.9 (programming) Implement value iteration for the gambler’s problem and
````

### PDF page 106 · book page 84 · b31

````text
solve it for ph = 0.25 and ph = 0.55. In programming, you may ﬁnd it convenient to
introduce two dummy states corresponding to termination with capital of 0 and 100,
giving them values of 0 and 1 respectively. Show your results graphically, as in Figure 4.3.
Are your results stable as ✓! 0?
⇤
````

### PDF page 106 · book page 84 · b32

````text
Exercise 4.10 What is the analog of the value iteration update (4.10) for action values,
````

### PDF page 106 · book page 84 · b33

````text
qk+1(s, a)?
⇤
````

### PDF page 106 · book page 84 · visual evidence

Page inventory records 0 embedded image placements and 28 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=106|View original page]]

### PDF page 107 · book page 85 · b01

````text
4.5. Asynchronous Dynamic Programming
85
````

### PDF page 107 · book page 85 · b02

````text
4.5
Asynchronous Dynamic Programming
````

### PDF page 107 · book page 85 · b03

````text
A major drawback to the DP methods that we have discussed so far is that they involve
operations over the entire state set of the MDP, that is, they require sweeps of the state
set. If the state set is very large, then even a single sweep can be prohibitively expensive.
For example, the game of backgammon has over 1020 states. Even if we could perform
the value iteration update on a million states per second, it would take over a thousand
years to complete a single sweep.
````

### PDF page 107 · book page 85 · b04

````text
Asynchronous DP algorithms are in-place iterative DP algorithms that are not organized
in terms of systematic sweeps of the state set. These algorithms update the values of
states in any order whatsoever, using whatever values of other states happen to be
available. The values of some states may be updated several times before the values of
others are updated once. To converge correctly, however, an asynchronous algorithm
must continue to update the values of all the states: it can’t ignore any state after some
point in the computation. Asynchronous DP algorithms allow great ﬂexibility in selecting
states to update.
````

### PDF page 107 · book page 85 · b05

````text
For example, one version of asynchronous value iteration updates the value, in place, of
only one state, sk, on each step, k, using the value iteration update (4.10). If 0 γ < 1,
asymptotic convergence to v⇤is guaranteed given only that all states occur in the sequence
{sk} an inﬁnite number of times (the sequence could even be random).1 Similarly, it is
possible to intermix policy evaluation and value iteration updates to produce a kind of
asynchronous truncated policy iteration. Although the details of this and other more
unusual DP algorithms are beyond the scope of this book, it is clear that a few di↵erent
updates form building blocks that can be used ﬂexibly in a wide variety of sweepless DP
algorithms.
````

### PDF page 107 · book page 85 · b06

````text
Of course, avoiding sweeps does not necessarily mean that we can get away with less
computation. It just means that an algorithm does not need to get locked into any
hopelessly long sweep before it can make progress improving a policy. We can try to
take advantage of this ﬂexibility by selecting the states to which we apply updates so
as to improve the algorithm’s rate of progress. We can try to order the updates to let
value information propagate from state to state in an eﬃcient way. Some states may not
need their values updated as often as others. We might even try to skip updating some
states entirely if they are not relevant to optimal behavior. Some ideas for doing this are
discussed in Chapter 8.
````

### PDF page 107 · book page 85 · b07

````text
Asynchronous algorithms also make it easier to intermix computation with real-time
interaction. To solve a given MDP, we can run an iterative DP algorithm at the same
time that an agent is actually experiencing the MDP. The agent’s experience can be used
````

### PDF page 107 · book page 85 · b08

````text
to determine the states to which the DP algorithm applies its updates. At the same time,
the latest value and policy information from the DP algorithm can guide the agent’s
decision making. For example, we can apply updates to states as the agent visits them.
This makes it possible to focus the DP algorithm’s updates onto parts of the state set
````

### PDF page 107 · book page 85 · b09

````text
1In the undiscounted episodic case, it is possible that there are some orderings of updates that do not
result in convergence, but it is relatively easy to avoid these.
````

### PDF page 107 · book page 85 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=107|View original page]]

### PDF page 108 · book page 86 · b01

````text
86
Chapter 4: Dynamic Programming
````

### PDF page 108 · book page 86 · b02

````text
that are most relevant to the agent.
This kind of focusing is a repeated theme in
reinforcement learning.
````

### PDF page 108 · book page 86 · b03

````text
4.6
Generalized Policy Iteration
````

### PDF page 108 · book page 86 · b04

````text
Policy iteration consists of two simultaneous, interacting processes, one making the value
function consistent with the current policy (policy evaluation), and the other making
the policy greedy with respect to the current value function (policy improvement). In
policy iteration, these two processes alternate, each completing before the other begins,
but this is not really necessary. In value iteration, for example, only a single iteration
of policy evaluation is performed in between each policy improvement. In asynchronous
DP methods, the evaluation and improvement processes are interleaved at an even
ﬁner grain. In some cases a single state is updated in one process before returning
to the other. As long as both processes continue to update all states, the ultimate
result is typically the same—convergence to the optimal value function and an optimal
policy.
````

### PDF page 108 · book page 86 · b05

````text
evaluation
````

### PDF page 108 · book page 86 · b06

````text
V ⇝v⇡
````

### PDF page 108 · book page 86 · b07

````text
V
⇡
````

### PDF page 108 · book page 86 · b08

````text
⇡⇝greedy(V )
````

### PDF page 108 · book page 86 · b09

````text
improvement
````

### PDF page 108 · book page 86 · b10

````text
v⇤
⇡⇤
````

### PDF page 108 · book page 86 · b11

````text
We use the term generalized policy iteration (GPI) to refer
to the general idea of letting policy-evaluation and policy-
improvement processes interact, independent of the granularity
and other details of the two processes. Almost all reinforcement
learning methods are well described as GPI. That is, all have
identiﬁable policies and value functions, with the policy always
being improved with respect to the value function and the value
function always being driven toward the value function for the
policy, as suggested by the diagram to the right. If both the
evaluation process and the improvement process stabilize, that
is, no longer produce changes, then the value function and policy
must be optimal. The value function stabilizes only when it
is consistent with the current policy, and the policy stabilizes
only when it is greedy with respect to the current value function.
Thus, both processes stabilize only when a policy has been found that is greedy with
respect to its own evaluation function. This implies that the Bellman optimality equation
(4.1) holds, and thus that the policy and the value function are optimal.
````

### PDF page 108 · book page 86 · b12

````text
The evaluation and improvement processes in GPI can be viewed as both competing
and cooperating. They compete in the sense that they pull in opposing directions. Making
the policy greedy with respect to the value function typically makes the value function
incorrect for the changed policy, and making the value function consistent with the policy
typically causes that policy no longer to be greedy. In the long run, however, these
two processes interact to ﬁnd a single joint solution: the optimal value function and an
optimal policy.
````

### PDF page 108 · book page 86 · b13

````text
One might also think of the interaction between the evaluation and improvement
processes in GPI in terms of two constraints or goals—for example, as two lines in
````

### PDF page 108 · book page 86 · visual evidence

Page inventory records 0 embedded image placements and 18 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=108|View original page]]

### PDF page 109 · book page 87 · b01

````text
4.7. Eﬃciency of Dynamic Programming
87
````

### PDF page 109 · book page 87 · b02

````text
v = v⇡
````

### PDF page 109 · book page 87 · b03

````text
v, ⇡
````

### PDF page 109 · book page 87 · b04

````text
v⇤, ⇡⇤
````

### PDF page 109 · book page 87 · b05

````text
⇡= greedy(v)
````

### PDF page 109 · book page 87 · b06

````text
a two-dimensional space as suggested by the dia-
gram to the right. Although the real geometry is
much more complicated than this, the diagram sug-
gests what happens in the real case. Each process
drives the value function or policy toward one of
the lines representing a solution to one of the two
goals. The goals interact because the two lines are
not orthogonal. Driving directly toward one goal
causes some movement away from the other goal.
Inevitably, however, the joint process is brought closer to the overall goal of optimality.
The arrows in this diagram correspond to the behavior of policy iteration in that each
takes the system all the way to achieving one of the two goals completely. In GPI
one could also take smaller, incomplete steps toward each goal. In either case, the two
processes together achieve the overall goal of optimality even though neither is attempting
to achieve it directly.
````

### PDF page 109 · book page 87 · b07

````text
4.7
Eﬃciency of Dynamic Programming
````

### PDF page 109 · book page 87 · b08

````text
DP may not be practical for very large problems, but compared with other methods
for solving MDPs, DP methods are actually quite eﬃcient. If we ignore a few technical
details, then, in the worst case, the time that DP methods take to ﬁnd an optimal policy
is polynomial in the number of states and actions. If n and k denote the number of states
and actions, this means that a DP method takes a number of computational operations
that is less than some polynomial function of n and k. A DP method is guaranteed to
ﬁnd an optimal policy in polynomial time even though the total number of (deterministic)
policies is kn. In this sense, DP is exponentially faster than any direct search in policy
space could be, because direct search would have to exhaustively examine each policy
to provide the same guarantee. Linear programming methods can also be used to solve
MDPs, and in some cases their worst-case convergence guarantees are better than those
of DP methods. But linear programming methods become impractical at a much smaller
number of states than do DP methods (by a factor of about 100). For the largest problems,
only DP methods are feasible.
````

### PDF page 109 · book page 87 · b09

````text
DP is sometimes thought to be of limited applicability because of the curse of dimen-
sionality, the fact that the number of states often grows exponentially with the number
````

### PDF page 109 · book page 87 · b10

````text
of state variables. Large state sets do create diﬃculties, but these are inherent diﬃculties
of the problem, not of DP as a solution method. In fact, DP is comparatively better
suited to handling large state spaces than competing methods such as direct search and
linear programming.
````

### PDF page 109 · book page 87 · b11

````text
In practice, DP methods can be used with today’s computers to solve MDPs with
millions of states. Both policy iteration and value iteration are widely used, and it is not
clear which, if either, is better in general. In practice, these methods usually converge
much faster than their theoretical worst-case run times, particularly if they are started
with good initial value functions or policies.
````

### PDF page 109 · book page 87 · visual evidence

Page inventory records 0 embedded image placements and 45 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=109|View original page]]

### PDF page 110 · book page 88 · b01

````text
88
Chapter 4: Dynamic Programming
````

### PDF page 110 · book page 88 · b02

````text
On problems with large state spaces, asynchronous DP methods are often preferred. To
complete even one sweep of a synchronous method requires computation and memory for
every state. For some problems, even this much memory and computation is impractical,
yet the problem is still potentially solvable because relatively few states occur along
optimal solution trajectories. Asynchronous methods and other variations of GPI can be
applied in such cases and may ﬁnd good or optimal policies much faster than synchronous
methods can.
````

### PDF page 110 · book page 88 · b03

````text
4.8
Summary
````

### PDF page 110 · book page 88 · b04

````text
In this chapter we have become familiar with the basic ideas and algorithms of dynamic
programming as they relate to solving ﬁnite MDPs. Policy evaluation refers to the (typi-
cally) iterative computation of the value function for a given policy. Policy improvement
refers to the computation of an improved policy given the value function for that policy.
Putting these two computations together, we obtain policy iteration and value iteration,
the two most popular DP methods. Either of these can be used to reliably compute
optimal policies and value functions for ﬁnite MDPs given complete knowledge of the
MDP.
````

### PDF page 110 · book page 88 · b05

````text
Classical DP methods operate in sweeps through the state set, performing an expected
update operation on each state. Each such operation updates the value of one state
````

### PDF page 110 · book page 88 · b06

````text
based on the values of all possible successor states and their probabilities of occurring.
Expected updates are closely related to Bellman equations: they are little more than
these equations turned into assignment statements. When the updates no longer result in
any changes in value, convergence has occurred to values that satisfy the corresponding
Bellman equation. Just as there are four primary value functions (v⇡, v⇤, q⇡, and q⇤),
there are four corresponding Bellman equations and four corresponding expected updates.
An intuitive view of the operation of DP updates is given by their backup diagrams.
````

### PDF page 110 · book page 88 · b07

````text
Insight into DP methods and, in fact, into almost all reinforcement learning methods,
can be gained by viewing them as generalized policy iteration (GPI). GPI is the general idea
of two interacting processes revolving around an approximate policy and an approximate
value function. One process takes the policy as given and performs some form of policy
evaluation, changing the value function to be more like the true value function for the
policy. The other process takes the value function as given and performs some form
of policy improvement, changing the policy to make it better, assuming that the value
function is its value function. Although each process changes the basis for the other,
overall they work together to ﬁnd a joint solution: a policy and value function that are
unchanged by either process and, consequently, are optimal. In some cases, GPI can be
proved to converge, most notably for the classical DP methods that we have presented in
this chapter. In other cases convergence has not been proved, but still the idea of GPI
improves our understanding of the methods.
````

### PDF page 110 · book page 88 · b08

````text
It is not necessary to perform DP methods in complete sweeps through the state
set. Asynchronous DP methods are in-place iterative methods that update states in an
arbitrary order, perhaps stochastically determined and using out-of-date information.
Many of these methods can be viewed as ﬁne-grained forms of GPI.
````

### PDF page 110 · book page 88 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=110|View original page]]

### PDF page 111 · book page 89 · b01

````text
4.8. Summary
89
````

### PDF page 111 · book page 89 · b02

````text
Finally, we note one last special property of DP methods. All of them update estimates
of the values of states based on estimates of the values of successor states. That is, they
update estimates on the basis of other estimates. We call this general idea bootstrapping.
Many reinforcement learning methods perform bootstrapping, even those that do not
require, as DP requires, a complete and accurate model of the environment. In the next
chapter we explore reinforcement learning methods that do not require a model and do
not bootstrap. In the chapter after that we explore methods that do not require a model
but do bootstrap. These key features and properties are separable, yet can be mixed in
interesting combinations.
````

### PDF page 111 · book page 89 · b03

````text
Bibliographical and Historical Remarks
````

### PDF page 111 · book page 89 · b04

````text
The term “dynamic programming” is due to Bellman (1957a), who showed how these
methods could be applied to a wide range of problems. Extensive treatments of DP can
be found in many texts, including Bertsekas (2005, 2012), Bertsekas and Tsitsiklis (1996),
Dreyfus and Law (1977), Ross (1983), White (1969), and Whittle (1982, 1983). Our
interest in DP is restricted to its use in solving MDPs, but DP also applies to other types
of problems. Kumar and Kanal (1988) provide a more general look at DP.
````

### PDF page 111 · book page 89 · b05

````text
To the best of our knowledge, the ﬁrst connection between DP and reinforcement
learning was made by Minsky (1961) in commenting on Samuel’s checkers player. In
a footnote, Minsky mentioned that it is possible to apply DP to problems in which
Samuel’s backing-up process can be handled in closed analytic form. This remark may
have misled artiﬁcial intelligence researchers into believing that DP was restricted to
analytically tractable problems and therefore largely irrelevant to artiﬁcial intelligence.
Andreae (1969) mentioned DP in the context of reinforcement learning. Werbos (1977)
suggested an approach to approximating DP called “heuristic dynamic programming”
that emphasizes gradient-descent methods for continuous-state problems (Werbos, 1982,
1987, 1988, 1989, 1992). These methods are closely related to the reinforcement learning
algorithms that we discuss in this book. Watkins (1989) was explicit in connecting
reinforcement learning to DP, characterizing a class of reinforcement learning methods as
“incremental dynamic programming.”
````

### PDF page 111 · book page 89 · b06

````text
4.1–4
These sections describe well-established DP algorithms that are covered in any of
the general DP references cited above. The policy improvement theorem and the
policy iteration algorithm are due to Bellman (1957a) and Howard (1960). Our
presentation was inﬂuenced by the local view of policy improvement taken by
Watkins (1989). Our discussion of value iteration as a form of truncated policy
````

### PDF page 111 · book page 89 · b07

````text
iteration is based on the approach of Puterman and Shin (1978), who presented a
class of algorithms called modiﬁed policy iteration, which includes policy iteration
and value iteration as special cases. An analysis showing how value iteration can
be made to ﬁnd an optimal policy in ﬁnite time is given by Bertsekas (1987).
````

### PDF page 111 · book page 89 · b08

````text
Iterative policy evaluation is an example of a classical successive approximation
algorithm for solving a system of linear equations. The version of the algorithm
````

### PDF page 111 · book page 89 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=111|View original page]]

### PDF page 112 · book page 90 · b01

````text
90
Chapter 4: Dynamic Programming
````

### PDF page 112 · book page 90 · b02

````text
that uses two arrays, one holding the old values while the other is updated, is
often called a Jacobi-style algorithm, after Jacobi’s classical use of this method.
It is also sometimes called a synchronous algorithm because the e↵ect is as if all
the values are updated at the same time. The second array is needed to simulate
this parallel computation sequentially. The in-place version of the algorithm
is often called a Gauss–Seidel-style algorithm after the classical Gauss–Seidel
algorithm for solving systems of linear equations. In addition to iterative policy
evaluation, other DP algorithms can be implemented in these di↵erent versions.
Bertsekas and Tsitsiklis (1989) provide excellent coverage of these variations and
their performance di↵erences.
````

### PDF page 112 · book page 90 · b03

````text
4.5
Asynchronous DP algorithms are due to Bertsekas (1982, 1983), who also called
them distributed DP algorithms.
The original motivation for asynchronous
DP was its implementation on a multiprocessor system with communication
delays between processors and no global synchronizing clock. These algorithms
are extensively discussed by Bertsekas and Tsitsiklis (1989). Jacobi-style and
Gauss–Seidel-style DP algorithms are special cases of the asynchronous version.
Williams and Baird (1990) presented DP algorithms that are asynchronous at a
````

### PDF page 112 · book page 90 · b04

````text
ﬁner grain than the ones we have discussed: the update operations themselves
are broken into steps that can be performed asynchronously.
````

### PDF page 112 · book page 90 · b05

````text
4.7
This section, written with the help of Michael Littman, is based on Littman,
Dean, and Kaelbling (1995). The phrase “curse of dimensionality” is due to
Bellman (1957a).
````

### PDF page 112 · book page 90 · b06

````text
Foundational work on the linear programming approach to reinforcement learning
was done by Daniela de Farias (de Farias, 2002; de Farias and Van Roy, 2003).
````

### PDF page 112 · book page 90 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=112|View original page]]
