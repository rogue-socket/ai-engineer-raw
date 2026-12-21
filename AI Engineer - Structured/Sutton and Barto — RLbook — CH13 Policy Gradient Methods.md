# Policy Gradient Methods

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=343|Original PDF pages 343–360]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Policy Gradient Methods

### PDF page 343 · book page 321 · b01

````text
Chapter 13
````

### PDF page 343 · book page 321 · b02

````text
Policy Gradient Methods
````

### PDF page 343 · book page 321 · b03

````text
In this chapter we consider something new. So far in this book almost all the methods
have been action-value methods; they learned the values of actions and then selected
actions based on their estimated action values1; their policies would not even exist without
the action-value estimates. In this chapter we consider methods that instead learn a
parameterized policy that can select actions without consulting a value function. A value
function may still be used to learn the policy parameter, but is not required for action
selection. We use the notation ✓2 Rd0 for the policy’s parameter vector. Thus we write
⇡(a|s, ✓) = Pr{At =a | St =s, ✓t =✓} for the probability that action a is taken at time t
given that the environment is in state s at time t with parameter ✓. If a method uses a
learned value function as well, then the value function’s weight vector is denoted w 2 Rd
````

### PDF page 343 · book page 321 · b04

````text
as usual, as in ˆv(s,w).
````

### PDF page 343 · book page 321 · b05

````text
In this chapter we consider methods for learning the policy parameter based on the
gradient of some scalar performance measure J(✓) with respect to the policy parameter.
These methods seek to maximize performance, so their updates approximate gradient
ascent in J:
````

### PDF page 343 · book page 321 · b06

````text
✓t+1 = ✓t + ↵\
rJ(✓t),
(13.1)
````

### PDF page 343 · book page 321 · b07

````text
where \
rJ(✓t) 2 Rd0 is a stochastic estimate whose expectation approximates the gradient
of the performance measure with respect to its argument ✓t. All methods that follow
this general schema we call policy gradient methods, whether or not they also learn an
approximate value function. Methods that learn approximations to both policy and value
functions are often called actor–critic methods, where ‘actor’ is a reference to the learned
policy, and ‘critic’ refers to the learned value function, usually a state-value function.
First we treat the episodic case, in which performance is deﬁned as the value of the start
state under the parameterized policy, before going on to consider the continuing case, in
````

### PDF page 343 · book page 321 · b08

````text
1The lone exception is the gradient bandit algorithms of Section 2.8. In fact, that section goes through
many of the same steps, in the single-state bandit case, as we go through here for full MDPs. Reviewing
that section would be good preparation for fully understanding this chapter.
````

### PDF page 343 · book page 321 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=343|View original page]]

### PDF page 344 · book page 322 · b01

````text
322
Chapter 13: Policy Gradient Methods
````

### PDF page 344 · book page 322 · b02

````text
which performance is deﬁned as the average reward rate, as in Section 10.3. In the end,
we are able to express the algorithms for both cases in very similar terms.
````

### PDF page 344 · book page 322 · b03

````text
13.1
Policy Approximation and its Advantages
````

### PDF page 344 · book page 322 · b04

````text
In policy gradient methods, the policy can be parameterized in any way, as long as
⇡(a|s, ✓) is di↵erentiable with respect to its parameters, that is, as long as r⇡(a|s, ✓) (the
column vector of partial derivatives of ⇡(a|s, ✓) with respect to the components of ✓) exists
and is ﬁnite for all s 2 S, a 2 A(s), and ✓2 Rd0. In practice, to ensure exploration we
generally require that the policy never becomes deterministic (i.e., that ⇡(a|s, ✓) 2 (0, 1),
for all s, a, ✓). In this section we introduce the most common parameterization for
discrete action spaces and point out the advantages it o↵ers over action-value methods.
Policy-based methods also o↵er useful ways of dealing with continuous action spaces, as
we describe later in Section 13.7.
````

### PDF page 344 · book page 322 · b05

````text
If the action space is discrete and not too large, then a natural and common kind of
parameterization is to form parameterized numerical preferences h(s, a, ✓) 2 R for each
state–action pair. The actions with the highest preferences in each state are given the
highest probabilities of being selected, for example, according to an exponential soft-max
distribution:
````

### PDF page 344 · book page 322 · b06

````text
b eh(s,b,✓) ,
(13.2)
````

### PDF page 344 · book page 322 · b07

````text
⇡(a|s, ✓) .=
eh(s,a,✓)
P
````

### PDF page 344 · book page 322 · b08

````text
where e ⇡2.71828 is the base of the natural logarithm. Note that the denominator here
is just what is required so that the action probabilities in each state sum to one. We call
this kind of policy parameterization soft-max in action preferences.
````

### PDF page 344 · book page 322 · b09

````text
The action preferences themselves can be parameterized arbitrarily. For example, they
might be computed by a deep artiﬁcial neural network (ANN), where ✓is the vector
of all the connection weights of the network (as in the AlphaGo system described in
Section 16.6). Or the preferences could simply be linear in features,
````

### PDF page 344 · book page 322 · b10

````text
h(s, a, ✓) = ✓>x(s, a),
(13.3)
````

### PDF page 344 · book page 322 · b11

````text
using feature vectors x(s, a) 2 Rd0 constructed by any of the methods described in
Section 9.5.
````

### PDF page 344 · book page 322 · b12

````text
One advantage of parameterizing policies according to the soft-max in action preferences
is that the approximate policy can approach a deterministic policy, whereas with "-greedy
action selection over action values there is always an " probability of selecting a random
action. Of course, one could select according to a soft-max distribution based on action
values, but this alone would not allow the policy to approach a deterministic policy.
Instead, the action-value estimates would converge to their corresponding true values,
which would di↵er by a ﬁnite amount, translating to speciﬁc probabilities other than 0 and
1. If the soft-max distribution included a temperature parameter, then the temperature
could be reduced over time to approach determinism, but in practice it would be diﬃcult
to choose the reduction schedule, or even the initial temperature, without more prior
knowledge of the true action values than we would like to assume. Action preferences
````

### PDF page 344 · book page 322 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=344|View original page]]

### PDF page 345 · book page 323 · b01

````text
13.1. Policy Approximation and its Advantages
323
````

### PDF page 345 · book page 323 · b02

````text
are di↵erent because they do not approach speciﬁc values; instead they are driven to
produce the optimal stochastic policy. If the optimal policy is deterministic, then the
preferences of the optimal actions will be driven inﬁnitely higher than all suboptimal
actions (if permitted by the parameterization).
````

### PDF page 345 · book page 323 · b03

````text
A second advantage of parameterizing policies according to the soft-max in action
preferences is that it enables the selection of actions with arbitrary probabilities. In
problems with signiﬁcant function approximation, the best approximate policy may be
stochastic. For example, in card games with imperfect information the optimal play is
often to do two di↵erent things with speciﬁc probabilities, such as when bluﬃng in Poker.
Action-value methods have no natural way of ﬁnding stochastic optimal policies, whereas
policy approximating methods can, as shown in Example 13.1.
````

### PDF page 345 · book page 323 · b04

````text
Example 13.1 Short corridor with switched actions
````

### PDF page 345 · book page 323 · b05

````text
Consider the small corridor gridworld shown inset in the graph below. The reward
is −1 per step, as usual. In each of the three nonterminal states there are only
two actions, right and left. These actions have their usual consequences in the
ﬁrst and third states (left causes no movement in the ﬁrst state), but in the
second state they are reversed, so that right moves to the left and left moves to
the right. The problem is diﬃcult because all the states appear identical under
the function approximation.
In particular, we deﬁne x(s, right) = [1, 0]> and
x(s, left) = [0, 1]>, for all s. An action-value method with "-greedy action selection
is forced to choose between just two policies: choosing right with high probability
1 −"/2 on all steps or choosing left with the same high probability on all time
steps.
If " = 0.1, then these two policies achieve a value (at the start state)
of less than −44 and −82, respectively, as shown in the graph. A method can
do signiﬁcantly better if it can learn a speciﬁc probability with which to select
right. The best probability is about 0.59, which achieves a value of about −11.6.
````

### PDF page 345 · book page 323 · b06

````text
-11.6
````

### PDF page 345 · book page 323 · b07

````text
-20
````

### PDF page 345 · book page 323 · b08

````text
optimal
stochastic
````

### PDF page 345 · book page 323 · b09

````text
policy 
````

### PDF page 345 · book page 323 · b10

````text
-40
````

### PDF page 345 · book page 323 · b11

````text
휀-greedy right 
````

### PDF page 345 · book page 323 · b12

````text
J(✓) = v⇡✓(S)
````

### PDF page 345 · book page 323 · b13

````text
-60
````

### PDF page 345 · book page 323 · b14

````text
G
S
````

### PDF page 345 · book page 323 · b15

````text
-80
````

### PDF page 345 · book page 323 · b16

````text
휀-greedy left 
````

### PDF page 345 · book page 323 · b17

````text
-100
````

### PDF page 345 · book page 323 · b18

````text
0.3
0.4
0
0.6
0.7
0.8
0.9
0.5
1
````

### PDF page 345 · book page 323 · b19

````text
0.1
0.2
````

### PDF page 345 · book page 323 · b20

````text
probability of right action
````

### PDF page 345 · book page 323 · visual evidence

Page inventory records 5 embedded image placements and 36 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=345|View original page]]

### PDF page 346 · book page 324 · b01

````text
324
Chapter 13: Policy Gradient Methods
````

### PDF page 346 · book page 324 · b02

````text
Perhaps the simplest advantage that policy parameterization may have over action-
value parameterization is that the policy may be a simpler function to approximate.
Problems vary in the complexity of their policies and action-value functions. For some,
the action-value function is simpler and thus easier to approximate. For others, the policy
is simpler. In the latter case a policy-based method will typically learn faster and yield a
superior asymptotic policy (as in Tetris; see S¸im¸sek, Alg´orta, and Kothiyal, 2016).
````

### PDF page 346 · book page 324 · b03

````text
Finally, we note that the choice of policy parameterization is sometimes a good way
of injecting prior knowledge about the desired form of the policy into the reinforcement
learning system. This is often the most important reason for using a policy-based learning
method.
````

### PDF page 346 · book page 324 · b04

````text
Exercise 13.1 Use your knowledge of the gridworld and its dynamics to determine an
exact symbolic expression for the optimal probability of selecting the right action in
````

### PDF page 346 · book page 324 · b05

````text
Example 13.1.
⇤
````

### PDF page 346 · book page 324 · b06

````text
13.2
The Policy Gradient Theorem
````

### PDF page 346 · book page 324 · b07

````text
In addition to the practical advantages of policy parameterization over "-greedy action
selection, there is also an important theoretical advantage. With continuous policy
parameterization the action probabilities change smoothly as a function of the learned
parameter, whereas in "-greedy selection the action probabilities may change dramatically
for an arbitrarily small change in the estimated action values, if that change results in a
di↵erent action having the maximal value. Largely because of this, stronger convergence
guarantees are available for policy-gradient methods than for action-value methods. In
particular, it is the continuity of the policy dependence on the parameters that enables
policy-gradient methods to approximate gradient ascent (13.1).
````

### PDF page 346 · book page 324 · b08

````text
The episodic and continuing cases deﬁne the performance measure, J(✓), di↵erently
and thus have to be treated separately to some extent. Nevertheless, we will try to
present both cases uniformly, and we develop a notation so that the major theoretical
results can be described with a single set of equations.
````

### PDF page 346 · book page 324 · b09

````text
In this section we treat the episodic case, for which we deﬁne the performance measure
as the value of the start state of the episode. We can simplify the notation without
losing any meaningful generality by assuming that every episode starts in some particular
(non-random) state s0. Then, in the episodic case we deﬁne performance as
````

### PDF page 346 · book page 324 · b10

````text
J(✓) .= v⇡✓(s0),
(13.4)
````

### PDF page 346 · book page 324 · b11

````text
where v⇡✓is the true value function for ⇡✓, the policy determined by ✓. From here on in
our discussion we will assume no discounting (γ = 1) for the episodic case, although for
completeness we do include the possibility of discounting in the boxed algorithms.
````

### PDF page 346 · book page 324 · b12

````text
With function approximation it may seem challenging to change the policy parameter
in a way that ensures improvement. The problem is that performance depends on both
the action selections and the distribution of states in which those selections are made,
and that both of these are a↵ected by the policy parameter. Given a state, the e↵ect of
the policy parameter on the actions, and thus on reward, can be computed in a relatively
straightforward way from knowledge of the parameterization. But the e↵ect of the policy
````

### PDF page 346 · book page 324 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=346|View original page]]

### PDF page 347 · book page 325 · b01

````text
13.2. The Policy Gradient Theorem
325
````

### PDF page 347 · book page 325 · b02

````text
Proof of the Policy Gradient Theorem (episodic case)
````

### PDF page 347 · book page 325 · b03

````text
With just elementary calculus and re-arranging of terms, we can prove the policy
````

### PDF page 347 · book page 325 · b04

````text
gradient theorem from ﬁrst principles. To keep the notation simple, we leave it
implicit in all cases that ⇡is a function of ✓, and all gradients are also implicitly
with respect to ✓. First note that the gradient of the state-value function can be
written in terms of the action-value function as
````

### PDF page 347 · book page 325 · b05

````text
rv⇡(s) = r
````

### PDF page 347 · book page 325 · b06

````text
⇡(a|s)q⇡(s, a)
````

### PDF page 347 · book page 325 · b07

````text
,
for all s 2 S
(Exercise 3.18)
````

### PDF page 347 · book page 325 · b08

````text
#
````

### PDF page 347 · book page 325 · b09

````text
a
````

### PDF page 347 · book page 325 · b10

````text
"X
````

### PDF page 347 · book page 325 · b11

````text
=
````

### PDF page 347 · book page 325 · b12

````text
(product rule of calculus)
````

### PDF page 347 · book page 325 · b13

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)rq⇡(s, a)
````

### PDF page 347 · book page 325 · b14

````text
a
````

### PDF page 347 · book page 325 · b15

````text
h
````

### PDF page 347 · book page 325 · b16

````text
i
````

### PDF page 347 · book page 325 · b17

````text
X
````

### PDF page 347 · book page 325 · b18

````text
=
````

### PDF page 347 · book page 325 · b19

````text
r + v⇡(s0)
````

### PDF page 347 · book page 325 · b20

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)r
````

### PDF page 347 · book page 325 · b21

````text
p(s0, r|s, a)
````

### PDF page 347 · book page 325 · b22

````text
a
````

### PDF page 347 · book page 325 · b23

````text
s0,r
````

### PDF page 347 · book page 325 · b24

````text
h
````

### PDF page 347 · book page 325 · b25

````text
X
````

### PDF page 347 · book page 325 · b26

````text
X
````

### PDF page 347 · book page 325 · b27

````text
#
````

### PDF page 347 · book page 325 · b28

````text
$i
````

### PDF page 347 · book page 325 · b29

````text
(Exercise 3.19 and Equation 3.2)
````

### PDF page 347 · book page 325 · b30

````text
=
````

### PDF page 347 · book page 325 · b31

````text
(Eq. 3.4)
````

### PDF page 347 · book page 325 · b32

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)
````

### PDF page 347 · book page 325 · b33

````text
p(s0|s, a)rv⇡(s0)
````

### PDF page 347 · book page 325 · b34

````text
a
````

### PDF page 347 · book page 325 · b35

````text
s0
````

### PDF page 347 · book page 325 · b36

````text
h
````

### PDF page 347 · book page 325 · b37

````text
i
````

### PDF page 347 · book page 325 · b38

````text
X
````

### PDF page 347 · book page 325 · b39

````text
X
````

### PDF page 347 · book page 325 · b40

````text
=
````

### PDF page 347 · book page 325 · b41

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)
````

### PDF page 347 · book page 325 · b42

````text
p(s0|s, a)
(unrolling)
````

### PDF page 347 · book page 325 · b43

````text
a
````

### PDF page 347 · book page 325 · b44

````text
s0
````

### PDF page 347 · book page 325 · b45

````text
h
````

### PDF page 347 · book page 325 · b46

````text
X
````

### PDF page 347 · book page 325 · b47

````text
X
````

### PDF page 347 · book page 325 · b48

````text
r⇡(a0|s0)q⇡(s0, a0) + ⇡(a0|s0)
````

### PDF page 347 · book page 325 · b49

````text
p(s00|s0, a0)rv⇡(s00)
````

### PDF page 347 · book page 325 · b50

````text
a0
````

### PDF page 347 · book page 325 · b51

````text
s00
````

### PDF page 347 · book page 325 · b52

````text
X
````

### PDF page 347 · book page 325 · b53

````text
X
````

### PDF page 347 · book page 325 · b54

````text
⇥
````

### PDF page 347 · book page 325 · b55

````text
⇤i
````

### PDF page 347 · book page 325 · b56

````text
=
````

### PDF page 347 · book page 325 · b57

````text
Pr(s!x, k, ⇡)
````

### PDF page 347 · book page 325 · b58

````text
r⇡(a|x)q⇡(x, a),
````

### PDF page 347 · book page 325 · b59

````text
a
````

### PDF page 347 · book page 325 · b60

````text
k=0
````

### PDF page 347 · book page 325 · b61

````text
x2S
````

### PDF page 347 · book page 325 · b62

````text
X
````

### PDF page 347 · book page 325 · b63

````text
1
X
````

### PDF page 347 · book page 325 · b64

````text
X
````

### PDF page 347 · book page 325 · b65

````text
after repeated unrolling, where Pr(s ! x, k, ⇡) is the probability of transitioning
from state s to state x in k steps under policy ⇡. It is then immediate that
````

### PDF page 347 · book page 325 · b66

````text
rJ(✓) = rv⇡(s0)
````

### PDF page 347 · book page 325 · b67

````text
=
````

### PDF page 347 · book page 325 · b68

````text
r⇡(a|s)q⇡(s, a)
````

### PDF page 347 · book page 325 · b69

````text
Pr(s0 !s, k, ⇡)
````

### PDF page 347 · book page 325 · b70

````text
s
````

### PDF page 347 · book page 325 · b71

````text
a
````

### PDF page 347 · book page 325 · b72

````text
k=0
````

### PDF page 347 · book page 325 · b73

````text
X
````

### PDF page 347 · book page 325 · b74

````text
 1
X
````

### PDF page 347 · book page 325 · b75

````text
! X
````

### PDF page 347 · book page 325 · b76

````text
=
````

### PDF page 347 · book page 325 · b77

````text
⌘(s)
````

### PDF page 347 · book page 325 · b78

````text
r⇡(a|s)q⇡(s, a)
(box page 199)
````

### PDF page 347 · book page 325 · b79

````text
s
````

### PDF page 347 · book page 325 · b80

````text
a
````

### PDF page 347 · book page 325 · b81

````text
X
````

### PDF page 347 · book page 325 · b82

````text
X
````

### PDF page 347 · book page 325 · b83

````text
=
````

### PDF page 347 · book page 325 · b84

````text
⌘(s0)
````

### PDF page 347 · book page 325 · b85

````text
r⇡(a|s)q⇡(s, a)
````

### PDF page 347 · book page 325 · b86

````text
s0 ⌘(s0)
````

### PDF page 347 · book page 325 · b87

````text
s
````

### PDF page 347 · book page 325 · b88

````text
a
````

### PDF page 347 · book page 325 · b89

````text
s0
````

### PDF page 347 · book page 325 · b90

````text
X
````

### PDF page 347 · book page 325 · b91

````text
X
````

### PDF page 347 · book page 325 · b92

````text
X
````

### PDF page 347 · book page 325 · b93

````text
⌘(s)
P
````

### PDF page 347 · book page 325 · b94

````text
=
````

### PDF page 347 · book page 325 · b95

````text
µ(s)
````

### PDF page 347 · book page 325 · b96

````text
⌘(s0)
````

### PDF page 347 · book page 325 · b97

````text
r⇡(a|s)q⇡(s, a)
(Eq. 9.3)
````

### PDF page 347 · book page 325 · b98

````text
s
````

### PDF page 347 · book page 325 · b99

````text
a
````

### PDF page 347 · book page 325 · b100

````text
s0
````

### PDF page 347 · book page 325 · b101

````text
X
````

### PDF page 347 · book page 325 · b102

````text
X
````

### PDF page 347 · book page 325 · b103

````text
X
````

### PDF page 347 · book page 325 · b104

````text
µ(s)
````

### PDF page 347 · book page 325 · b105

````text
/
````

### PDF page 347 · book page 325 · b106

````text
r⇡(a|s)q⇡(s, a)
(Q.E.D.)
````

### PDF page 347 · book page 325 · b107

````text
s
````

### PDF page 347 · book page 325 · b108

````text
a
````

### PDF page 347 · book page 325 · b109

````text
X
````

### PDF page 347 · book page 325 · b110

````text
X
````

### PDF page 347 · book page 325 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=347|View original page]]

### PDF page 348 · book page 326 · b01

````text
326
Chapter 13: Policy Gradient Methods
````

### PDF page 348 · book page 326 · b02

````text
on the state distribution is a function of the environment and is typically unknown. How
can we estimate the performance gradient with respect to the policy parameter when the
gradient depends on the unknown e↵ect of policy changes on the state distribution?
````

### PDF page 348 · book page 326 · b03

````text
Fortunately, there is an excellent theoretical answer to this challenge in the form of
the policy gradient theorem, which provides an analytic expression for the gradient of
performance with respect to the policy parameter (which is what we need to approximate
for gradient ascent (13.1)) that does not involve the derivative of the state distribution.
The policy gradient theorem for the episodic case establishes that
````

### PDF page 348 · book page 326 · b04

````text
µ(s)
````

### PDF page 348 · book page 326 · b05

````text
rJ(✓) /
````

### PDF page 348 · book page 326 · b06

````text
q⇡(s, a)r⇡(a|s, ✓),
(13.5)
````

### PDF page 348 · book page 326 · b07

````text
s
````

### PDF page 348 · book page 326 · b08

````text
a
````

### PDF page 348 · book page 326 · b09

````text
X
````

### PDF page 348 · book page 326 · b10

````text
X
````

### PDF page 348 · book page 326 · b11

````text
where the gradients are column vectors of partial derivatives with respect to the compo-
nents of ✓, and ⇡denotes the policy corresponding to parameter vector ✓. The symbol /
here means “proportional to”. In the episodic case, the constant of proportionality is the
average length of an episode, and in the continuing case it is 1, so that the relationship is
actually an equality. The distribution µ here (as in Chapters 9 and 10) is the on-policy
distribution under ⇡(see page 199). The policy gradient theorem is proved for the
episodic case in the box on the previous page.
````

### PDF page 348 · book page 326 · b12

````text
13.3
REINFORCE: Monte Carlo Policy Gradient
````

### PDF page 348 · book page 326 · b13

````text
We are now ready to derive our ﬁrst policy-gradient learning algorithm. Recall our overall
````

### PDF page 348 · book page 326 · b14

````text
strategy of stochastic gradient ascent (13.1), which requires a way to obtain samples such
that the expectation of the sample gradient is proportional to the actual gradient of the
performance measure as a function of the parameter. The sample gradients need only be
proportional to the gradient because any constant of proportionality can be absorbed
into the step size ↵, which is otherwise arbitrary. The policy gradient theorem gives an
exact expression proportional to the gradient; all that is needed is some way of sampling
whose expectation equals or approximates this expression. Notice that the right-hand
side of the policy gradient theorem is a sum over states weighted by how often the states
occur under the target policy ⇡; if ⇡is followed, then states will be encountered in these
proportions. Thus
````

### PDF page 348 · book page 326 · b15

````text
µ(s)
````

### PDF page 348 · book page 326 · b16

````text
rJ(✓) /
````

### PDF page 348 · book page 326 · b17

````text
q⇡(s, a)r⇡(a|s, ✓)
````

### PDF page 348 · book page 326 · b18

````text
s
````

### PDF page 348 · book page 326 · b19

````text
a
````

### PDF page 348 · book page 326 · b20

````text
X
````

### PDF page 348 · book page 326 · b21

````text
X
````

### PDF page 348 · book page 326 · b22

````text
.
(13.6)
````

### PDF page 348 · book page 326 · b23

````text
= E⇡
````

### PDF page 348 · book page 326 · b24

````text
q⇡(St, a)r⇡(a|St, ✓)
````

### PDF page 348 · book page 326 · b25

````text
#
````

### PDF page 348 · book page 326 · b26

````text
a
````

### PDF page 348 · book page 326 · b27

````text
"X
````

### PDF page 348 · book page 326 · b28

````text
We could stop here and instantiate our stochastic gradient-ascent algorithm (13.1) as
````

### PDF page 348 · book page 326 · b29

````text
✓t+1 .= ✓t + ↵
````

### PDF page 348 · book page 326 · b30

````text
ˆq(St, a, w)r⇡(a|St, ✓),
(13.7)
````

### PDF page 348 · book page 326 · b31

````text
a
````

### PDF page 348 · book page 326 · b32

````text
X
````

### PDF page 348 · book page 326 · b33

````text
where ˆq is some learned approximation to q⇡. This algorithm, which has been called
an all-actions method because its update involves all of the actions, is promising and
````

### PDF page 348 · book page 326 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=348|View original page]]

### PDF page 349 · book page 327 · b01

````text
13.3. REINFORCE: Monte Carlo Policy Gradient
327
````

### PDF page 349 · book page 327 · b02

````text
deserving of further study, but our current interest is the classical REINFORCE algorithm
(Willams, 1992) whose update at time t involves just At, the one action actually taken at
````

### PDF page 349 · book page 327 · b03

````text
time t.
````

### PDF page 349 · book page 327 · b04

````text
We continue our derivation of REINFORCE by introducing At in the same way as we
introduced St in (13.6)—by replacing a sum over the random variable’s possible values
by an expectation under ⇡, and then sampling the expectation. Equation (13.6) involves
an appropriate sum over actions, but each term is not weighted by ⇡(a|St, ✓) as is needed
for an expectation under ⇡. So we introduce such a weighting, without changing the
equality, by multiplying and then dividing the summed terms by ⇡(a|St, ✓). Continuing
from (13.6), we have
````

### PDF page 349 · book page 327 · b05

````text
rJ(✓) / E⇡
````

### PDF page 349 · book page 327 · b06

````text
⇡(a|St, ✓)q⇡(St, a)r⇡(a|St, ✓)
````

### PDF page 349 · book page 327 · b07

````text
#
````

### PDF page 349 · book page 327 · b08

````text
a
````

### PDF page 349 · book page 327 · b09

````text
⇡(a|St, ✓)
````

### PDF page 349 · book page 327 · b10

````text
"X
````

### PDF page 349 · book page 327 · b11

````text
q⇡(St, At)r⇡(At|St, ✓)
````

### PDF page 349 · book page 327 · b12

````text
= E⇡
````

### PDF page 349 · book page 327 · b13

````text

````

### PDF page 349 · book page 327 · b14

````text
3
(replacing a by the sample At ⇠⇡)
````

### PDF page 349 · book page 327 · b15

````text
⇡(At|St, ✓)
````

### PDF page 349 · book page 327 · b16

````text
r⇡(At|St, ✓)
````

### PDF page 349 · book page 327 · b17

````text
Gt
````

### PDF page 349 · book page 327 · b18

````text
= E⇡
````

### PDF page 349 · book page 327 · b19

````text

````

### PDF page 349 · book page 327 · b20

````text
3
,
(because E⇡[Gt|St, At] = q⇡(St, At))
````

### PDF page 349 · book page 327 · b21

````text
⇡(At|St, ✓)
````

### PDF page 349 · book page 327 · b22

````text
where Gt is the return as usual. The ﬁnal expression in brackets is exactly what is needed,
a quantity that can be sampled on each time step whose expectation is proportional
to the gradient. Using this sample to instantiate our generic stochastic gradient ascent
algorithm (13.1) yields the REINFORCE update:
````

### PDF page 349 · book page 327 · b23

````text
r⇡(At|St, ✓t)
````

### PDF page 349 · book page 327 · b24

````text
✓t+1 .= ✓t + ↵Gt
````

### PDF page 349 · book page 327 · b25

````text
⇡(At|St, ✓t) .
(13.8)
````

### PDF page 349 · book page 327 · b26

````text
This update has an intuitive appeal. Each increment is proportional to the product of a
return Gt and a vector, the gradient of the probability of taking the action actually taken
divided by the probability of taking that action. The vector is the direction in parameter
space that most increases the probability of repeating the action At on future visits
to state St. The update increases the parameter vector in this direction proportional
to the return, and inversely proportional to the action probability. The former makes
sense because it causes the parameter to move most in the directions that favor actions
that yield the highest return. The latter makes sense because otherwise actions that are
selected frequently are at an advantage (the updates will be more often in their direction)
and might win out even if they do not yield the highest return.
````

### PDF page 349 · book page 327 · b27

````text
Note that REINFORCE uses the complete return from time t, which includes all
future rewards up until the end of the episode. In this sense REINFORCE is a Monte
Carlo algorithm and is well deﬁned only for the episodic case with all updates made in
retrospect after the episode is completed (like the Monte Carlo algorithms in Chapter 5).
This is shown explicitly in the boxed algorithm on the next page.
````

### PDF page 349 · book page 327 · b28

````text
Notice that the update in the last line of pseudocode appears rather di↵erent from
the REINFORCE update rule (13.8). One di↵erence is that the pseudocode uses the
compact expression r ln ⇡(At|St, ✓t) for the fractional vector r⇡(At|St,✓t)
````

### PDF page 349 · book page 327 · b29

````text
⇡(At|St,✓t) in (13.8). That
````

### PDF page 349 · book page 327 · b30

````text
x .
````

### PDF page 349 · book page 327 · b31

````text
these two expressions for the vector are equivalent follows from the identity r ln x = rx
````

### PDF page 349 · book page 327 · visual evidence

Page inventory records 0 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=349|View original page]]

### PDF page 350 · book page 328 · b01

````text
328
Chapter 13: Policy Gradient Methods
````

### PDF page 350 · book page 328 · b02

````text
This vector has been given several names and notations in the literature; we will refer
to it simply as the eligibility vector.
Note that it is the only place that the policy
parameterization appears in the algorithm.
````

### PDF page 350 · book page 328 · b03

````text
REINFORCE: Monte-Carlo Policy-Gradient Control (episodic) for ⇡⇤
````

### PDF page 350 · book page 328 · b04

````text
Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
Algorithm parameter: step size ↵> 0
Initialize policy parameter ✓2 Rd0 (e.g., to 0)
````

### PDF page 350 · book page 328 · b05

````text
Loop forever (for each episode):
````

### PDF page 350 · book page 328 · b06

````text
Generate an episode S0, A0, R1, . . . , ST −1, AT −1, RT , following ⇡(·|·, ✓)
Loop for each step of the episode t = 0, 1, . . . , T −1:
````

### PDF page 350 · book page 328 · b07

````text
k=t+1 γk−t−1Rk
(Gt)
✓ ✓+ ↵γtGr ln ⇡(At|St, ✓)
````

### PDF page 350 · book page 328 · b08

````text
G PT
````

### PDF page 350 · book page 328 · b09

````text
The second di↵erence between the pseudocode update and the REINFORCE update
equation (13.8) is that the former includes a factor of γt. This is because, as mentioned
earlier, in the text we are treating the non-discounted case (γ =1) while in the boxed
algorithms we are giving the algorithms for the general discounted case. All of the ideas
go through in the discounted case with appropriate adjustments (including to the box on
page 199) but involve additional complexity that distracts from the main ideas.
````

### PDF page 350 · book page 328 · b10

````text
⇤Exercise 13.2 Generalize the box on page 199, the policy gradient theorem (13.5), the
proof of the policy gradient theorem (page 325), and the steps leading to the REINFORCE
update equation (13.8), so that (13.8) ends up with a factor of γt and thus aligns with
the general algorithm given in the pseudocode.
⇤
````

### PDF page 350 · book page 328 · b11

````text
Figure 13.1 shows the performance of REINFORCE on the short-corridor gridworld
from Example 13.1.
````

### PDF page 350 · book page 328 · b12

````text
-10
````

### PDF page 350 · book page 328 · b13

````text
v⇤(s0)
````

### PDF page 350 · book page 328 · b14

````text
-20
````

### PDF page 350 · book page 328 · b15

````text
↵= 2−13
````

### PDF page 350 · book page 328 · b16

````text
↵= 2−14
````

### PDF page 350 · book page 328 · b17

````text
↵= 2−12
````

### PDF page 350 · book page 328 · b18

````text
-40
````

### PDF page 350 · book page 328 · b19

````text
G0
````

### PDF page 350 · book page 328 · b20

````text
Total reward
````

### PDF page 350 · book page 328 · b21

````text
on episode
averaged over 100 runs
````

### PDF page 350 · book page 328 · b22

````text
-60
````

### PDF page 350 · book page 328 · b23

````text
-80
````

### PDF page 350 · book page 328 · b24

````text
-90
````

### PDF page 350 · book page 328 · b25

````text
1000
800
600
400
200
1
````

### PDF page 350 · book page 328 · b26

````text
Episode
````

### PDF page 350 · book page 328 · b27

````text
Figure 13.1: REINFORCE on the short-corridor gridworld (Example 13.1). With a good step
size, the total reward per episode approaches the optimal value of the start state.
````

### PDF page 350 · book page 328 · visual evidence

Page inventory records 1 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=350|View original page]]

### PDF page 351 · book page 329 · b01

````text
13.4. REINFORCE with Baseline
329
````

### PDF page 351 · book page 329 · b02

````text
As a stochastic gradient method, REINFORCE has good theoretical convergence
properties. By construction, the expected update over an episode is in the same direction
as the performance gradient. This assures an improvement in expected performance for
suﬃciently small ↵, and convergence to a local optimum under standard stochastic approx-
imation conditions for decreasing ↵. However, as a Monte Carlo method REINFORCE
may be of high variance and thus produce slow learning.
````

### PDF page 351 · book page 329 · b03

````text
Exercise 13.3 In Section 13.1 we considered policy parameterizations using the soft-max in
````

### PDF page 351 · book page 329 · b04

````text
action preferences (13.2) with linear action preferences (13.3). For this parameterization,
prove that the eligibility vector is
````

### PDF page 351 · book page 329 · b05

````text
r ln ⇡(a|s, ✓) = x(s, a) −
````

### PDF page 351 · book page 329 · b06

````text
⇡(b|s, ✓)x(s, b),
(13.9)
````

### PDF page 351 · book page 329 · b07

````text
b
````

### PDF page 351 · book page 329 · b08

````text
X
````

### PDF page 351 · book page 329 · b09

````text
using the deﬁnitions and elementary calculus.
⇤
````

### PDF page 351 · book page 329 · b10

````text
13.4
REINFORCE with Baseline
````

### PDF page 351 · book page 329 · b11

````text
The policy gradient theorem (13.5) can be generalized to include a comparison of the
action value to an arbitrary baseline b(s):
````

### PDF page 351 · book page 329 · b12

````text
µ(s)
````

### PDF page 351 · book page 329 · b13

````text
rJ(✓) /
````

### PDF page 351 · book page 329 · b14

````text
q⇡(s, a) −b(s)
````

### PDF page 351 · book page 329 · b15

````text
r⇡(a|s, ✓).
(13.10)
````

### PDF page 351 · book page 329 · b16

````text
s
````

### PDF page 351 · book page 329 · b17

````text
a
````

### PDF page 351 · book page 329 · b18

````text
⇣
````

### PDF page 351 · book page 329 · b19

````text
⌘
````

### PDF page 351 · book page 329 · b20

````text
X
````

### PDF page 351 · book page 329 · b21

````text
X
````

### PDF page 351 · book page 329 · b22

````text
The baseline can be any function, even a random variable, as long as it does not vary
with a; the equation remains valid because the subtracted quantity is zero:
````

### PDF page 351 · book page 329 · b23

````text
b(s)r⇡(a|s, ✓) = b(s)r
````

### PDF page 351 · book page 329 · b24

````text
⇡(a|s, ✓) = b(s)r1 = 0.
````

### PDF page 351 · book page 329 · b25

````text
a
````

### PDF page 351 · book page 329 · b26

````text
a
````

### PDF page 351 · book page 329 · b27

````text
X
````

### PDF page 351 · book page 329 · b28

````text
X
````

### PDF page 351 · book page 329 · b29

````text
The policy gradient theorem with baseline (13.10) can be used to derive an update
rule using similar steps as in the previous section. The update rule that we end up with
is a new version of REINFORCE that includes a general baseline:
````

### PDF page 351 · book page 329 · b30

````text
✓t+1 .= ✓t + ↵
````

### PDF page 351 · book page 329 · b31

````text
Gt −b(St)
````

### PDF page 351 · book page 329 · b32

````text
⇡(At|St, ✓t) .
(13.11)
````

### PDF page 351 · book page 329 · b33

````text
⇣
````

### PDF page 351 · book page 329 · b34

````text
⌘r⇡(At|St, ✓t)
````

### PDF page 351 · book page 329 · b35

````text
Because the baseline could be uniformly zero, this update is a strict generalization of
REINFORCE. In general, the baseline leaves the expected value of the update unchanged,
but it can have a large e↵ect on its variance. For example, we saw in Section 2.8 that an
analogous baseline can signiﬁcantly reduce the variance (and thus speed the learning) of
gradient bandit algorithms. In the bandit algorithms the baseline was just a number (the
average of the rewards seen so far), but for MDPs the baseline should vary with state.
In some states all actions have high values and we need a high baseline to di↵erentiate
the higher valued actions from the less highly valued ones; in other states all actions will
have low values and a low baseline is appropriate.
````

### PDF page 351 · book page 329 · b36

````text
One natural choice for the baseline is an estimate of the state value, ˆv(St,w), where
w 2 Rd is a weight vector learned by one of the methods presented in previous chapters.
````

### PDF page 351 · book page 329 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=351|View original page]]

### PDF page 352 · book page 330 · b01

````text
330
Chapter 13: Policy Gradient Methods
````

### PDF page 352 · book page 330 · b02

````text
Because REINFORCE is a Monte Carlo method for learning the policy parameter, ✓,
it seems natural to also use a Monte Carlo method to learn the state-value weights, w.
A complete pseudocode algorithm for REINFORCE with baseline using such a learned
state-value function as the baseline is given in the box below.
````

### PDF page 352 · book page 330 · b03

````text
REINFORCE with Baseline (episodic), for estimating ⇡✓⇡⇡⇤
````

### PDF page 352 · book page 330 · b04

````text
Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
Input: a di↵erentiable state-value function parameterization ˆv(s,w)
Algorithm parameters: step sizes ↵✓> 0, ↵w > 0
Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
````

### PDF page 352 · book page 330 · b05

````text
Loop forever (for each episode):
````

### PDF page 352 · book page 330 · b06

````text
Generate an episode S0, A0, R1, . . . , ST −1, AT −1, RT , following ⇡(·|·, ✓)
Loop for each step of the episode t = 0, 1, . . . , T −1:
````

### PDF page 352 · book page 330 · b07

````text
G PT
````

### PDF page 352 · book page 330 · b08

````text
k=t+1 γk−t−1Rk
(Gt)
δ G −ˆv(St,w)
w w + ↵wδrˆv(St,w)
✓ ✓+ ↵✓γtδr ln ⇡(At|St, ✓)
````

### PDF page 352 · book page 330 · b09

````text
This algorithm has two step sizes, denoted ↵✓and ↵w (where ↵✓is the ↵in (13.11)).
Choosing the step size for values (here ↵w) is relatively easy; in the linear case we have
rules of thumb for setting it, such as ↵w = 0.1/E
````

### PDF page 352 · book page 330 · b10

````text
µ
````

### PDF page 352 · book page 330 · b11

````text
krˆv(St,w)k2
````

### PDF page 352 · book page 330 · b12

````text
⇥
````

### PDF page 352 · book page 330 · b13

````text
⇤
````

### PDF page 352 · book page 330 · b14

````text
(see Section 9.6). It is
much less clear how to set the step size for the policy parameters, ↵✓, whose best value
depends on the range of variation of the rewards and on the policy parameterization.
````

### PDF page 352 · book page 330 · b15

````text
↵✓= 2−9, ↵w = 2−6
````

### PDF page 352 · book page 330 · b16

````text
REINFORCE with baseline
````

### PDF page 352 · book page 330 · b17

````text
-10
v⇤(s0)
````

### PDF page 352 · book page 330 · b18

````text
↵= 2−9
````

### PDF page 352 · book page 330 · b19

````text
-20
````

### PDF page 352 · book page 330 · b20

````text
REINFORCE
````

### PDF page 352 · book page 330 · b21

````text
↵= 2−13
````

### PDF page 352 · book page 330 · b22

````text
-40
````

### PDF page 352 · book page 330 · b23

````text
G0
````

### PDF page 352 · book page 330 · b24

````text
Total reward
````

### PDF page 352 · book page 330 · b25

````text
on episode
averaged over 100 runs
````

### PDF page 352 · book page 330 · b26

````text
-60
````

### PDF page 352 · book page 330 · b27

````text
-80
````

### PDF page 352 · book page 330 · b28

````text
-90
````

### PDF page 352 · book page 330 · b29

````text
1000
800
600
400
200
1
````

### PDF page 352 · book page 330 · b30

````text
Episode
````

### PDF page 352 · book page 330 · b31

````text
Figure 13.2: Adding a baseline to REINFORCE can make it learn much faster, as illus-
trated here on the short-corridor gridworld (Example 13.1). The step size used here for plain
REINFORCE is that at which it performs best (to the nearest power of two; see Figure 13.1).
````

### PDF page 352 · book page 330 · visual evidence

Page inventory records 1 embedded image placements and 7 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=352|View original page]]

### PDF page 353 · book page 331 · b01

````text
13.5. Actor–Critic Methods
331
````

### PDF page 353 · book page 331 · b02

````text
Figure 13.2 compares the behavior of REINFORCE with and without a baseline on
the short-corridor gridword (Example 13.1). Here the approximate state-value function
used in the baseline is ˆv(s,w) = w. That is, w is a single component, w.
````

### PDF page 353 · book page 331 · b03

````text
13.5
Actor–Critic Methods
````

### PDF page 353 · book page 331 · b04

````text
In REINFORCE with baseline, the learned state-value function estimates the value of
the ﬁrst state of each state transition. This estimate sets a baseline for the subsequent
return, but is made prior to the transition’s action and thus cannot be used to assess that
action. In actor–critic methods, on the other hand, the state-value function is applied
also to the second state of the transition. The estimated value of the second state, when
discounted and added to the reward, constitutes the one-step return, Gt:t+1, which is a
useful estimate of the actual return and thus is a way of assessing the action. As we have
seen in the TD learning of value functions throughout this book, the one-step return is
often superior to the actual return in terms of its variance and computational congeniality,
even though it introduces bias. We also know how we can ﬂexibly modulate the extent
of the bias with n-step returns and eligibility traces (Chapters 7 and 12). When the
state-value function is used to assess actions in this way it is called a critic, and the
overall policy-gradient method is termed an actor–critic method. Note that the bias in
the gradient estimate is not due to bootstrapping as such; the actor would be biased even
if the critic was learned by a Monte Carlo method.
````

### PDF page 353 · book page 331 · b05

````text
First consider one-step actor–critic methods, the analog of the TD methods introduced
in Chapter 6 such as TD(0), Sarsa(0), and Q-learning. The main appeal of one-step
methods is that they are fully online and incremental, yet avoid the complexities of
eligibility traces. They are a special case of the eligibility trace methods, but easier
to understand. One-step actor–critic methods replace the full return of REINFORCE
(13.11) with the one-step return (and use a learned state-value function as the baseline)
````

### PDF page 353 · book page 331 · b06

````text
as follows:
````

### PDF page 353 · book page 331 · b07

````text
✓t+1 .= ✓t + ↵
````

### PDF page 353 · book page 331 · b08

````text
Gt:t+1 −ˆv(St,w)
````

### PDF page 353 · book page 331 · b09

````text
⇡(At|St, ✓t)
(13.12)
````

### PDF page 353 · book page 331 · b10

````text
⇣
````

### PDF page 353 · book page 331 · b11

````text
⌘r⇡(At|St, ✓t)
````

### PDF page 353 · book page 331 · b12

````text
= ✓t + ↵
````

### PDF page 353 · book page 331 · b13

````text
Rt+1 + γˆv(St+1,w) −ˆv(St,w)
````

### PDF page 353 · book page 331 · b14

````text
⇡(At|St, ✓t)
(13.13)
````

### PDF page 353 · book page 331 · b15

````text
⇣
````

### PDF page 353 · book page 331 · b16

````text
⌘r⇡(At|St, ✓t)
````

### PDF page 353 · book page 331 · b17

````text
r⇡(At|St, ✓t)
````

### PDF page 353 · book page 331 · b18

````text
= ✓t + ↵δt
````

### PDF page 353 · book page 331 · b19

````text
⇡(At|St, ✓t) .
(13.14)
````

### PDF page 353 · book page 331 · b20

````text
The natural state-value-function learning method to pair with this is semi-gradient TD(0).
Pseudocode for the complete algorithm is given in the box at the top of the next page.
Note that it is now a fully online, incremental algorithm, with states, actions, and rewards
processed as they occur and then never revisited.
````

### PDF page 353 · book page 331 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=353|View original page]]

### PDF page 354 · book page 332 · b01

````text
332
Chapter 13: Policy Gradient Methods
````

### PDF page 354 · book page 332 · b02

````text
One-step Actor–Critic (episodic), for estimating ⇡✓⇡⇡⇤
````

### PDF page 354 · book page 332 · b03

````text
Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
Input: a di↵erentiable state-value function parameterization ˆv(s,w)
Parameters: step sizes ↵✓> 0, ↵w > 0
Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
Loop forever (for each episode):
````

### PDF page 354 · book page 332 · b04

````text
Initialize S (ﬁrst state of episode)
I 1
Loop while S is not terminal (for each time step):
````

### PDF page 354 · book page 332 · b05

````text
A ⇠⇡(·|S, ✓)
Take action A, observe S0, R
δ R + γ ˆv(S0,w) −ˆv(S,w)
(if S0 is terminal, then ˆv(S0,w) .= 0)
w w + ↵wδrˆv(S,w)
✓ ✓+ ↵✓I δr ln ⇡(A|S, ✓)
I γI
S S0
````

### PDF page 354 · book page 332 · b06

````text
The generalizations to the forward view of n-step methods and then to a λ-return
algorithm are straightforward. The one-step return in (13.12) is merely replaced by Gt:t+n
or Gλ
````

### PDF page 354 · book page 332 · b07

````text
t respectively. The backward view of the λ-return algorithm is also straightforward,
using separate eligibility traces for the actor and critic, each after the patterns in
Chapter 12. Pseudocode for the complete algorithm is given in the box below.
````

### PDF page 354 · book page 332 · b08

````text
Actor–Critic with Eligibility Traces (episodic), for estimating ⇡✓⇡⇡⇤
````

### PDF page 354 · book page 332 · b09

````text
Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
Input: a di↵erentiable state-value function parameterization ˆv(s,w)
Parameters: trace-decay rates λ✓2 [0, 1], λw 2 [0, 1]; step sizes ↵✓> 0, ↵w > 0
Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
Loop forever (for each episode):
````

### PDF page 354 · book page 332 · b10

````text
Initialize S (ﬁrst state of episode)
z✓ 0 (d0-component eligibility trace vector)
zw 0 (d-component eligibility trace vector)
I 1
Loop while S is not terminal (for each time step):
````

### PDF page 354 · book page 332 · b11

````text
A ⇠⇡(·|S, ✓)
Take action A, observe S0, R
δ R + γ ˆv(S0,w) −ˆv(S,w)
(if S0 is terminal, then ˆv(S0,w) .= 0)
zw γλwzw + rˆv(S,w)
z✓ γλ✓z✓+ I r ln ⇡(A|S, ✓)
w w + ↵wδzw
````

### PDF page 354 · book page 332 · b12

````text
✓ ✓+ ↵✓δz✓
````

### PDF page 354 · book page 332 · b13

````text
I γI
S S0
````

### PDF page 354 · book page 332 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=354|View original page]]

### PDF page 355 · book page 333 · b01

````text
13.6. Policy Gradient for Continuing Problems
333
````

### PDF page 355 · book page 333 · b02

````text
13.6
Policy Gradient for Continuing Problems
````

### PDF page 355 · book page 333 · b03

````text
As discussed in Section 10.3, for continuing problems without episode boundaries we need
to deﬁne performance in terms of the average rate of reward per time step:
````

### PDF page 355 · book page 333 · b04

````text
J(✓) .= r(⇡) .= lim
````

### PDF page 355 · book page 333 · b05

````text
1
h
````

### PDF page 355 · book page 333 · b06

````text
E[Rt | S0, A0:t−1 ⇠⇡]
(13.15)
````

### PDF page 355 · book page 333 · b07

````text
h!1
````

### PDF page 355 · book page 333 · b08

````text
t=1
````

### PDF page 355 · book page 333 · b09

````text
h
X
````

### PDF page 355 · book page 333 · b10

````text
= lim
````

### PDF page 355 · book page 333 · b11

````text
t!1 E[Rt | S0, A0:t−1 ⇠⇡]
````

### PDF page 355 · book page 333 · b12

````text
=
````

### PDF page 355 · book page 333 · b13

````text
µ(s)
````

### PDF page 355 · book page 333 · b14

````text
⇡(a|s)
````

### PDF page 355 · book page 333 · b15

````text
p(s0, r|s, a)r,
````

### PDF page 355 · book page 333 · b16

````text
s
````

### PDF page 355 · book page 333 · b17

````text
a
````

### PDF page 355 · book page 333 · b18

````text
s0,r
````

### PDF page 355 · book page 333 · b19

````text
X
````

### PDF page 355 · book page 333 · b20

````text
X
````

### PDF page 355 · book page 333 · b21

````text
X
````

### PDF page 355 · book page 333 · b22

````text
where µ is the steady-state distribution under ⇡, µ(s) .= limt!1 Pr{St =s|A0:t ⇠⇡},
which is assumed to exist and to be independent of S0 (an ergodicity assumption).
Remember that this is the special distribution under which, if you select actions according
to ⇡, you remain in the same distribution:
````

### PDF page 355 · book page 333 · b23

````text
µ(s)
````

### PDF page 355 · book page 333 · b24

````text
⇡(a|s, ✓)p(s0|s, a) = µ(s0), for all s0 2 S.
(13.16)
````

### PDF page 355 · book page 333 · b25

````text
s
````

### PDF page 355 · book page 333 · b26

````text
a
````

### PDF page 355 · book page 333 · b27

````text
X
````

### PDF page 355 · book page 333 · b28

````text
X
````

### PDF page 355 · book page 333 · b29

````text
Complete pseudocode for the actor–critic algorithm in the continuing case (backward
view) is given in the box below.
````

### PDF page 355 · book page 333 · b30

````text
Actor–Critic with Eligibility Traces (continuing), for estimating ⇡✓⇡⇡⇤
````

### PDF page 355 · book page 333 · b31

````text
Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
Input: a di↵erentiable state-value function parameterization ˆv(s,w)
Algorithm parameters: λw 2 [0, 1], λ✓2 [0, 1], ↵w > 0, ↵✓> 0, ↵¯
R > 0
Initialize ¯R 2 R (e.g., to 0)
Initialize state-value weights w 2 Rd and policy parameter ✓2 Rd0 (e.g., to 0)
Initialize S 2 S (e.g., to s0)
````

### PDF page 355 · book page 333 · b32

````text
zw 0 (d-component eligibility trace vector)
z✓ 0 (d0-component eligibility trace vector)
Loop forever (for each time step):
````

### PDF page 355 · book page 333 · b33

````text
A ⇠⇡(·|S, ✓)
Take action A, observe S0, R
δ R −¯R + ˆv(S0,w) −ˆv(S,w)
````

### PDF page 355 · book page 333 · b34

````text
¯R ¯R + ↵¯
Rδ
zw λwzw + rˆv(S,w)
z✓ λ✓z✓+ r ln ⇡(A|S, ✓)
w w + ↵wδzw
````

### PDF page 355 · book page 333 · b35

````text
✓ ✓+ ↵✓δz✓
````

### PDF page 355 · book page 333 · b36

````text
S S0
````

### PDF page 355 · book page 333 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=355|View original page]]

### PDF page 356 · book page 334 · b01

````text
334
Chapter 13: Policy Gradient Methods
````

### PDF page 356 · book page 334 · b02

````text
Naturally, in the continuing case, we deﬁne values, v⇡(s) .= E⇡[Gt|St =s] and q⇡(s, a) .=
E⇡[Gt|St =s, At =a], with respect to the di↵erential return:
````

### PDF page 356 · book page 334 · b03

````text
Gt
.= Rt+1 −r(⇡) + Rt+2 −r(⇡) + Rt+3 −r(⇡) + · · · .
(13.17)
````

### PDF page 356 · book page 334 · b04

````text
With these alternate deﬁnitions, the policy gradient theorem as given for the episodic
````

### PDF page 356 · book page 334 · b05

````text
case (13.5) remains true for the continuing case. A proof is given in the box on the next
page. The forward and backward view equations also remain the same.
````

### PDF page 356 · book page 334 · b06

````text
Proof of the Policy Gradient Theorem (continuing case)
````

### PDF page 356 · book page 334 · b07

````text
The proof of the policy gradient theorem for the continuing case begins similarly
to the episodic case. Again we leave it implicit in all cases that ⇡is a function
of ✓and that the gradients are with respect to ✓. Recall that in the continuing
case J(✓) = r(⇡) (13.15) and that v⇡and q⇡denote values with respect to the
di↵erential return (13.17). The gradient of the state-value function can be written,
for any s 2 S, as
````

### PDF page 356 · book page 334 · b08

````text
rv⇡(s) = r
````

### PDF page 356 · book page 334 · b09

````text
⇡(a|s)q⇡(s, a)
````

### PDF page 356 · book page 334 · b10

````text
,
for all s 2 S
(Exercise 3.18)
````

### PDF page 356 · book page 334 · b11

````text
#
````

### PDF page 356 · book page 334 · b12

````text
a
````

### PDF page 356 · book page 334 · b13

````text
"X
````

### PDF page 356 · book page 334 · b14

````text
=
````

### PDF page 356 · book page 334 · b15

````text
(product rule of calculus)
````

### PDF page 356 · book page 334 · b16

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)rq⇡(s, a)
````

### PDF page 356 · book page 334 · b17

````text
a
````

### PDF page 356 · book page 334 · b18

````text
h
````

### PDF page 356 · book page 334 · b19

````text
i
````

### PDF page 356 · book page 334 · b20

````text
X
````

### PDF page 356 · book page 334 · b21

````text
=
````

### PDF page 356 · book page 334 · b22

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)r
````

### PDF page 356 · book page 334 · b23

````text
p(s0, r|s, a)
````

### PDF page 356 · book page 334 · b24

````text
r −r(✓) + v⇡(s0)
````

### PDF page 356 · book page 334 · b25

````text
a
````

### PDF page 356 · book page 334 · b26

````text
s0,r
````

### PDF page 356 · book page 334 · b27

````text
h
````

### PDF page 356 · book page 334 · b28

````text
X
````

### PDF page 356 · book page 334 · b29

````text
X
````

### PDF page 356 · book page 334 · b30

````text
#
````

### PDF page 356 · book page 334 · b31

````text
$i
````

### PDF page 356 · book page 334 · b32

````text
=
````

### PDF page 356 · book page 334 · b33

````text
.
````

### PDF page 356 · book page 334 · b34

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)
````

### PDF page 356 · book page 334 · b35

````text
−rr(✓) +
````

### PDF page 356 · book page 334 · b36

````text
p(s0|s, a)rv⇡(s0)
````

### PDF page 356 · book page 334 · b37

````text
a
````

### PDF page 356 · book page 334 · b38

````text
s0
````

### PDF page 356 · book page 334 · b39

````text
h
````

### PDF page 356 · book page 334 · b40

````text
X
````

### PDF page 356 · book page 334 · b41

````text
X
````

### PDF page 356 · book page 334 · b42

````text
⇥
````

### PDF page 356 · book page 334 · b43

````text
⇤i
````

### PDF page 356 · book page 334 · b44

````text
After re-arranging terms, we obtain
````

### PDF page 356 · book page 334 · b45

````text
rr(✓) =
````

### PDF page 356 · book page 334 · b46

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)
````

### PDF page 356 · book page 334 · b47

````text
p(s0|s, a)rv⇡(s0)
````

### PDF page 356 · book page 334 · b48

````text
−rv⇡(s).
````

### PDF page 356 · book page 334 · b49

````text
a
````

### PDF page 356 · book page 334 · b50

````text
s0
````

### PDF page 356 · book page 334 · b51

````text
h
````

### PDF page 356 · book page 334 · b52

````text
i
````

### PDF page 356 · book page 334 · b53

````text
X
````

### PDF page 356 · book page 334 · b54

````text
X
````

### PDF page 356 · book page 334 · b55

````text
s µ(s) = 1):
````

### PDF page 356 · book page 334 · b56

````text
Notice that the left-hand side can be written rJ(✓), and that it does not depend
on s. Thus the right-hand side does not depend on s either, and we can safely sum
it over all s 2 S, weighted by µ(s), without changing it (because P
````

### PDF page 356 · book page 334 · b57

````text
µ(s)
````

### PDF page 356 · book page 334 · b58

````text
rJ(✓) =
````

### PDF page 356 · book page 334 · b59

````text
r⇡(a|s)q⇡(s, a) + ⇡(a|s)
````

### PDF page 356 · book page 334 · b60

````text
p(s0|s, a)rv⇡(s0)
````

### PDF page 356 · book page 334 · b61

````text
−rv⇡(s)
````

### PDF page 356 · book page 334 · b62

````text
!
````

### PDF page 356 · book page 334 · b63

````text
s
````

### PDF page 356 · book page 334 · b64

````text
a
````

### PDF page 356 · book page 334 · b65

````text
s0
````

### PDF page 356 · book page 334 · b66

````text
h
````

### PDF page 356 · book page 334 · b67

````text
i
````

### PDF page 356 · book page 334 · b68

````text
X
````

### PDF page 356 · book page 334 · b69

````text
 X
````

### PDF page 356 · book page 334 · b70

````text
X
````

### PDF page 356 · book page 334 · b71

````text
=
````

### PDF page 356 · book page 334 · b72

````text
µ(s)
````

### PDF page 356 · book page 334 · b73

````text
r⇡(a|s)q⇡(s, a)
````

### PDF page 356 · book page 334 · b74

````text
s
````

### PDF page 356 · book page 334 · b75

````text
a
````

### PDF page 356 · book page 334 · b76

````text
X
````

### PDF page 356 · book page 334 · b77

````text
X
````

### PDF page 356 · book page 334 · b78

````text
+
````

### PDF page 356 · book page 334 · b79

````text
µ(s)
````

### PDF page 356 · book page 334 · b80

````text
⇡(a|s)
````

### PDF page 356 · book page 334 · b81

````text
p(s0|s, a)rv⇡(s0) −
````

### PDF page 356 · book page 334 · b82

````text
µ(s)rv⇡(s)
````

### PDF page 356 · book page 334 · b83

````text
s
````

### PDF page 356 · book page 334 · b84

````text
a
````

### PDF page 356 · book page 334 · b85

````text
s
````

### PDF page 356 · book page 334 · b86

````text
s0
````

### PDF page 356 · book page 334 · b87

````text
X
````

### PDF page 356 · book page 334 · b88

````text
X
````

### PDF page 356 · book page 334 · b89

````text
X
````

### PDF page 356 · book page 334 · b90

````text
X
````

### PDF page 356 · book page 334 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=356|View original page]]

### PDF page 357 · book page 335 · b01

````text
13.7. Policy Parameterization for Continuous Actions
335
````

### PDF page 357 · book page 335 · b02

````text
=
````

### PDF page 357 · book page 335 · b03

````text
µ(s)
````

### PDF page 357 · book page 335 · b04

````text
r⇡(a|s)q⇡(s, a)
````

### PDF page 357 · book page 335 · b05

````text
s
````

### PDF page 357 · book page 335 · b06

````text
a
````

### PDF page 357 · book page 335 · b07

````text
X
````

### PDF page 357 · book page 335 · b08

````text
X
````

### PDF page 357 · book page 335 · b09

````text
+
````

### PDF page 357 · book page 335 · b10

````text
µ(s)
````

### PDF page 357 · book page 335 · b11

````text
⇡(a|s)p(s0|s, a)
````

### PDF page 357 · book page 335 · b12

````text
rv⇡(s0) −
````

### PDF page 357 · book page 335 · b13

````text
µ(s)rv⇡(s)
````

### PDF page 357 · book page 335 · b14

````text
s
````

### PDF page 357 · book page 335 · b15

````text
a
````

### PDF page 357 · book page 335 · b16

````text
s
````

### PDF page 357 · book page 335 · b17

````text
s0
````

### PDF page 357 · book page 335 · b18

````text
X
````

### PDF page 357 · book page 335 · b19

````text
X
````

### PDF page 357 · book page 335 · b20

````text
X
````

### PDF page 357 · book page 335 · b21

````text
X
````

### PDF page 357 · book page 335 · b22

````text
=
````

### PDF page 357 · book page 335 · b23

````text
µ(s)
````

### PDF page 357 · book page 335 · b24

````text
|
{z
}
µ(s0) (13.16)
````

### PDF page 357 · book page 335 · b25

````text
r⇡(a|s)q⇡(s, a) +
````

### PDF page 357 · book page 335 · b26

````text
µ(s0)rv⇡(s0) −
````

### PDF page 357 · book page 335 · b27

````text
µ(s)rv⇡(s)
````

### PDF page 357 · book page 335 · b28

````text
s
````

### PDF page 357 · book page 335 · b29

````text
a
````

### PDF page 357 · book page 335 · b30

````text
s
````

### PDF page 357 · book page 335 · b31

````text
s0
````

### PDF page 357 · book page 335 · b32

````text
X
````

### PDF page 357 · book page 335 · b33

````text
X
````

### PDF page 357 · book page 335 · b34

````text
X
````

### PDF page 357 · book page 335 · b35

````text
X
````

### PDF page 357 · book page 335 · b36

````text
=
````

### PDF page 357 · book page 335 · b37

````text
µ(s)
````

### PDF page 357 · book page 335 · b38

````text
r⇡(a|s)q⇡(s, a).
Q.E.D.
````

### PDF page 357 · book page 335 · b39

````text
s
````

### PDF page 357 · book page 335 · b40

````text
a
````

### PDF page 357 · book page 335 · b41

````text
X
````

### PDF page 357 · book page 335 · b42

````text
X
````

### PDF page 357 · book page 335 · b43

````text
13.7
Policy Parameterization for Continuous Actions
````

### PDF page 357 · book page 335 · b44

````text
Policy-based methods o↵er practical ways of dealing with large action spaces, even
continuous spaces with an inﬁnite number of actions. Instead of computing learned
probabilities for each of the many actions, we instead learn statistics of the probability
distribution. For example, the action set might be the real numbers, with actions chosen
from a normal (Gaussian) distribution.
````

### PDF page 357 · book page 335 · b45

````text
The probability density function for the normal distribution is conventionally written
````

### PDF page 357 · book page 335 · b46

````text
,
(13.18)
````

### PDF page 357 · book page 335 · b47

````text
p
````

### PDF page 357 · book page 335 · b48

````text
2σ2
````

### PDF page 357 · book page 335 · b49

````text
−(x −µ)2
````

### PDF page 357 · book page 335 · b50

````text
p(x) .=
1
σ
````

### PDF page 357 · book page 335 · b51

````text
2⇡exp
✓
````

### PDF page 357 · book page 335 · b52

````text
◆
````

### PDF page 357 · book page 335 · b53

````text
1.0
````

### PDF page 357 · book page 335 · b54

````text
0,
µ=
````

### PDF page 357 · book page 335 · b55

````text
2
0.2,
σ =
````

### PDF page 357 · book page 335 · b56

````text
0,
µ=
````

### PDF page 357 · book page 335 · b57

````text
2
1.0,
σ =
````

### PDF page 357 · book page 335 · b58

````text
0.8
````

### PDF page 357 · book page 335 · b59

````text
0,
µ=
````

### PDF page 357 · book page 335 · b60

````text
2
5.0,
σ =
````

### PDF page 357 · book page 335 · b61

````text
−2,
µ=
````

### PDF page 357 · book page 335 · b62

````text
2
0.5,
σ =
````

### PDF page 357 · book page 335 · b63

````text
0.6
````

### PDF page 357 · book page 335 · b64

````text
xp
````

### PDF page 357 · book page 335 · b65

````text
2σ2
````

### PDF page 357 · book page 335 · b66

````text
−(x −µ)2
````

### PDF page 357 · book page 335 · b67

````text
◆
````

### PDF page 357 · book page 335 · b68

````text
✓
````

### PDF page 357 · book page 335 · b69

````text
0.4
````

### PDF page 357 · book page 335 · b70

````text
0.2
````

### PDF page 357 · book page 335 · b71

````text
0.0
````

### PDF page 357 · book page 335 · b72

````text
−1
0
2
4
−2
−4
````

### PDF page 357 · book page 335 · b73

````text
−5
−3
1
3
5
x
````

### PDF page 357 · book page 335 · b74

````text
where µ and σ here are the mean and stan-
dard deviation of the normal distribution,
and of course ⇡here is just the number
⇡⇡3.14159. The probability density func-
tions for several di↵erent means and stan-
dard deviations are shown to the right. The
value p(x) is the density of the probability
at x, not the probability. It can be greater
than 1; it is the total area under p(x) that
must sum to 1. In general, one can take
the integral under p(x) for any range of x
values to get the probability of x falling
within that range.
````

### PDF page 357 · book page 335 · b75

````text
To produce a policy parameterization, the policy can be deﬁned as the normal proba-
bility density over a real-valued scalar action, with mean and standard deviation given
by parametric function approximators that depend on the state. That is,
````

### PDF page 357 · book page 335 · b76

````text
,
(13.19)
````

### PDF page 357 · book page 335 · b77

````text
p
````

### PDF page 357 · book page 335 · b78

````text
2σ(s, ✓)2
````

### PDF page 357 · book page 335 · b79

````text
−(a −µ(s, ✓))2
````

### PDF page 357 · book page 335 · b80

````text
⇡(a|s, ✓) .=
1
σ(s, ✓)
````

### PDF page 357 · book page 335 · b81

````text
2⇡exp
✓
````

### PDF page 357 · book page 335 · b82

````text
◆
````

### PDF page 357 · book page 335 · b83

````text
where µ : S⇥Rd0 ! R and σ : S⇥Rd0 ! R+ are two parameterized function approximators.
````

### PDF page 357 · book page 335 · visual evidence

Page inventory records 0 embedded image placements and 167 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=357|View original page]]

### PDF page 358 · book page 336 · b01

````text
336
Chapter 13: Policy Gradient Methods
````

### PDF page 358 · book page 336 · b02

````text
To complete the example we need only give a form for these approximators. For this we
divide the policy’s parameter vector into two parts, ✓= [✓µ, ✓σ]>, one part to be used
for the approximation of the mean and one part for the approximation of the standard
deviation. The mean can be approximated as a linear function. The standard deviation
must always be positive and is better approximated as the exponential of a linear function.
Thus
````

### PDF page 358 · book page 336 · b03

````text
,
(13.20)
````

### PDF page 358 · book page 336 · b04

````text
µ(s, ✓) .= ✓µ
````

### PDF page 358 · book page 336 · b05

````text
>xµ(s)
and
σ(s, ✓) .= exp
````

### PDF page 358 · book page 336 · b06

````text
✓σ
````

### PDF page 358 · book page 336 · b07

````text
>xσ(s)
````

### PDF page 358 · book page 336 · b08

````text
⇣
````

### PDF page 358 · book page 336 · b09

````text
⌘
````

### PDF page 358 · book page 336 · b10

````text
where xµ(s) and xσ(s) are state feature vectors perhaps constructed by one of the methods
described in Section 9.5. With these deﬁnitions, all the algorithms described in the rest
of this chapter can be applied to learn to select real-valued actions.
````

### PDF page 358 · book page 336 · b11

````text
Exercise 13.4 Show that for the Gaussian policy parameterization (Equations 13.19 and
13.20) the eligibility vector has the following two parts:
````

### PDF page 358 · book page 336 · b12

````text
xµ(s), and
````

### PDF page 358 · book page 336 · b13

````text
r ln ⇡(a|s, ✓µ) = r⇡(a|s, ✓µ)
````

### PDF page 358 · book page 336 · b14

````text
a −µ(s, ✓)
````

### PDF page 358 · book page 336 · b15

````text
⇡(a|s, ✓)
=
1
σ(s, ✓)2
````

### PDF page 358 · book page 336 · b16

````text
#
````

### PDF page 358 · book page 336 · b17

````text
$
````

### PDF page 358 · book page 336 · b18

````text
a −µ(s, ✓)
````

### PDF page 358 · book page 336 · b19

````text
xσ(s).
⇤
````

### PDF page 358 · book page 336 · b20

````text
r ln ⇡(a|s, ✓σ) = r⇡(a|s, ✓σ)
````

### PDF page 358 · book page 336 · b21

````text
σ(s, ✓)2
−1
````

### PDF page 358 · book page 336 · b22

````text
!
````

### PDF page 358 · book page 336 · b23

````text
 #
````

### PDF page 358 · book page 336 · b24

````text
$2
````

### PDF page 358 · book page 336 · b25

````text
⇡(a|s, ✓)
=
````

### PDF page 358 · book page 336 · b26

````text
Exercise 13.5 A Bernoulli-logistic unit is a stochastic neuron-like unit used in some ANNs
(Section 9.7). Its input at time t is a feature vector x(St); its output, At, is a random
````

### PDF page 358 · book page 336 · b27

````text
variable having two values, 0 and 1, with Pr{At = 1} = Pt and Pr{At = 0} = 1 −Pt (the
Bernoulli distribution). Let h(s, 0, ✓) and h(s, 1, ✓) be the preferences in state s for the
unit’s two actions given policy parameter ✓. Assume that the di↵erence between the
action preferences is given by a weighted sum of the unit’s input vector, that is, assume
that h(s, 1, ✓) −h(s, 0, ✓) = ✓>x(s), where ✓is the unit’s weight vector.
````

### PDF page 358 · book page 336 · b28

````text
(a) Show that if the exponential soft-max distribution (13.2) is used to convert action
````

### PDF page 358 · book page 336 · b29

````text
preferences to policies, then Pt = ⇡(1|St, ✓t) = 1/(1 + exp(−✓>
````

### PDF page 358 · book page 336 · b30

````text
t x(St))) (the logistic
function).
````

### PDF page 358 · book page 336 · b31

````text
(b) What is the Monte-Carlo REINFORCE update of ✓t to ✓t+1 upon receipt of return
````

### PDF page 358 · book page 336 · b32

````text
Gt?
````

### PDF page 358 · book page 336 · b33

````text
(c) Express the eligibility r ln ⇡(a|s, ✓) for a Bernoulli-logistic unit, in terms of a, x(s),
````

### PDF page 358 · book page 336 · b34

````text
and ⇡(a|s, ✓) by calculating the gradient.
````

### PDF page 358 · book page 336 · b35

````text
Hint for part (c): Deﬁne P = ⇡(1|s, ✓) and compute the derivative of the logarithm, for
each action, using the chain rule on P. Combine the two results into one expression that
depends on a and P, and then use the chain rule again, this time on ✓>x(s), noting that
the derivative of the logistic function f(x) = 1/(1 + e−x) is f(x)(1 −f(x)).
⇤
````

### PDF page 358 · book page 336 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=358|View original page]]

### PDF page 359 · book page 337 · b01

````text
13.8. Summary
337
````

### PDF page 359 · book page 337 · b02

````text
13.8
Summary
````

### PDF page 359 · book page 337 · b03

````text
Prior to this chapter, this book focused on action-value methods—meaning methods that
learn action values and then use them to determine action selections. In this chapter, on
the other hand, we considered methods that learn a parameterized policy that enables
actions to be taken without consulting action-value estimates. In particular, we have
considered policy-gradient methods—meaning methods that update the policy parameter
on each step in the direction of an estimate of the gradient of performance with respect
to the policy parameter.
````

### PDF page 359 · book page 337 · b04

````text
Methods that learn and store a policy parameter have many advantages. They can
learn speciﬁc probabilities for taking the actions. They can learn appropriate levels
of exploration and approach deterministic policies asymptotically. They can naturally
handle continuous action spaces. All these things are easy for policy-based methods but
awkward or impossible for "-greedy methods and for action-value methods in general. In
addition, on some problems the policy is just simpler to represent parametrically than
the value function; these problems are more suited to parameterized policy methods.
````

### PDF page 359 · book page 337 · b05

````text
Parameterized policy methods also have an important theoretical advantage over
action-value methods in the form of the policy gradient theorem, which gives an exact
formula for how performance is a↵ected by the policy parameter that does not involve
derivatives of the state distribution. This theorem provides a theoretical foundation for
all policy gradient methods.
````

### PDF page 359 · book page 337 · b06

````text
The REINFORCE method follows directly from the policy gradient theorem. Adding
a state-value function as a baseline reduces REINFORCE’s variance without introducing
bias. If the state-value function is also used to assess—or criticize—the policy’s action
selections, then the value function is called a critic and the policy is called an actor;
the overall method is called an actor–critic method. The critic introduces bias into the
actor’s gradient estimates, but is often desirable for the same reason that bootstrapping
TD methods are often superior to Monte Carlo methods (substantially reduced variance).
````

### PDF page 359 · book page 337 · b07

````text
Overall, policy-gradient methods provide a signiﬁcantly di↵erent set of strengths and
weaknesses than action-value methods. Today they are less well understood in some
respects, but a subject of excitement and ongoing research.
````

### PDF page 359 · book page 337 · b08

````text
Bibliographical and Historical Remarks
````

### PDF page 359 · book page 337 · b09

````text
Methods that we now see as related to policy gradients were actually some of the earliest
to be studied in reinforcement learning (Witten, 1977; Barto, Sutton, and Anderson,
1983; Sutton, 1984; Williams, 1987, 1992) and in predecessor ﬁelds (see Phansalkar
and Thathachar, 1995). They were largely supplanted in the 1990s by the action-value
methods that are the focus of the other chapters of this book. In recent years, however,
attention has returned to actor–critic methods and to policy-gradient methods in general.
Among the further developments beyond what we cover here are natural-gradient methods
(Amari, 1998; Kakade, 2002, Peters, Vijayakumar and Schaal, 2005; Peters and Schaal,
````

### PDF page 359 · book page 337 · b10

````text
2008; Park, Kim and Kang, 2005; Bhatnagar, Sutton, Ghavamzadeh and Lee, 2009; see
Grondman, Busoniu, Lopes and Babuska, 2012), deterministic policy-gradient methods
````

### PDF page 359 · book page 337 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=359|View original page]]

### PDF page 360 · book page 338 · b01

````text
338
Chapter 13: Policy Gradient Methods
````

### PDF page 360 · book page 338 · b02

````text
(Silver et al., 2014), o↵-policy policy-gradient methods (Degris, White, and Sutton, 2012;
````

### PDF page 360 · book page 338 · b03

````text
Maei, 2018), and entropy regularization (see Schulman, Chen, and Abbeel, 2017). Major
applications include acrobatic helicopter autopilots and AlphaGo (Section 16.6).
````

### PDF page 360 · book page 338 · b04

````text
Our presentation in this chapter is based primarily on that by Sutton, McAllester,
Singh, and Mansour (2000), who introduced the term “policy gradient methods.” A
useful overview is provided by Bhatnagar et al. (2009). One of the earliest related works
is by Aleksandrov, Sysoyev, and Shemeneva (1968). Thomas (2014) ﬁrst realized that
the factor of γt, as speciﬁed in the boxed algorithms of this chapter, was needed in the
case of discounted episodic problems.
````

### PDF page 360 · book page 338 · b05

````text
13.1
Example 13.1 and the results with it in this chapter were developed with Eric
Graves.
````

### PDF page 360 · book page 338 · b06

````text
13.2
The policy gradient theorem here and on page 334 was ﬁrst obtained by Marbach
and Tsitsiklis (1998, 2001) and then independently by Sutton et al. (2000). A
similar expression was obtained by Cao and Chen (1997). Other early results
are due to Konda and Tsitsiklis (2000, 2003), Baxter and Bartlett (2001), and
Baxter, Bartlett, and Weaver (2001). Some additional results are developed by
Sutton, Singh, and McAllester (2000).
````

### PDF page 360 · book page 338 · b07

````text
13.3
REINFORCE is due to Williams (1987, 1992). Phansalkar and Thathachar
(1995) proved both local and global convergence theorems for modiﬁed versions
````

### PDF page 360 · book page 338 · b08

````text
of REINFORCE algorithms.
````

### PDF page 360 · book page 338 · b09

````text
The all-actions algorithm was ﬁrst presented in an unpublished but widely
circulated incomplete paper (Sutton, Singh, and McAllester, 2000) and then
developed further by Ciosek and Whiteson (2017, 2018), who termed it “expected
policy gradients,” and by Asadi, Allen, Roderick, Mohamed, Konidaris, and
Littman (2017), who called it “mean actor critic.”
````

### PDF page 360 · book page 338 · b10

````text
13.4
The baseline was introduced in Williams’s (1987, 1992) original work. Greensmith,
Bartlett, and Baxter (2004) analyzed an arguably better baseline (see Dick, 2015).
Thomas and Brunskill (2017) argue that an action-dependent baseline can be
used without incurring bias.
````

### PDF page 360 · book page 338 · b11

````text
13.5–6 Actor–critic methods were among the earliest to be investigated in reinforcement
learning (Witten, 1977; Barto, Sutton, and Anderson, 1983; Sutton, 1984). The
algorithms presented here are based on the work of Degris, White, and Sutton
(2012). Actor–critic methods are sometimes referred to as advantage actor–critic
(“A2C”) methods in the literature.
````

### PDF page 360 · book page 338 · b12

````text
13.7
The ﬁrst to show how continuous actions could be handled this way appears
to have been Williams (1987, 1992). The ﬁgure on page 335 is adapted from
Wikipedia.
````

### PDF page 360 · book page 338 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=360|View original page]]
