# Eligibility Traces

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=309|Original PDF pages 309–342]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Eligibility Traces

### PDF page 309 · book page 287 · b01

````text
Chapter 12
````

### PDF page 309 · book page 287 · b02

````text
Eligibility Traces
````

### PDF page 309 · book page 287 · b03

````text
Eligibility traces are one of the basic mechanisms of reinforcement learning. For example,
in the popular TD(λ) algorithm, the λ refers to the use of an eligibility trace. Almost any
temporal-di↵erence (TD) method, such as Q-learning or Sarsa, can be combined with
eligibility traces to obtain a more general method that may learn more eﬃciently.
````

### PDF page 309 · book page 287 · b04

````text
Eligibility traces unify and generalize TD and Monte Carlo methods. When TD
methods are augmented with eligibility traces, they produce a family of methods spanning
a spectrum that has Monte Carlo methods at one end (λ=1) and one-step TD methods
at the other (λ = 0). In between are intermediate methods that are often better than
either extreme method. Eligibility traces also provide a way of implementing Monte Carlo
methods online and on continuing problems without episodes.
````

### PDF page 309 · book page 287 · b05

````text
Of course, we have already seen one way of unifying TD and Monte Carlo methods: the
n-step TD methods of Chapter 7. What eligibility traces o↵er beyond these is an elegant
````

### PDF page 309 · book page 287 · b06

````text
algorithmic mechanism with signiﬁcant computational advantages. The mechanism is
a short-term memory vector, the eligibility trace zt 2 Rd, that parallels the long-term
weight vector wt 2 Rd. The rough idea is that when a component of wt participates in
producing an estimated value, then the corresponding component of zt is bumped up and
then begins to fade away. Learning will then occur in that component of wt if a nonzero
TD error occurs before the trace falls back to zero. The trace-decay parameter λ 2 [0, 1]
determines the rate at which the trace falls.
````

### PDF page 309 · book page 287 · b07

````text
The primary computational advantage of eligibility traces over n-step methods is that
only a single trace vector is required rather than a store of the last n feature vectors.
Learning also occurs continually and uniformly in time rather than being delayed and
then catching up at the end of the episode. In addition learning can occur and a↵ect
behavior immediately after a state is encountered rather than being delayed n steps.
````

### PDF page 309 · book page 287 · b08

````text
Eligibility traces illustrate that a learning algorithm can sometimes be implemented in
a di↵erent way to obtain computational advantages. Many algorithms are most naturally
formulated and understood as an update of a state’s value based on events that follow
that state over multiple future time steps. For example, Monte Carlo methods (Chapter 5)
update a state based on all the future rewards, and n-step TD methods (Chapter 7)
````

### PDF page 310 · book page 288 · b01

````text
288
Chapter 12: Eligibility Traces
````

### PDF page 310 · book page 288 · b02

````text
update based on the next n rewards and state n steps in the future. Such formulations,
based on looking forward from the updated state, are called forward views. Forward views
are always somewhat complex to implement because the update depends on later things
that are not available at the time. However, as we show in this chapter it is often possible
to achieve nearly the same updates—and sometimes exactly the same updates—with an
algorithm that uses the current TD error, looking backward to recently visited states
using an eligibility trace. These alternate ways of looking at and implementing learning
algorithms are called backward views. Backward views, transformations between forward
views and backward views, and equivalences between them, date back to the introduction
of temporal di↵erence learning but have become much more powerful and sophisticated
since 2014. Here we present the basics of the modern view.
````

### PDF page 310 · book page 288 · b03

````text
As usual, ﬁrst we fully develop the ideas for state values and prediction, then extend
them to action values and control. We develop them ﬁrst for the on-policy case then
extend them to o↵-policy learning. Our treatment pays special attention to the case of
linear function approximation, for which the results with eligibility traces are stronger.
All these results apply also to the tabular and state aggregation cases because these are
special cases of linear function approximation.
````

### PDF page 310 · book page 288 · b04

````text
12.1
The λ-return
````

### PDF page 310 · book page 288 · b05

````text
In Chapter 7 we deﬁned an n-step return as the sum of the ﬁrst n rewards plus the
estimated value of the state reached in n steps, each appropriately discounted (7.1). The
general form of that equation, for any parameterized function approximator, is
````

### PDF page 310 · book page 288 · b06

````text
Gt:t+n .= Rt+1 +γRt+2 +· · ·+γn−1Rt+n +γnˆv(St+n,wt+n−1), 0 t T −n, (12.1)
````

### PDF page 310 · book page 288 · b07

````text
where ˆv(s,w) is the approximate value of state s given weight vector w (Chapter 9), and
T is the time of episode termination, if any. We noted in Chapter 7 that each n-step
return, for n ≥1, is a valid update target for a tabular learning update, just as it is for
an approximate SGD learning update such as (9.7).
````

### PDF page 310 · book page 288 · b08

````text
Now we note that a valid update can be done not just toward any n-step return, but
toward any average of n-step returns for di↵erent ns. For example, an update can be
done toward a target that is half of a two-step return and half of a four-step return:
````

### PDF page 310 · book page 288 · b09

````text
1
2Gt:t+2 + 1
2Gt:t+4. Any set of n-step returns can be averaged in this way, even an inﬁnite
set, as long as the weights on the component returns are positive and sum to 1. The
composite return possesses an error reduction property similar to that of individual n-step
returns (7.3) and thus can be used to construct updates with guaranteed convergence
properties. Averaging produces a substantial new range of algorithms. For example, one
could average one-step and inﬁnite-step returns to obtain another way of interrelating TD
and Monte Carlo methods. In principle, one could even average experience-based updates
with DP updates to get a simple combination of experience-based and model-based
methods (cf. Chapter 8).
````

### PDF page 310 · book page 288 · b10

````text
An update that averages simpler component updates is called a compound update. The
backup diagram for a compound update consists of the backup diagrams for each of the
component updates with a horizontal line above them and the weighting fractions below.
````

### PDF page 310 · book page 288 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=310|View original page]]

### PDF page 311 · book page 289 · b01

````text
12.1. The λ-return
289
````

### PDF page 311 · book page 289 · b02

````text
For example, the compound update for the case mentioned at the start of
this section, mixing half of a two-step return and half of a four-step return,
has the diagram shown to the right. A compound update can only be done
when the longest of its component updates is complete. The update at the
right, for example, could only be done at time t+4 for the estimate formed at
time t. In general one would like to limit the length of the longest component
update because of the corresponding delay in the updates.
````

### PDF page 311 · book page 289 · b03

````text
The TD(λ) algorithm can be understood as one particular way of averaging
n-step updates. This average contains all the n-step updates, each weighted
````

### PDF page 311 · book page 289 · b04

````text
1
2
````

### PDF page 311 · book page 289 · b05

````text
proportionally to λn−1 (where λ 2 [0, 1)), and is normalized by a factor of
1−λ to ensure that the weights sum to 1 (Figure 12.1). The resulting update
is toward a return, called the λ-return, deﬁned in its state-based form by
````

### PDF page 311 · book page 289 · b06

````text
Gλ
````

### PDF page 311 · book page 289 · b07

````text
λn−1Gt:t+n.
(12.2)
````

### PDF page 311 · book page 289 · b08

````text
t
````

### PDF page 311 · book page 289 · b09

````text
.= (1 −λ)
````

### PDF page 311 · book page 289 · b10

````text
n=1
````

### PDF page 311 · book page 289 · b11

````text
1
2
````

### PDF page 311 · book page 289 · b12

````text
1
X
````

### PDF page 311 · book page 289 · b13

````text
Figure 12.2 further illustrates the weighting on the sequence of n-step returns in the
λ-return. The one-step return is given the largest weight, 1 −λ; the two-step return is
given the next largest weight, (1−λ)λ; the three-step return is given the weight (1−λ)λ2;
and so on. The weight fades by λ with each additional step. After a terminal state has
been reached, all subsequent n-step returns are equal to the conventional return, Gt. If
````

### PDF page 311 · book page 289 · b14

````text
TD(λ)
````

### PDF page 311 · book page 289 · b15

````text
St
````

### PDF page 311 · book page 289 · b16

````text
At
````

### PDF page 311 · book page 289 · b17

````text
St+1 Rt+1
````

### PDF page 311 · book page 289 · b18

````text
At+1
````

### PDF page 311 · book page 289 · b19

````text
1 −λ
````

### PDF page 311 · book page 289 · b20

````text
St+2 Rt+2
````

### PDF page 311 · book page 289 · b21

````text
· · ·
````

### PDF page 311 · book page 289 · b22

````text
At+2
````

### PDF page 311 · book page 289 · b23

````text
(1 −λ)λ
````

### PDF page 311 · book page 289 · b24

````text
· · ·
````

### PDF page 311 · book page 289 · b25

````text
AT −1
````

### PDF page 311 · book page 289 · b26

````text
(1 −λ)λ2
````

### PDF page 311 · book page 289 · b27

````text
ST RT
````

### PDF page 311 · book page 289 · b28

````text
= 1
````

### PDF page 311 · book page 289 · b29

````text
· · ·
````

### PDF page 311 · book page 289 · b30

````text
λT −t−1
````

### PDF page 311 · book page 289 · b31

````text
X
````

### PDF page 311 · book page 289 · b32

````text
Figure 12.1: The backup diagram for TD(λ). If λ = 0, then the overall update reduces to its
ﬁrst component, the one-step TD update, whereas if λ = 1, then the overall update reduces to
its last component, the Monte Carlo update.
````

### PDF page 311 · book page 289 · visual evidence

Page inventory records 0 embedded image placements and 189 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=311|View original page]]

### PDF page 312 · book page 290 · b01

````text
290
Chapter 12: Eligibility Traces
````

### PDF page 312 · book page 290 · b02

````text
weight given to
the 3-step return
````

### PDF page 312 · book page 290 · b03

````text
total area = 1
is (1 −λ)λ2
````

### PDF page 312 · book page 290 · b04

````text
decay by "
````

### PDF page 312 · book page 290 · b05

````text
Weight
````

### PDF page 312 · book page 290 · b06

````text
1!"
````

### PDF page 312 · book page 290 · b07

````text
weight given to
actual, final return
````

### PDF page 312 · book page 290 · b08

````text
is λT −t−1
Weighting
````

### PDF page 312 · book page 290 · b09

````text
t
T
Time
````

### PDF page 312 · book page 290 · b10

````text
Figure 12.2: Weighting given in the λ-return to each of the n-step returns.
````

### PDF page 312 · book page 290 · b11

````text
we want, we can separate these post-termination terms from the main sum, yielding
````

### PDF page 312 · book page 290 · b12

````text
Gλ
````

### PDF page 312 · book page 290 · b13

````text
λn−1Gt:t+n
+
λT −t−1Gt,
(12.3)
````

### PDF page 312 · book page 290 · b14

````text
t
=
(1 −λ)
````

### PDF page 312 · book page 290 · b15

````text
n=1
````

### PDF page 312 · book page 290 · b16

````text
T −t−1
X
````

### PDF page 312 · book page 290 · b17

````text
as indicated in the ﬁgures. This equation makes it clearer what happens when λ = 1. In
this case the main sum goes to zero, and the remaining term reduces to the conventional
return. Thus, for λ = 1, updating according to the λ-return is a Monte Carlo algorithm.
On the other hand, if λ = 0, then the λ-return reduces to Gt:t+1, the one-step return.
Thus, for λ = 0, updating according to the λ-return is a one-step TD method.
````

### PDF page 312 · book page 290 · b18

````text
Exercise 12.1 Just as the return can be written recursively in terms of the ﬁrst reward and
````

### PDF page 312 · book page 290 · b19

````text
itself one-step later (3.9), so can the λ-return. Derive the analogous recursive relationship
from (12.2) and (12.1).
⇤
````

### PDF page 312 · book page 290 · b20

````text
Exercise 12.2
The parameter λ characterizes how fast the exponential weighting in
Figure 12.2 falls o↵, and thus how far into the future the λ-return algorithm looks in
determining its update. But a rate factor such as λ is sometimes an awkward way of
characterizing the speed of the decay. For some purposes it is better to specify a time
constant, or half-life. What is the equation relating λ and the half-life, ⌧λ, the time by
which the weighting sequence will have fallen to half of its initial value?
⇤
We are now ready to deﬁne our ﬁrst learning algorithm based on the λ-return: the
o↵-line λ-return algorithm. As an o↵-line algorithm, it makes no changes to the weight
````

### PDF page 312 · book page 290 · b21

````text
vector during the episode. Then, at the end of the episode, a whole sequence of o↵-line
updates are made according to our usual semi-gradient rule, using the λ-return as the
target:
````

### PDF page 312 · book page 290 · b22

````text
Gλ
````

### PDF page 312 · book page 290 · b23

````text
wt+1 .= wt + ↵
````

### PDF page 312 · book page 290 · b24

````text
rˆv(St,wt),
t = 0, . . . , T −1.
(12.4)
````

### PDF page 312 · book page 290 · b25

````text
t −ˆv(St,wt)
````

### PDF page 312 · book page 290 · b26

````text
h
````

### PDF page 312 · book page 290 · b27

````text
i
````

### PDF page 312 · book page 290 · visual evidence

Page inventory records 0 embedded image placements and 33 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=312|View original page]]

### PDF page 313 · book page 291 · b01

````text
12.1. The λ-return
291
````

### PDF page 313 · book page 291 · b02

````text
The λ-return gives us an alternative way of moving smoothly between Monte Carlo
and one-step TD methods that can be compared with the n-step bootstrapping way
developed in Chapter 7. There we assessed e↵ectiveness on a 19-state random walk task
(Example 7.1, page 144). Figure 12.3 shows the performance of the o↵-line λ-return
````

### PDF page 313 · book page 291 · b03

````text
algorithm on this task alongside that of the n-step methods (repeated from Figure 7.2).
The experiment was just as described earlier except that for the λ-return algorithm we
varied λ instead of n. The performance measure used is the estimated root-mean-square
error between the correct and estimated values of each state measured at the end of
the episode, averaged over the ﬁrst 10 episodes and the 19 states. Note that overall
performance of the o↵-line λ-return algorithms is comparable to that of the n-step
algorithms. In both cases we get best performance with an intermediate value of the
bootstrapping parameter, n for n-step methods and λ for the o↵-line λ-return algorithm.
````

### PDF page 313 · book page 291 · b04

````text
n-step TD methods
````

### PDF page 313 · book page 291 · b05

````text
-
````

### PDF page 313 · book page 291 · b06

````text
Offline λ-return algorithm
````

### PDF page 313 · book page 291 · b07

````text
(from Chapter 7)
````

### PDF page 313 · book page 291 · b08

````text
0.55
````

### PDF page 313 · book page 291 · b09

````text
n=32
n=64
128
512
256
0.55
````

### PDF page 313 · book page 291 · b10

````text
0.5
````

### PDF page 313 · book page 291 · b11

````text
0.5
````

### PDF page 313 · book page 291 · b12

````text
λ=.975
λ=.99
λ=1
````

### PDF page 313 · book page 291 · b13

````text
λ=.95
````

### PDF page 313 · book page 291 · b14

````text
RMS error
````

### PDF page 313 · book page 291 · b15

````text
0.45
````

### PDF page 313 · book page 291 · b16

````text
0.45
````

### PDF page 313 · book page 291 · b17

````text
at the end 
of the episode
````

### PDF page 313 · book page 291 · b18

````text
0.4
````

### PDF page 313 · book page 291 · b19

````text
0.4
````

### PDF page 313 · book page 291 · b20

````text
Average
RMS error
over 19 states
````

### PDF page 313 · book page 291 · b21

````text
over the ﬁrst
````

### PDF page 313 · book page 291 · b22

````text
and ﬁrst 10 
````

### PDF page 313 · book page 291 · b23

````text
n=32
````

### PDF page 313 · book page 291 · b24

````text
0.35
````

### PDF page 313 · book page 291 · b25

````text
0.35
````

### PDF page 313 · book page 291 · b26

````text
10 episodes
λ=0
````

### PDF page 313 · book page 291 · b27

````text
episodes
n=1
````

### PDF page 313 · book page 291 · b28

````text
λ=.95
````

### PDF page 313 · book page 291 · b29

````text
n=16
````

### PDF page 313 · book page 291 · b30

````text
0.3
````

### PDF page 313 · book page 291 · b31

````text
0.3
````

### PDF page 313 · book page 291 · b32

````text
n=2
n=4
n=8
````

### PDF page 313 · book page 291 · b33

````text
λ=.4
λ=.8
λ=.9
````

### PDF page 313 · book page 291 · b34

````text
0.25
````

### PDF page 313 · book page 291 · b35

````text
0.25
````

### PDF page 313 · book page 291 · b36

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 313 · book page 291 · b37

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 313 · book page 291 · b38

````text
↵
````

### PDF page 313 · book page 291 · b39

````text
↵
````

### PDF page 313 · book page 291 · b40

````text
Figure 12.3: 19-state Random walk results (Example 7.1): Performance of the o↵-line λ-return
algorithm alongside that of the n-step TD methods. In both case, intermediate values of the
bootstrapping parameter (λ or n) performed best. The results with the o↵-line λ-return algorithm
are slightly better at the best values of ↵and λ, and at high ↵.
````

### PDF page 313 · book page 291 · b41

````text
The approach that we have been taking so far is what we call the theoretical, or
forward, view of a learning algorithm. For each state visited, we look forward in time to
all the future rewards and decide how best to combine them. We might imagine ourselves
riding the stream of states, looking forward from each state to determine its update, as
suggested by Figure 12.4. After looking forward from and updating one state, we move
on to the next and never have to work with the preceding state again. Future states,
on the other hand, are viewed and processed repeatedly, once from each vantage point
preceding them.
````

### PDF page 313 · book page 291 · visual evidence

Page inventory records 2 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=313|View original page]]

### PDF page 314 · book page 292 · b01

````text
292
Chapter 12: Eligibility Traces
````

### PDF page 314 · book page 292 · b02

````text
RT
````

### PDF page 314 · book page 292 · b03

````text
rT
````

### PDF page 314 · book page 292 · b04

````text
st+3
````

### PDF page 314 · book page 292 · b05

````text
St+2
````

### PDF page 314 · book page 292 · b06

````text
st+2
````

### PDF page 314 · book page 292 · b07

````text
rt+3
rt+2
rt+1
````

### PDF page 314 · book page 292 · b08

````text
St+3
Rt+3
Rt+2
Rt+1
````

### PDF page 314 · book page 292 · b09

````text
st+1
````

### PDF page 314 · book page 292 · b10

````text
st
````

### PDF page 314 · book page 292 · b11

````text
St+1
St
````

### PDF page 314 · book page 292 · b12

````text
Time
````

### PDF page 314 · book page 292 · b13

````text
Figure 12.4: The forward view. We decide how to update each state by looking forward to
future rewards and states.
````

### PDF page 314 · book page 292 · b14

````text
12.2
TD(λ)
````

### PDF page 314 · book page 292 · b15

````text
TD(λ) is one of the oldest and most widely used algorithms in reinforcement learning.
It was the ﬁrst algorithm for which a formal relationship was shown between a more
theoretical forward view and a more computationally-congenial backward view using
eligibility traces. Here we will show empirically that it approximates the o↵-line λ-return
algorithm presented in the previous section.
````

### PDF page 314 · book page 292 · b16

````text
TD(λ) improves over the o↵-line λ-return algorithm in three ways. First it updates
the weight vector on every step of an episode rather than only at the end, and thus
its estimates may be better sooner. Second, its computations are equally distributed
in time rather than all at the end of the episode.
And third, it can be applied to
continuing problems rather than just to episodic problems. In this section we present the
semi-gradient version of TD(λ) with function approximation.
````

### PDF page 314 · book page 292 · b17

````text
With function approximation, the eligibility trace is a vector zt 2 Rd with the same
number of components as the weight vector wt. Whereas the weight vector is a long-term
memory, accumulating over the lifetime of the system, the eligibility trace is a short-term
memory, typically lasting less time than the length of an episode. Eligibility traces assist
in the learning process; their only consequence is that they a↵ect the weight vector, and
then the weight vector determines the estimated value.
````

### PDF page 314 · book page 292 · b18

````text
In TD(λ), the eligibility trace vector is initialized to zero at the beginning of the
episode, is incremented on each time step by the value gradient, and then fades away by
γλ:
````

### PDF page 314 · book page 292 · b19

````text
z−1 .= 0,
zt .= γλzt−1 + rˆv(St,wt),
0 t T,
(12.5)
````

### PDF page 314 · book page 292 · b20

````text
where γ is the discount rate and λ is the parameter introduced in the previous section,
which we henceforth call the trace-decay parameter. The eligibility trace keeps track
of which components of the weight vector have contributed, positively or negatively, to
recent state valuations, where “recent” is deﬁned in terms of γλ. (Recall that in linear
function approximation, rˆv(St,wt) is the feature vector, xt, in which case the eligibility
trace vector is just a sum of past, fading, input vectors.) The trace is said to indicate
the eligibility of each component of the weight vector for undergoing learning changes
````

### PDF page 314 · book page 292 · visual evidence

Page inventory records 0 embedded image placements and 63 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=314|View original page]]

### PDF page 315 · book page 293 · b01

````text
12.2. TD(λ)
293
````

### PDF page 315 · book page 293 · b02

````text
should a reinforcing event occur. The reinforcing events we are concerned with are the
moment-by-moment one-step TD errors. The TD error for state-value prediction is
````

### PDF page 315 · book page 293 · b03

````text
δt
.= Rt+1 + γˆv(St+1,wt) −ˆv(St,wt).
(12.6)
````

### PDF page 315 · book page 293 · b04

````text
In TD(λ), the weight vector is updated on each step proportional to the scalar TD error
and the vector eligibility trace:
````

### PDF page 315 · book page 293 · b05

````text
wt+1 .= wt + ↵δtzt.
(12.7)
````

### PDF page 315 · book page 293 · b06

````text
Semi-gradient TD(λ) for estimating ˆv ⇡v⇡
````

### PDF page 315 · book page 293 · b07

````text
Input: the policy ⇡to be evaluated
Input: a di↵erentiable function ˆv : S+ ⇥Rd ! R such that ˆv(terminal,·) = 0
Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1]
Initialize value-function weights w arbitrarily (e.g., w = 0)
````

### PDF page 315 · book page 293 · b08

````text
Loop for each episode:
````

### PDF page 315 · book page 293 · b09

````text
Initialize S
z 0
(a d-dimensional vector)
Loop for each step of episode:
|
Choose A ⇠⇡(·|S)
|
Take action A, observe R, S0
````

### PDF page 315 · book page 293 · b10

````text
|
z γλz + rˆv(S,w)
|
δ R + γˆv(S0,w) −ˆv(S,w)
|
w w + ↵δz
|
S S0
````

### PDF page 315 · book page 293 · b11

````text
until S0 is terminal
````

### PDF page 315 · book page 293 · b12

````text
st-3
````

### PDF page 315 · book page 293 · b13

````text
st-2
````

### PDF page 315 · book page 293 · b14

````text
St-3
δt
zt
zt
zt
zt
````

### PDF page 315 · book page 293 · b15

````text
!t
et
et
et
et
````

### PDF page 315 · book page 293 · b16

````text
st-1
````

### PDF page 315 · book page 293 · b17

````text
St-1
St-2
````

### PDF page 315 · book page 293 · b18

````text
st
````

### PDF page 315 · book page 293 · b19

````text
St
````

### PDF page 315 · book page 293 · b20

````text
Time
````

### PDF page 315 · book page 293 · b21

````text
st+1
````

### PDF page 315 · book page 293 · b22

````text
St+1
````

### PDF page 315 · book page 293 · b23

````text
Figure 12.5: The backward or mechanistic view of TD(λ). Each update depends on the current
TD error combined with the current eligibility traces of past events.
````

### PDF page 315 · book page 293 · visual evidence

Page inventory records 0 embedded image placements and 63 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=315|View original page]]

### PDF page 316 · book page 294 · b01

````text
294
Chapter 12: Eligibility Traces
````

### PDF page 316 · book page 294 · b02

````text
TD(λ) is oriented backward in time. At each moment we look at the current TD error
and assign it backward to each prior state according to how much that state contributed
to the current eligibility trace at that time. We might imagine ourselves riding along the
stream of states, computing TD errors, and shouting them back to the previously visited
states, as suggested by Figure 12.5. Where the TD error and traces come together, we
get the update given by (12.7), changing the values of those past states for when they
occur again in the future.
````

### PDF page 316 · book page 294 · b03

````text
To better understand the backward view of TD(λ), consider what happens at various
values of λ.
If λ = 0, then by (12.5) the trace at t is exactly the value gradient
corresponding to St. Thus the TD(λ) update (12.7) reduces to the one-step semi-gradient
TD update treated in Chapter 9 (and, in the tabular case, to the simple TD rule (6.2)).
This is why that algorithm was called TD(0). In terms of Figure 12.5, TD(0) is the
case in which only the one state preceding the current one is updated by the TD error
(other states may have their value estimates changed by generalization due to function
````

### PDF page 316 · book page 294 · b04

````text
approximation). For larger values of λ, but still λ < 1, more of the preceding states are
updated, but each more temporally distant state is updated less because the corresponding
eligibility trace is smaller, as suggested by the ﬁgure. We say that the earlier states are
given less credit for the TD error.
````

### PDF page 316 · book page 294 · b05

````text
If λ = 1, then the credit given to earlier states falls only by γ per step. This turns out
to be just the right thing to do to achieve Monte Carlo behavior. For example, remember
that the TD error, δt, includes an undiscounted term of Rt+1. In passing this back k
steps it needs to be discounted, like any reward in a return, by γk, which is just what
the falling eligibility trace achieves. If λ = 1 and γ = 1, then the eligibility traces do not
decay at all with time. In this case the method behaves like a Monte Carlo method for
an undiscounted, episodic task. If λ = 1, the algorithm is also known as TD(1).
````

### PDF page 316 · book page 294 · b06

````text
TD(1) is a way of implementing Monte Carlo algorithms that is more general than those
presented earlier and that signiﬁcantly increases their range of applicability. Whereas
the earlier Monte Carlo methods were limited to episodic tasks, TD(1) can be applied to
discounted continuing tasks as well. Moreover, TD(1) can be performed incrementally
and online. One disadvantage of Monte Carlo methods is that they learn nothing from
an episode until it is over. For example, if a Monte Carlo control method takes an action
that produces a very poor reward but does not end the episode, then the agent’s tendency
to repeat the action will be undiminished during the episode. Online TD(1), on the other
hand, learns in an n-step TD way from the incomplete ongoing episode, where the n
steps are all the way up to the current step. If something unusually good or bad happens
during an episode, control methods based on TD(1) can learn immediately and alter their
behavior on that same episode.
````

### PDF page 316 · book page 294 · b07

````text
It is revealing to revisit the 19-state random walk example (Example 7.1) to see how
well TD(λ) does in approximating the o↵-line λ-return algorithm. The results for both
algorithms are shown in Figure 12.6. For each λ value, if ↵is selected optimally for it (or
smaller), then the two algorithms perform virtually identically. If ↵is chosen larger than
is optimal, however, then the λ-return algorithm is only a little worse whereas TD(λ)
is much worse and may even be unstable. This is not catastrophic for TD(λ) on this
problem, as these higher parameter values are not what one would want to use anyway,
but for other problems it can be a signiﬁcant weakness.
````

### PDF page 316 · book page 294 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=316|View original page]]

### PDF page 317 · book page 295 · b01

````text
12.3. n-step Truncated λ-return Methods
295
````

### PDF page 317 · book page 295 · b02

````text
-
````

### PDF page 317 · book page 295 · b03

````text
Offline λ-return algorithm
````

### PDF page 317 · book page 295 · b04

````text
(from the previous section)
````

### PDF page 317 · book page 295 · b05

````text
0.55
````

### PDF page 317 · book page 295 · b06

````text
λ=.975
λ=.99
λ=1
````

### PDF page 317 · book page 295 · b07

````text
0.5
````

### PDF page 317 · book page 295 · b08

````text
λ=.8
λ=.9
λ=.95
.975
.99
1
TD(λ)
````

### PDF page 317 · book page 295 · b09

````text
λ=.95
````

### PDF page 317 · book page 295 · b10

````text
RMS error
````

### PDF page 317 · book page 295 · b11

````text
0.45
````

### PDF page 317 · book page 295 · b12

````text
0.4
````

### PDF page 317 · book page 295 · b13

````text
at the end 
of the episode
````

### PDF page 317 · book page 295 · b14

````text
λ=0
````

### PDF page 317 · book page 295 · b15

````text
0.35
````

### PDF page 317 · book page 295 · b16

````text
λ=0
````

### PDF page 317 · book page 295 · b17

````text
over the ﬁrst
10 episodes
````

### PDF page 317 · book page 295 · b18

````text
λ=.95
````

### PDF page 317 · book page 295 · b19

````text
0.3
````

### PDF page 317 · book page 295 · b20

````text
λ=.4
````

### PDF page 317 · book page 295 · b21

````text
λ=.9
````

### PDF page 317 · book page 295 · b22

````text
λ=.8
````

### PDF page 317 · book page 295 · b23

````text
λ=.4
λ=.8
λ=.9
````

### PDF page 317 · book page 295 · b24

````text
0.25
````

### PDF page 317 · book page 295 · b25

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 317 · book page 295 · b26

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 317 · book page 295 · b27

````text
↵
````

### PDF page 317 · book page 295 · b28

````text
↵
````

### PDF page 317 · book page 295 · b29

````text
Figure 12.6: 19-state Random walk results (Example 7.1): Performance of TD(λ) alongside
that of the o↵-line λ-return algorithm. The two algorithms performed virtually identically at
low (less than optimal) ↵values, but TD(λ) was worse at high ↵values.
````

### PDF page 317 · book page 295 · b30

````text
Linear TD(λ) has been proved to converge in the on-policy case if the step-size
parameter is reduced over time according to the usual conditions (2.7). Just as discussed
in Section 9.4, convergence is not to the minimum-error weight vector, but to a nearby
weight vector that depends on λ. The bound on solution quality presented in that section
(9.14) can now be generalized to apply for any λ. For the continuing discounted case,
````

### PDF page 317 · book page 295 · b31

````text
VE(w1)

1 −γλ
1 −γ min
w VE(w).
(12.8)
````

### PDF page 317 · book page 295 · b32

````text
That is, the asymptotic error is no more than 1−γλ
````

### PDF page 317 · book page 295 · b33

````text
1−γ times the smallest possible error. As
λ approaches 1, the bound approaches the minimum error (and it is loosest at λ = 0).
In practice, however, λ = 1 is often the poorest choice, as will be illustrated later in
Figure 12.14.
````

### PDF page 317 · book page 295 · b34

````text
Exercise 12.3 Some insight into how TD(λ) can closely approximate the o↵-line λ-return
````

### PDF page 317 · book page 295 · b35

````text
algorithm can be gained by seeing that the latter’s error term (in brackets in (12.4)) can
be written as the sum of TD errors (12.6) for a single ﬁxed w. Show this, following the
pattern of (6.6), and using the recursive relationship for the λ-return you obtained in
Exercise 12.1.
⇤
````

### PDF page 317 · book page 295 · b36

````text
Exercise 12.4 Use your result from the preceding exercise to show that, if the weight
````

### PDF page 317 · book page 295 · b37

````text
updates over an episode were computed on each step but not actually used to change the
weights (w remained ﬁxed), then the sum of TD(λ)’s weight updates would be the same
as the sum of the o↵-line λ-return algorithm’s updates.
⇤
````

### PDF page 317 · book page 295 · b38

````text
12.3
n-step Truncated λ-return Methods
````

### PDF page 317 · book page 295 · b39

````text
The o↵-line λ-return algorithm is an important ideal, but it is of limited utility because
it uses the λ-return (12.2), which is not known until the end of the episode. In the
````

### PDF page 317 · book page 295 · visual evidence

Page inventory records 2 embedded image placements and 8 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=317|View original page]]

### PDF page 318 · book page 296 · b01

````text
296
Chapter 12: Eligibility Traces
````

### PDF page 318 · book page 296 · b02

````text
continuing case, the λ-return is technically never known, as it depends on n-step returns
for arbitrarily large n, and thus on rewards arbitrarily far in the future. However, the
dependence becomes weaker for longer-delayed rewards, falling by γλ for each step of
delay. A natural approximation, then, would be to truncate the sequence after some
number of steps. Our existing notion of n-step returns provides a natural way to do this
in which the missing rewards are replaced with estimated values.
````

### PDF page 318 · book page 296 · b03

````text
In general, we deﬁne the truncated λ-return for time t, given data only up to some
later horizon, h, as
````

### PDF page 318 · book page 296 · b04

````text
Gλ
````

### PDF page 318 · book page 296 · b05

````text
t:h
````

### PDF page 318 · book page 296 · b06

````text
.=
(1 −λ)
````

### PDF page 318 · book page 296 · b07

````text
λn−1Gt:t+n
+
λh−t−1Gt:h,
0 t < h T.
(12.9)
````

### PDF page 318 · book page 296 · b08

````text
n=1
````

### PDF page 318 · book page 296 · b09

````text
h−t−1
X
````

### PDF page 318 · book page 296 · b10

````text
If you compare this equation with the λ-return (12.3), it is clear that the horizon h is
playing the same role as was previously played by T, the time of termination. Whereas
in the λ-return there is a residual weight given to the conventional return Gt, here it is
given to the longest available n-step return, Gt:h (Figure 12.2).
````

### PDF page 318 · book page 296 · b11

````text
The truncated λ-return immediately gives rise to a family of n-step λ-return algorithms
similar to the n-step methods of Chapter 7. In all of these algorithms, updates are
delayed by n steps and only take into account the ﬁrst n rewards, but now all the k-step
returns are included for 1 k n (whereas the earlier n-step algorithms used only the
n-step return), weighted geometrically as in Figure 12.2. In the state-value case, this
````

### PDF page 318 · book page 296 · b12

````text
family of algorithms is known as Truncated TD(λ), or TTD(λ). The compound backup
diagram, shown in Figure 12.7, is similar to that for TD(λ) (Figure 12.1) except that the
longest component update is at most n steps rather than always going all the way to the
````

### PDF page 318 · book page 296 · b13

````text
n-step truncated TD(λ)
````

### PDF page 318 · book page 296 · b14

````text
St
````

### PDF page 318 · book page 296 · b15

````text
At
````

### PDF page 318 · book page 296 · b16

````text
St+1 Rt+1
````

### PDF page 318 · book page 296 · b17

````text
At+1
````

### PDF page 318 · book page 296 · b18

````text
1 −λ
````

### PDF page 318 · book page 296 · b19

````text
· · ·
````

### PDF page 318 · book page 296 · b20

````text
or,
if t + n≥T
· · ·
````

### PDF page 318 · book page 296 · b21

````text
AT −1
````

### PDF page 318 · book page 296 · b22

````text
(1 −λ)λ
````

### PDF page 318 · book page 296 · b23

````text
ST RT
````

### PDF page 318 · book page 296 · b24

````text
· · ·
````

### PDF page 318 · book page 296 · b25

````text
At+n−1
````

### PDF page 318 · book page 296 · b26

````text
(1 −λ)λ2
λT −t−1
````

### PDF page 318 · book page 296 · b27

````text
St+n Rt+n
````

### PDF page 318 · book page 296 · b28

````text
λn−1
````

### PDF page 318 · book page 296 · b29

````text
Figure 12.7: The backup diagram for Truncated TD(λ).
````

### PDF page 318 · book page 296 · visual evidence

Page inventory records 0 embedded image placements and 140 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=318|View original page]]

### PDF page 319 · book page 297 · b01

````text
12.4. Redoing Updates: Online λ-return Algorithm
297
````

### PDF page 319 · book page 297 · b02

````text
end of the episode. TTD(λ) is deﬁned by (cf. (9.15)):
````

### PDF page 319 · book page 297 · b03

````text
Gλ
````

### PDF page 319 · book page 297 · b04

````text
wt+n .= wt+n−1 + ↵
````

### PDF page 319 · book page 297 · b05

````text
rˆv(St,wt+n−1),
0 t < T.
````

### PDF page 319 · book page 297 · b06

````text
t:t+n −ˆv(St,wt+n−1)
````

### PDF page 319 · book page 297 · b07

````text
⇥
````

### PDF page 319 · book page 297 · b08

````text
⇤
````

### PDF page 319 · book page 297 · b09

````text
This algorithm can be implemented eﬃciently so that per-step computation does not scale
with n (though of course memory must). Much as in n-step TD methods, no updates are
made on the ﬁrst n −1 time steps of each episode, and n −1 additional updates are made
upon termination. Eﬃcient implementation relies on the fact that the k-step λ-return
can be written exactly as
````

### PDF page 319 · book page 297 · b10

````text
Gλ
````

### PDF page 319 · book page 297 · b11

````text
(γλ)i−tδ0
````

### PDF page 319 · book page 297 · b12

````text
i,
(12.10)
````

### PDF page 319 · book page 297 · b13

````text
t:t+k = ˆv(St,wt−1) +
````

### PDF page 319 · book page 297 · b14

````text
i=t
````

### PDF page 319 · book page 297 · b15

````text
t+k−1
X
````

### PDF page 319 · book page 297 · b16

````text
where
````

### PDF page 319 · book page 297 · b17

````text
δ0
````

### PDF page 319 · book page 297 · b18

````text
t
````

### PDF page 319 · book page 297 · b19

````text
.= Rt+1 + γˆv(St+1,wt) −ˆv(St,wt−1).
````

### PDF page 319 · book page 297 · b20

````text
Exercise 12.5 Several times in this book (often in exercises) we have established that
````

### PDF page 319 · book page 297 · b21

````text
returns can be written as sums of TD errors if the value function is held constant. Why
is (12.10) another instance of this? Prove (12.10).
⇤
````

### PDF page 319 · book page 297 · b22

````text
12.4
Redoing Updates: Online λ-return Algorithm
````

### PDF page 319 · book page 297 · b23

````text
Choosing the truncation parameter n in Truncated TD(λ) involves a tradeo↵. n should
be large so that the method closely approximates the o↵-line λ-return algorithm, but it
should also be small so that the updates can be made sooner and can inﬂuence behavior
sooner. Can we get the best of both? Well, yes, in principle we can, albeit at the cost of
computational complexity.
````

### PDF page 319 · book page 297 · b24

````text
The idea is that, on each time step as you gather a new increment of data, you go back
and redo all the updates since the beginning of the current episode. The new updates
will be better than the ones you previously made because now they can take into account
the time step’s new data. That is, the updates are always towards an n-step truncated
λ-return target, but they always use the latest horizon. In each pass over that episode
you can use a slightly longer horizon and obtain slightly better results. Recall that the
truncated λ-return is deﬁned in (12.9) as
````

### PDF page 319 · book page 297 · b25

````text
Gλ
````

### PDF page 319 · book page 297 · b26

````text
λn−1Gt:t+n
+
λh−t−1Gt:h.
````

### PDF page 319 · book page 297 · b27

````text
t:h
````

### PDF page 319 · book page 297 · b28

````text
.=
(1 −λ)
````

### PDF page 319 · book page 297 · b29

````text
n=1
````

### PDF page 319 · book page 297 · b30

````text
h−t−1
X
````

### PDF page 319 · book page 297 · b31

````text
Let us step through how this target could ideally be used if computational complexity was
not an issue. The episode begins with an estimate at time 0 using the weights w0 from
the end of the previous episode. Learning begins when the data horizon is extended to
time step 1. The target for the estimate at step 0, given the data up to horizon 1, could
only be the one-step return G0:1, which includes R1 and bootstraps from the estimate
ˆv(S1,w0). Note that this is exactly what Gλ
````

### PDF page 319 · book page 297 · b32

````text
0:1 is, with the sum in the ﬁrst term of the
````

### PDF page 319 · book page 297 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=319|View original page]]

### PDF page 320 · book page 298 · b01

````text
298
Chapter 12: Eligibility Traces
````

### PDF page 320 · book page 298 · b02

````text
equation degenerating to zero. Using this update target, we construct w1. Then, after
advancing the data horizon to step 2, what do we do? We have new data in the form of
R2 and S2, as well as the new w1, so now we can construct a better update target Gλ
````

### PDF page 320 · book page 298 · b03

````text
0:2
for the ﬁrst update from S0 as well as a better update target Gλ
````

### PDF page 320 · book page 298 · b04

````text
1:2 for the second update
from S1. Using these improved targets, we redo the updates at S1 and S2, starting again
from w0, to produce w2. Now we advance the horizon to step 3 and repeat, going all the
way back to produce three new targets, redoing all updates starting from the original w0
to produce w3, and so on. Each time the horizon is advanced, all the updates are redone
starting from w0 using the weight vector from the preceding horizon.
````

### PDF page 320 · book page 298 · b05

````text
This conceptual algorithm involves multiple passes over the episode, one at each
horizon, each generating a di↵erent sequence of weight vectors. To describe it clearly we
have to distinguish between the weight vectors computed at the di↵erent horizons. Let us
use wh
````

### PDF page 320 · book page 298 · b06

````text
t to denote the weights used to generate the value at time t in the sequence up to
horizon h. The ﬁrst weight vector wh
````

### PDF page 320 · book page 298 · b07

````text
0 in each sequence is that inherited from the previous
episode (so they are the same for all h), and the last weight vector wh
````

### PDF page 320 · book page 298 · b08

````text
h in each sequence
deﬁnes the ultimate weight-vector sequence of the algorithm. At the ﬁnal horizon h = T
we obtain the ﬁnal weights wT
````

### PDF page 320 · book page 298 · b09

````text
T which will be passed on to form the initial weights of the
next episode. With these conventions, the three ﬁrst sequences described in the previous
paragraph can be given explicitly:
````

### PDF page 320 · book page 298 · b10

````text
h = 1 :
w1
````

### PDF page 320 · book page 298 · b11

````text
Gλ
````

### PDF page 320 · book page 298 · b12

````text
1
.= w1
````

### PDF page 320 · book page 298 · b13

````text
0),
````

### PDF page 320 · book page 298 · b14

````text
rˆv(S0,w1
````

### PDF page 320 · book page 298 · b15

````text
0 + ↵
⇥
````

### PDF page 320 · book page 298 · b16

````text
0:1 −ˆv(S0,w1
0)
⇤
````

### PDF page 320 · book page 298 · b17

````text
h = 2 :
w2
````

### PDF page 320 · book page 298 · b18

````text
Gλ
````

### PDF page 320 · book page 298 · b19

````text
1
.= w2
````

### PDF page 320 · book page 298 · b20

````text
0),
````

### PDF page 320 · book page 298 · b21

````text
rˆv(S0,w2
````

### PDF page 320 · book page 298 · b22

````text
w2
````

### PDF page 320 · book page 298 · b23

````text
Gλ
````

### PDF page 320 · book page 298 · b24

````text
2
.= w2
````

### PDF page 320 · book page 298 · b25

````text
1),
````

### PDF page 320 · book page 298 · b26

````text
0 + ↵
⇥
````

### PDF page 320 · book page 298 · b27

````text
0:2 −ˆv(S0,w2
0)
⇤
````

### PDF page 320 · book page 298 · b28

````text
rˆv(S1,w2
````

### PDF page 320 · book page 298 · b29

````text
1 + ↵
⇥
````

### PDF page 320 · book page 298 · b30

````text
1:2 −ˆv(S1,w2
1)
⇤
````

### PDF page 320 · book page 298 · b31

````text
h = 3 :
w3
````

### PDF page 320 · book page 298 · b32

````text
Gλ
````

### PDF page 320 · book page 298 · b33

````text
1
.= w3
````

### PDF page 320 · book page 298 · b34

````text
0),
````

### PDF page 320 · book page 298 · b35

````text
rˆv(S0,w3
````

### PDF page 320 · book page 298 · b36

````text
w3
````

### PDF page 320 · book page 298 · b37

````text
Gλ
````

### PDF page 320 · book page 298 · b38

````text
2
.= w3
````

### PDF page 320 · book page 298 · b39

````text
1),
````

### PDF page 320 · book page 298 · b40

````text
0 + ↵
⇥
````

### PDF page 320 · book page 298 · b41

````text
0:3 −ˆv(S0,w3
0)
⇤
````

### PDF page 320 · book page 298 · b42

````text
rˆv(S1,w3
````

### PDF page 320 · book page 298 · b43

````text
w3
````

### PDF page 320 · book page 298 · b44

````text
Gλ
````

### PDF page 320 · book page 298 · b45

````text
3
.= w3
````

### PDF page 320 · book page 298 · b46

````text
2).
````

### PDF page 320 · book page 298 · b47

````text
1 + ↵
⇥
````

### PDF page 320 · book page 298 · b48

````text
1:3 −ˆv(S1,w3
1)
⇤
````

### PDF page 320 · book page 298 · b49

````text
rˆv(S2,w3
````

### PDF page 320 · book page 298 · b50

````text
2 + ↵
⇥
````

### PDF page 320 · book page 298 · b51

````text
2:3 −ˆv(S2,w3
2)
⇤
````

### PDF page 320 · book page 298 · b52

````text
The general form for the update is
````

### PDF page 320 · book page 298 · b53

````text
wh
````

### PDF page 320 · book page 298 · b54

````text
.= wh
````

### PDF page 320 · book page 298 · b55

````text
Gλ
````

### PDF page 320 · book page 298 · b56

````text
t+1
````

### PDF page 320 · book page 298 · b57

````text
t + ↵
````

### PDF page 320 · book page 298 · b58

````text
t )
````

### PDF page 320 · book page 298 · b59

````text
rˆv(St,wh
````

### PDF page 320 · book page 298 · b60

````text
t ),
0 t < h T.
````

### PDF page 320 · book page 298 · b61

````text
t:h −ˆv(St,wh
````

### PDF page 320 · book page 298 · b62

````text
⇥
````

### PDF page 320 · book page 298 · b63

````text
⇤
````

### PDF page 320 · book page 298 · b64

````text
This update, together with wt .= wt
````

### PDF page 320 · book page 298 · b65

````text
t deﬁnes the online λ-return algorithm.
The online λ-return algorithm is fully online, determining a new weight vector wt
at each step t during an episode, using only information available at time t. Its main
drawback is that it is computationally complex, passing over the portion of the episode
experienced so far on every step. Note that it is strictly more complex than the o↵-line
λ-return algorithm, which passes through all the steps at the time of termination but does
not make any updates during the episode. In return, the online algorithm can be expected
to perform better than the o↵-line one, not only during the episode when it makes an
update while the o↵-line algorithm makes none, but also at the end of the episode because
the weight vector used in bootstrapping (in Gλ
````

### PDF page 320 · book page 298 · b66

````text
t:h) has had a larger number of informative
````

### PDF page 320 · book page 298 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=320|View original page]]

### PDF page 321 · book page 299 · b01

````text
12.5. True Online TD(λ)
299
````

### PDF page 321 · book page 299 · b02

````text
updates. This e↵ect can be seen if one looks carefully at Figure 12.8, which compares the
two algorithms on the 19-state random walk task.
````

### PDF page 321 · book page 299 · b03

````text
-
````

### PDF page 321 · book page 299 · b04

````text
Offline λ-return algorithm
````

### PDF page 321 · book page 299 · b05

````text
On-line λ-return algorithm
````

### PDF page 321 · book page 299 · b06

````text
= true online TD(λ)
````

### PDF page 321 · book page 299 · b07

````text
(from Section 12.1)
````

### PDF page 321 · book page 299 · b08

````text
0.55
````

### PDF page 321 · book page 299 · b09

````text
λ=1
````

### PDF page 321 · book page 299 · b10

````text
λ=.99
````

### PDF page 321 · book page 299 · b11

````text
λ=.975
λ=.99
λ=1
````

### PDF page 321 · book page 299 · b12

````text
0.5
````

### PDF page 321 · book page 299 · b13

````text
λ=.975
````

### PDF page 321 · book page 299 · b14

````text
λ=.95
````

### PDF page 321 · book page 299 · b15

````text
RMS error
````

### PDF page 321 · book page 299 · b16

````text
0.45
````

### PDF page 321 · book page 299 · b17

````text
λ=.95
````

### PDF page 321 · book page 299 · b18

````text
0.4
````

### PDF page 321 · book page 299 · b19

````text
at the end 
of the episode
````

### PDF page 321 · book page 299 · b20

````text
λ=0
````

### PDF page 321 · book page 299 · b21

````text
0.35
````

### PDF page 321 · book page 299 · b22

````text
λ=0
````

### PDF page 321 · book page 299 · b23

````text
over the ﬁrst
10 episodes
````

### PDF page 321 · book page 299 · b24

````text
λ=.95
````

### PDF page 321 · book page 299 · b25

````text
λ=.95
````

### PDF page 321 · book page 299 · b26

````text
0.3
````

### PDF page 321 · book page 299 · b27

````text
λ=.4
λ=.8
λ=.9
````

### PDF page 321 · book page 299 · b28

````text
λ=.4
λ=.8
λ=.9
````

### PDF page 321 · book page 299 · b29

````text
0.25
````

### PDF page 321 · book page 299 · b30

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 321 · book page 299 · b31

````text
0.4
0.2
0
0.8
0.6
1
````

### PDF page 321 · book page 299 · b32

````text
↵
↵
````

### PDF page 321 · book page 299 · b33

````text
Figure 12.8: 19-state Random walk results (Example 7.1): Performance of online and o↵-line
λ-return algorithms. The performance measure here is the VE at the end of the episode, which
should be the best case for the o↵-line algorithm. Nevertheless, the online algorithm performs
subtly better. For comparison, the λ=0 line is the same for both methods.
````

### PDF page 321 · book page 299 · b34

````text
12.5
True Online TD(λ)
````

### PDF page 321 · book page 299 · b35

````text
The online λ-return algorithm just presented is currently the best performing temporal-
di↵erence algorithm. It is an ideal which online TD(λ) only approximates. As presented,
however, the online λ-return algorithm is very complex. Is there a way to invert this
forward-view algorithm to produce an eﬃcient backward-view algorithm using eligibility
traces? It turns out that there is indeed an exact computationally congenial implementa-
tion of the online λ-return algorithm for the case of linear function approximation. This
implementation is known as the true online TD(λ) algorithm because it is “truer” to the
ideal of the online λ-return algorithm than the TD(λ) algorithm is.
````

### PDF page 321 · book page 299 · b36

````text
The derivation of true online TD(λ) is a little too complex to present here (see the
next section and the appendix to the paper by van Seijen et al., 2016) but its strategy is
simple. The sequence of weight vectors produced by the online λ-return algorithm can
be arranged in a triangle:
````

### PDF page 321 · book page 299 · b37

````text
w0
````

### PDF page 321 · book page 299 · b38

````text
0
w1
````

### PDF page 321 · book page 299 · b39

````text
0
w1
````

### PDF page 321 · book page 299 · b40

````text
1
w2
````

### PDF page 321 · book page 299 · b41

````text
0
w2
````

### PDF page 321 · book page 299 · b42

````text
1
w2
````

### PDF page 321 · book page 299 · b43

````text
2
w3
````

### PDF page 321 · book page 299 · b44

````text
0
w3
````

### PDF page 321 · book page 299 · b45

````text
1
w3
````

### PDF page 321 · book page 299 · b46

````text
2
w3
````

### PDF page 321 · book page 299 · b47

````text
3
...
...
...
...
...
wT
````

### PDF page 321 · book page 299 · b48

````text
0
wT
````

### PDF page 321 · book page 299 · b49

````text
1
wT
````

### PDF page 321 · book page 299 · b50

````text
2
wT
````

### PDF page 321 · book page 299 · b51

````text
T
````

### PDF page 321 · book page 299 · b52

````text
3
· · ·
wT
````

### PDF page 321 · book page 299 · b53

````text
One row of this triangle is produced on each time step. It turns out that the weight vectors
on the diagonal, the wt
````

### PDF page 321 · book page 299 · b54

````text
t, are the only ones really needed. The ﬁrst, w0
````

### PDF page 321 · book page 299 · b55

````text
0, is the initial weight
````

### PDF page 321 · book page 299 · visual evidence

Page inventory records 2 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=321|View original page]]

### PDF page 322 · book page 300 · b01

````text
300
Chapter 12: Eligibility Traces
````

### PDF page 322 · book page 300 · b02

````text
vector of the episode, the last, wT
````

### PDF page 322 · book page 300 · b03

````text
T , is the ﬁnal weight vector, and each weight vector
along the way, wt
````

### PDF page 322 · book page 300 · b04

````text
t, plays a role in bootstrapping in the n-step returns of the updates.
In the ﬁnal algorithm the diagonal weight vectors are renamed without a superscript,
wt .= wt
````

### PDF page 322 · book page 300 · b05

````text
t. The strategy then is to ﬁnd a compact, eﬃcient way of computing each wt
````

### PDF page 322 · book page 300 · b06

````text
t
from the one before. If this is done, for the linear case in which ˆv(s,w) = w>x(s), then
we arrive at the true online TD(λ) algorithm:
````

### PDF page 322 · book page 300 · b07

````text
w>
````

### PDF page 322 · book page 300 · b08

````text
wt+1 .= wt + ↵δtzt + ↵
````

### PDF page 322 · book page 300 · b09

````text
t−1xt
````

### PDF page 322 · book page 300 · b10

````text
t xt −w>
````

### PDF page 322 · book page 300 · b11

````text
(zt −xt),
````

### PDF page 322 · book page 300 · b12

````text
#
````

### PDF page 322 · book page 300 · b13

````text
$
````

### PDF page 322 · book page 300 · b14

````text
where we have used the shorthand xt .= x(St), δt is deﬁned as in TD(λ) (12.6), and zt is
deﬁned by
````

### PDF page 322 · book page 300 · b15

````text
xt.
(12.11)
````

### PDF page 322 · book page 300 · b16

````text
zt .= γλzt−1 +
````

### PDF page 322 · book page 300 · b17

````text
1 −↵γλz>
t−1xt
````

### PDF page 322 · book page 300 · b18

````text
#
````

### PDF page 322 · book page 300 · b19

````text
$
````

### PDF page 322 · book page 300 · b20

````text
This algorithm has been proven to produce exactly the same sequence of weight vectors,
wt, 0 t T, as the online λ-return algorithm (van Seijen et al. 2016). Thus the results
on the random walk task on the left of Figure 12.8 are also its results on that task. Now,
however, the algorithm is much less expensive. The memory requirements of true online
TD(λ) are identical to those of conventional TD(λ), while the per-step computation is
increased by about 50% (there is one more inner product in the eligibility-trace update).
Overall, the per-step computational complexity remains of O(d), the same as TD(λ).
Pseudocode for the complete algorithm is given in the box.
````

### PDF page 322 · book page 300 · b21

````text
True online TD(λ) for estimating w>x ⇡v⇡
````

### PDF page 322 · book page 300 · b22

````text
Input: the policy ⇡to be evaluated
Input: a feature function x : S+ ! Rd such that x(terminal, ·) = 0
Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1]
Initialize value-function weights w 2 Rd (e.g., w = 0)
````

### PDF page 322 · book page 300 · b23

````text
Loop for each episode:
````

### PDF page 322 · book page 300 · b24

````text
Initialize state and obtain initial feature vector x
z 0
(a d-dimensional vector)
Vold 0
(a temporary scalar variable)
Loop for each step of episode:
|
Choose A ⇠⇡
|
Take action A, observe R, x0 (feature vector of the next state)
|
V w>x
|
V 0 w>x0
````

### PDF page 322 · book page 300 · b25

````text
|
δ R + γV 0 −V
|
z γλz +
````

### PDF page 322 · book page 300 · b26

````text
#
````

### PDF page 322 · book page 300 · b27

````text
1 −↵γλz>x
$
````

### PDF page 322 · book page 300 · b28

````text
x
|
w w + ↵(δ + V −Vold)z −↵(V −Vold)x
|
Vold V 0
````

### PDF page 322 · book page 300 · b29

````text
|
x x0
````

### PDF page 322 · book page 300 · b30

````text
until x0 = 0 (signaling arrival at a terminal state)
````

### PDF page 322 · book page 300 · b31

````text
The eligibility trace (12.11) used in true online TD(λ) is called a dutch trace to
distinguish it from the trace (12.5) used in TD(λ), which is called an accumulating trace.
````

### PDF page 322 · book page 300 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=322|View original page]]

### PDF page 323 · book page 301 · b01

````text
12.6. *Dutch Traces in Monte Carlo Learning
301
````

### PDF page 323 · book page 301 · b02

````text
Earlier work often used a third kind of trace called the replacing trace, deﬁned only for
the tabular case or for binary feature vectors such as those produced by tile coding. The
replacing trace is deﬁned on a component-by-component basis depending on whether the
component of the feature vector was 1 or 0:
````

### PDF page 323 · book page 301 · b03

````text
zi,t .=
````

### PDF page 323 · book page 301 · b04

````text
⇢1
if xi,t = 1
γλzi,t−1
otherwise.
(12.12)
````

### PDF page 323 · book page 301 · b05

````text
Nowadays, we see replacing traces as crude approximations to dutch traces, which largely
supersede them. Dutch traces usually perform better than replacing traces and have a
clearer theoretical basis. Accumulating traces remain of interest for nonlinear function
approximations where dutch traces are not available.
````

### PDF page 323 · book page 301 · b06

````text
12.6
*Dutch Traces in Monte Carlo Learning
````

### PDF page 323 · book page 301 · b07

````text
Although eligibility traces are closely associated historically with TD learning, in fact
they have nothing to do with it. In fact, eligibility traces arise even in Monte Carlo
learning, as we show in this section. We show that the linear MC algorithm (Chapter 9),
taken as a forward view, can be used to derive an equivalent yet computationally cheaper
backward-view algorithm using dutch traces. This is the only equivalence of forward- and
backward-views that we explicitly demonstrate in this book. It gives some of the ﬂavor
of the proof of equivalence of true online TD(λ) and the online λ-return algorithm, but is
much simpler.
````

### PDF page 323 · book page 301 · b08

````text
The linear version of the gradient Monte Carlo prediction algorithm (page 202) makes
the following sequence of updates, one for each time step of the episode:
````

### PDF page 323 · book page 301 · b09

````text
wt+1 .= wt + ↵
````

### PDF page 323 · book page 301 · b10

````text
t xt
````

### PDF page 323 · book page 301 · b11

````text
G −w>
````

### PDF page 323 · book page 301 · b12

````text
xt,
0 t < T.
(12.13)
````

### PDF page 323 · book page 301 · b13

````text
⇥
````

### PDF page 323 · book page 301 · b14

````text
⇤
````

### PDF page 323 · book page 301 · b15

````text
To simplify the example, we assume here that the return G is a single reward received at
the end of the episode (this is why G is not subscripted by time) and that there is no
discounting. In this case the update is also known as the Least Mean Square (LMS) rule.
As a Monte Carlo algorithm, all the updates depend on the ﬁnal reward/return, so none
can be made until the end of the episode. The MC algorithm is an o↵-line algorithm and
we do not seek to improve this aspect of it. Rather we seek merely an implementation of
this algorithm with computational advantages. We will still update the weight vector
only at the end of the episode, but we will do some computation during each step of the
episode and less at its end. This will give a more equal distribution of computation—O(d)
per step—and also remove the need to store the feature vectors at each step for use later
at the end of each episode. Instead, we will introduce an additional vector memory, the
eligibility trace, keeping in it a summary of all the feature vectors seen so far. This will
be suﬃcient to eﬃciently recreate exactly the same overall update as the sequence of MC
````

### PDF page 323 · book page 301 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=323|View original page]]

### PDF page 324 · book page 302 · b01

````text
302
Chapter 12: Eligibility Traces
````

### PDF page 324 · book page 302 · b02

````text
updates (12.13), by the end of the episode:
````

### PDF page 324 · book page 302 · b03

````text
xT −1
````

### PDF page 324 · book page 302 · b04

````text
wT = wT −1 + ↵
````

### PDF page 324 · book page 302 · b05

````text
T −1xT −1
````

### PDF page 324 · book page 302 · b06

````text
G −w>
````

### PDF page 324 · book page 302 · b07

````text
#
````

### PDF page 324 · book page 302 · b08

````text
$
````

### PDF page 324 · book page 302 · b09

````text
= wT −1 + ↵xT −1
````

### PDF page 324 · book page 302 · b10

````text
+ ↵GxT −1
````

### PDF page 324 · book page 302 · b11

````text
T −1wT −1
````

### PDF page 324 · book page 302 · b12

````text
−x>
````

### PDF page 324 · book page 302 · b13

````text
=
````

### PDF page 324 · book page 302 · b14

````text
#
````

### PDF page 324 · book page 302 · b15

````text
$
````

### PDF page 324 · book page 302 · b16

````text
T −1
````

### PDF page 324 · book page 302 · b17

````text
I −↵xT −1x>
````

### PDF page 324 · book page 302 · b18

````text
#
````

### PDF page 324 · book page 302 · b19

````text
$
````

### PDF page 324 · book page 302 · b20

````text
wT −1 + ↵GxT −1
= FT −1wT −1 + ↵GxT −1
````

### PDF page 324 · book page 302 · b21

````text
t is a forgetting, or fading, matrix. Now, recursing,
````

### PDF page 324 · book page 302 · b22

````text
where Ft .= I −↵xtx>
````

### PDF page 324 · book page 302 · b23

````text
= FT −1 (FT −2wT −2 + ↵GxT −2) + ↵GxT −1
= FT −1FT −2wT −2 + ↵G (FT −1xT −2 + xT −1)
````

### PDF page 324 · book page 302 · b24

````text
= FT −1FT −2 (FT −3wT −3 + ↵GxT −3) + ↵G (FT −1xT −2 + xT −1)
````

### PDF page 324 · book page 302 · b25

````text
= FT −1FT −2FT −3wT −3 + ↵G (FT −1FT −2xT −3 + FT −1xT −2 + xT −1)
````

### PDF page 324 · book page 302 · b26

````text
...
````

### PDF page 324 · book page 302 · b27

````text
+
↵G
````

### PDF page 324 · book page 302 · b28

````text
FT −1FT −2 · · · Fk+1xk
````

### PDF page 324 · book page 302 · b29

````text
k=0
````

### PDF page 324 · book page 302 · b30

````text
T −1
X
````

### PDF page 324 · book page 302 · b31

````text
= FT −1FT −2 · · · F0w0
|
{z
}
aT −1
````

### PDF page 324 · book page 302 · b32

````text
|
{z
}
zT −1
= aT −1 + ↵GzT −1,
(12.14)
````

### PDF page 324 · book page 302 · b33

````text
where aT −1 and zT −1 are the values at time T −1 of two auxiliary memory vectors that
can be updated incrementally without knowledge of G and with O(d) complexity per time
step. The zt vector is in fact a dutch-style eligibility trace. It is initialized to z0 = x0
and then updated according to
````

### PDF page 324 · book page 302 · b34

````text
zt .=
````

### PDF page 324 · book page 302 · b35

````text
FtFt−1 · · · Fk+1xk,
1 t < T
````

### PDF page 324 · book page 302 · b36

````text
k=0
````

### PDF page 324 · book page 302 · b37

````text
t
X
````

### PDF page 324 · book page 302 · b38

````text
=
````

### PDF page 324 · book page 302 · b39

````text
FtFt−1 · · · Fk+1xk + xt
````

### PDF page 324 · book page 302 · b40

````text
k=0
````

### PDF page 324 · book page 302 · b41

````text
t−1
X
````

### PDF page 324 · book page 302 · b42

````text
= Ft
````

### PDF page 324 · book page 302 · b43

````text
Ft−1Ft−2 · · · Fk+1xk + xt
````

### PDF page 324 · book page 302 · b44

````text
k=0
````

### PDF page 324 · book page 302 · b45

````text
t−1
X
````

### PDF page 324 · book page 302 · b46

````text
= Ftzt−1 + xt
````

### PDF page 324 · book page 302 · b47

````text
=
````

### PDF page 324 · book page 302 · b48

````text
t
````

### PDF page 324 · book page 302 · b49

````text
zt−1 + xt
````

### PDF page 324 · book page 302 · b50

````text
I −↵xtx>
````

### PDF page 324 · book page 302 · b51

````text
#
````

### PDF page 324 · book page 302 · b52

````text
$
````

### PDF page 324 · book page 302 · b53

````text
t zt−1 + xt
````

### PDF page 324 · book page 302 · b54

````text
= zt−1 −↵xtx>
````

### PDF page 324 · book page 302 · b55

````text
z>
````

### PDF page 324 · book page 302 · b56

````text
xt + xt
````

### PDF page 324 · book page 302 · b57

````text
t−1xt
````

### PDF page 324 · book page 302 · b58

````text
= zt−1 −↵
````

### PDF page 324 · book page 302 · b59

````text
xt,
````

### PDF page 324 · book page 302 · b60

````text
#
````

### PDF page 324 · book page 302 · b61

````text
$
````

### PDF page 324 · book page 302 · b62

````text
= zt−1 +
````

### PDF page 324 · book page 302 · b63

````text
1 −↵z>
t−1xt
````

### PDF page 324 · book page 302 · b64

````text
#
````

### PDF page 324 · book page 302 · b65

````text
$
````

### PDF page 324 · book page 302 · b66

````text
which is the dutch trace for the case of γλ=1 (cf. Eq. 12.11). The at auxiliary vector is
initialized to a0 = w0 and then updated according to
````

### PDF page 324 · book page 302 · b67

````text
t at−1,
1 t < T.
````

### PDF page 324 · book page 302 · b68

````text
at
.= FtFt−1 · · · F0w0 = Ftat−1 = at−1 −↵xtx>
````

### PDF page 324 · book page 302 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=324|View original page]]

### PDF page 325 · book page 303 · b01

````text
12.7. Sarsa(λ)
303
````

### PDF page 325 · book page 303 · b02

````text
The auxiliary vectors, at and zt, are updated on each time step t < T and then, at time
T when G is observed, they are used in (12.14) to compute wT . In this way we achieve
exactly the same ﬁnal result as the MC/LMS algorithm that has poor computational
properties (12.13), but now with an incremental algorithm whose time and memory
complexity per step is O(d). This is surprising and intriguing because the notion of
an eligibility trace (and the dutch trace in particular) has arisen in a setting without
temporal-di↵erence (TD) learning (in contrast to van Seijen and Sutton, 2014). It seems
eligibility traces are not speciﬁc to TD learning at all; they are more fundamental than
that. The need for eligibility traces seems to arise whenever one tries to learn long-term
predictions in an eﬃcient manner.
````

### PDF page 325 · book page 303 · b03

````text
12.7
Sarsa(λ)
````

### PDF page 325 · book page 303 · b04

````text
Very few changes in the ideas already presented in this chapter are required in order to
extend eligibility-traces to action-value methods. To learn approximate action values,
````

### PDF page 325 · book page 303 · b05

````text
ˆq(s, a, w), rather than approximate state values, ˆv(s,w), we need to use the action-value
form of the n-step return, from Chapter 10:
````

### PDF page 325 · book page 303 · b06

````text
Gt:t+n .= Rt+1 + · · · + γn−1Rt+n + γnˆq(St+n, At+n, wt+n−1),
t + n < T,
````

### PDF page 325 · book page 303 · b07

````text
with Gt:t+n .= Gt if t + n ≥T. Using this, we can form the action-value form of the
λ-return, which is otherwise identical to the state-value form (12.3). The action-value
form of the o↵-line λ-return algorithm (12.4) simply uses ˆq rather than ˆv:
````

### PDF page 325 · book page 303 · b08

````text
Gλ
````

### PDF page 325 · book page 303 · b09

````text
wt+1 .= wt + ↵
````

### PDF page 325 · book page 303 · b10

````text
rˆq(St, At, wt),
t = 0, . . . , T −1,
(12.15)
````

### PDF page 325 · book page 303 · b11

````text
t −ˆq(St, At, wt)
````

### PDF page 325 · book page 303 · b12

````text
h
````

### PDF page 325 · book page 303 · b13

````text
i
````

### PDF page 325 · book page 303 · b14

````text
where Gλ
````

### PDF page 325 · book page 303 · b15

````text
.= Gλ
````

### PDF page 325 · book page 303 · b16

````text
t
````

### PDF page 325 · book page 303 · b17

````text
t:1. The compound backup diagram for this forward view is shown in
Figure 12.9. Notice the similarity to the diagram of the TD(λ) algorithm (Figure 12.1).
The ﬁrst update looks ahead one full step, to the next state–action pair, the second looks
ahead two steps, to the second state–action pair, and so on. A ﬁnal update is based on
the complete return. The weighting of each n-step update in the λ-return is just as in
TD(λ) and the λ-return algorithm (12.3).
````

### PDF page 325 · book page 303 · b18

````text
The temporal-di↵erence method for action values, known as Sarsa(λ), approximates
this forward view. It has the same update rule as given earlier for TD(λ):
````

### PDF page 325 · book page 303 · b19

````text
wt+1 .= wt + ↵δtzt,
````

### PDF page 325 · book page 303 · b20

````text
except, naturally, using the action-value form of the TD error:
````

### PDF page 325 · book page 303 · b21

````text
δt .= Rt+1 + γˆq(St+1, At+1, wt) −ˆq(St, At, wt),
(12.16)
````

### PDF page 325 · book page 303 · b22

````text
and the action-value form of the eligibility trace:
````

### PDF page 325 · book page 303 · b23

````text
z−1 .= 0,
zt .= γλzt−1 + rˆq(St, At, wt),
0 t T.
````

### PDF page 325 · book page 303 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=325|View original page]]

### PDF page 326 · book page 304 · b01

````text
304
Chapter 12: Eligibility Traces
````

### PDF page 326 · book page 304 · b02

````text
Sarsa(λ)
````

### PDF page 326 · book page 304 · b03

````text
St At
````

### PDF page 326 · book page 304 · b04

````text
St+1 Rt+1
````

### PDF page 326 · book page 304 · b05

````text
At+1
````

### PDF page 326 · book page 304 · b06

````text
1 −λ
````

### PDF page 326 · book page 304 · b07

````text
St+2 Rt+2
````

### PDF page 326 · book page 304 · b08

````text
At+2
````

### PDF page 326 · book page 304 · b09

````text
· · ·
````

### PDF page 326 · book page 304 · b10

````text
(1 −λ)λ
````

### PDF page 326 · book page 304 · b11

````text
· · ·
````

### PDF page 326 · book page 304 · b12

````text
AT −1
````

### PDF page 326 · book page 304 · b13

````text
(1 −λ)λ2
````

### PDF page 326 · book page 304 · b14

````text
ST RT
````

### PDF page 326 · book page 304 · b15

````text
= 1
````

### PDF page 326 · book page 304 · b16

````text
· · ·
````

### PDF page 326 · book page 304 · b17

````text
λT −t−1
````

### PDF page 326 · book page 304 · b18

````text
X
````

### PDF page 326 · book page 304 · b19

````text
Figure 12.9: Sarsa(λ)’s backup diagram. Compare with Figure 12.1.
````

### PDF page 326 · book page 304 · b20

````text
Complete pseudocode for Sarsa(λ) with linear function approximation, binary features,
and either accumulating or replacing traces is given in the box on the next page. This
pseudocode highlights a few optimizations possible in the special case of binary features
(features are either active (=1) or inactive (=0)).
````

### PDF page 326 · book page 304 · b21

````text
Example 12.1: Traces in Gridworld
The use of eligibility traces can substantially
increase the eﬃciency of control algorithms over one-step methods and even over n-step
methods. The reason for this is illustrated by the gridworld example below.
````

### PDF page 326 · book page 304 · b22

````text
Action values increased
````

### PDF page 326 · book page 304 · b23

````text
Action values increased
````

### PDF page 326 · book page 304 · b24

````text
Action values increased
````

### PDF page 326 · book page 304 · b25

````text
Action values increased
````

### PDF page 326 · book page 304 · b26

````text
Path taken
````

### PDF page 326 · book page 304 · b27

````text
Path taken
````

### PDF page 326 · book page 304 · b28

````text
Path taken
````

### PDF page 326 · book page 304 · b29

````text
by one-step Sarsa
````

### PDF page 326 · book page 304 · b30

````text
by one-step Sarsa
````

### PDF page 326 · book page 304 · b31

````text
by one-step Sarsa
````

### PDF page 326 · book page 304 · b32

````text
Action values increased
by Sarsa( ) with =0.9
````

### PDF page 326 · book page 304 · b33

````text
 by 10-step Sarsa
````

### PDF page 326 · book page 304 · b34

````text
Action values increased
by Sarsa( ) with  =0.9
by 10-step Sarsa
````

### PDF page 326 · book page 304 · b35

````text
h
h
````

### PDF page 326 · book page 304 · b36

````text
G
````

### PDF page 326 · book page 304 · b37

````text
G
````

### PDF page 326 · book page 304 · b38

````text
G
G
G
````

### PDF page 326 · book page 304 · b39

````text
G
````

### PDF page 326 · book page 304 · b40

````text
G
G
G
````

### PDF page 326 · book page 304 · b41

````text
The ﬁrst panel shows the path taken by an agent in a single episode. The initial estimated
values were zero, and all rewards were zero except for a positive reward at the goal
location marked by G. The arrows in the other panels show, for various algorithms, which
action-values would be increased, and by how much, upon reaching the goal. A one-step
method would increment only the last action value, whereas an n-step method would
equally increment the last n actions’ values (assuming γ = 1), and an eligibility trace
method would update all the action values up to the beginning of the episode, to di↵erent
degrees, fading with recency. The fading strategy is often the best.
````

### PDF page 326 · book page 304 · visual evidence

Page inventory records 0 embedded image placements and 348 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=326|View original page]]

### PDF page 327 · book page 305 · b01

````text
12.7. Sarsa(λ)
305
````

### PDF page 327 · book page 305 · b02

````text
Sarsa(λ) with binary features and linear function approximation
for estimating w>x ⇡q⇡or q⇤
````

### PDF page 327 · book page 305 · b03

````text
Input: a function F(s, a) returning the set of (indices of) active features for s, a
Input: a policy ⇡
Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1], small " > 0
Initialize: w = (w1, . . . , wd)> 2 Rd (e.g., w = 0), z = (z1, . . . , zd)> 2 Rd
````

### PDF page 327 · book page 305 · b04

````text
Loop for each episode:
````

### PDF page 327 · book page 305 · b05

````text
Initialize S
Choose A ⇠⇡(·|S) or "-greedy according to ˆq(S, ·, w)
z 0
Loop for each step of episode:
````

### PDF page 327 · book page 305 · b06

````text
Take action A, observe R, S0
````

### PDF page 327 · book page 305 · b07

````text
δ R
Loop for i in F(S, A):
````

### PDF page 327 · book page 305 · b08

````text
δ δ −wi
zi zi + 1
(accumulating traces)
or zi 1
(replacing traces)
If S0 is terminal then:
````

### PDF page 327 · book page 305 · b09

````text
w w + ↵δz
Go to next episode
Choose A0 ⇠⇡(·|S0) or "-greedy according to ˆq(S0, ·, w)
Loop for i in F(S0, A0): δ δ + γwi
w w + ↵δz
z γλz
S S0; A A0
````

### PDF page 327 · book page 305 · b10

````text
Exercise 12.6 Modify the pseudocode for Sarsa(λ) to use dutch traces (12.11) without the
````

### PDF page 327 · book page 305 · b11

````text
other distinctive features of a true online algorithm. Assume linear function approximation
and binary features.
⇤
````

### PDF page 327 · book page 305 · b12

````text
Example 12.2: Sarsa(λ) on Mountain Car Figure 12.10 (left) on the next page
shows results with Sarsa(λ) on the Mountain Car task introduced in Example 10.1. The
function approximation, action selection, and environmental details were exactly as in
Chapter 10, and thus it is appropriate to numerically compare these results with the
Chapter 10 results for n-step Sarsa (right side of the ﬁgure). The earlier results varied the
update length n whereas here for Sarsa(λ) we vary the trace parameter λ, which plays
a similar role. The fading-trace bootstrapping strategy of Sarsa(λ) appears to result in
more eﬃcient learning on this problem.
````

### PDF page 327 · book page 305 · b13

````text
There is also an action-value version of our ideal TD method, the online λ-return algo-
rithm (Section 12.4) and its eﬃcient implementation as true online TD(λ) (Section 12.5).
Everything in Section 12.4 goes through without change other than to use the action-value
form of the n-step return given at the beginning of the current section. The analyses in
Sections 12.5 and 12.6 also carry through for action values, the only change being the use
````

### PDF page 327 · book page 305 · visual evidence

Page inventory records 0 embedded image placements and 4 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=327|View original page]]

### PDF page 328 · book page 306 · b01

````text
306
Chapter 12: Eligibility Traces
````

### PDF page 328 · book page 306 · b02

````text
Sarsa(λ) with replacing traces
n-step Sarsa
````

### PDF page 328 · book page 306 · b03

````text
300
````

### PDF page 328 · book page 306 · b04

````text
300
````

### PDF page 328 · book page 306 · b05

````text
n=16
n=1
````

### PDF page 328 · book page 306 · b06

````text
n=8
````

### PDF page 328 · book page 306 · b07

````text
280
````

### PDF page 328 · book page 306 · b08

````text
280
````

### PDF page 328 · book page 306 · b09

````text
λ=.99
λ=.84
````

### PDF page 328 · book page 306 · b10

````text
n=4
````

### PDF page 328 · book page 306 · b11

````text
260
````

### PDF page 328 · book page 306 · b12

````text
260
````

### PDF page 328 · book page 306 · b13

````text
λ=.98
````

### PDF page 328 · book page 306 · b14

````text
n=2
````

### PDF page 328 · book page 306 · b15

````text
n=16
````

### PDF page 328 · book page 306 · b16

````text
240
````

### PDF page 328 · book page 306 · b17

````text
240
````

### PDF page 328 · book page 306 · b18

````text
λ=.92
````

### PDF page 328 · book page 306 · b19

````text
λ=0
````

### PDF page 328 · book page 306 · b20

````text
Mountain Car
Steps per episode
````

### PDF page 328 · book page 306 · b21

````text
averaged over
ﬁrst 50 episodes
````

### PDF page 328 · book page 306 · b22

````text
220
````

### PDF page 328 · book page 306 · b23

````text
220
````

### PDF page 328 · book page 306 · b24

````text
n=1
n=2
n=4
n=8
````

### PDF page 328 · book page 306 · b25

````text
λ=.68
````

### PDF page 328 · book page 306 · b26

````text
0
0.5
1
1.5
````

### PDF page 328 · book page 306 · b27

````text
and 100 runs
````

### PDF page 328 · book page 306 · b28

````text
λ=.84
````

### PDF page 328 · book page 306 · b29

````text
200
````

### PDF page 328 · book page 306 · b30

````text
λ=.96
````

### PDF page 328 · book page 306 · b31

````text
180
````

### PDF page 328 · book page 306 · b32

````text
λ=.92
````

### PDF page 328 · book page 306 · b33

````text
0
0.5
1
1.5
````

### PDF page 328 · book page 306 · b34

````text
0
0.5
1
1.5
````

### PDF page 328 · book page 306 · b35

````text
×  number of tilings (8)
↵
````

### PDF page 328 · book page 306 · b36

````text
×  number of tilings (8)
↵
````

### PDF page 328 · book page 306 · b37

````text
Figure 12.10: Early performance on the Mountain Car task of Sarsa(λ) with replacing traces
and n-step Sarsa (copied from Figure 10.4) as a function of the step size, ↵.
````

### PDF page 328 · book page 306 · b38

````text
of state–action feature vectors xt = x(St, At) instead of state feature vectors xt = x(St).
Pseudocode for the resulting eﬃcient algorithm, called true online Sarsa(λ) is given in
the box on the next page. The ﬁgure below compares the performance of various versions
of Sarsa(λ) on the Mountain Car example.
````

### PDF page 328 · book page 306 · b39

````text
−150
````

### PDF page 328 · book page 306 · b40

````text
7UXHRQOLQH6DUVDλ
````

### PDF page 328 · book page 306 · b41

````text
−200
````

### PDF page 328 · book page 306 · b42

````text
Sarsa(λ) with replacing traces
````

### PDF page 328 · book page 306 · b43

````text
−250
````

### PDF page 328 · book page 306 · b44

````text
Sarsa(λ), replacing, clearing
````

### PDF page 328 · book page 306 · b45

````text
−300
````

### PDF page 328 · book page 306 · b46

````text
Sarsa(λ) with replacing traces
and clearing the traces of other actions
````

### PDF page 328 · book page 306 · b47

````text
Mountain Car
Reward per episode
````

### PDF page 328 · book page 306 · b48

````text
−350
````

### PDF page 328 · book page 306 · b49

````text
Sarsa(λ), replacing, no clearing
````

### PDF page 328 · book page 306 · b50

````text
averaged over
ﬁrst 20 episodes
````

### PDF page 328 · book page 306 · b51

````text
−400
````

### PDF page 328 · book page 306 · b52

````text
and 100 runs
````

### PDF page 328 · book page 306 · b53

````text
−450
````

### PDF page 328 · book page 306 · b54

````text
Sarsa(λ) with accumulating traces
````

### PDF page 328 · book page 306 · b55

````text
−500
````

### PDF page 328 · book page 306 · b56

````text
Sarsa(λ), accumulating
````

### PDF page 328 · book page 306 · b57

````text
0.2
0.4
0.6
0.8
1
1.2
1.4
1.6
1.8
2
−550
````

### PDF page 328 · book page 306 · b58

````text
×  number of tilings (8)
↵
````

### PDF page 328 · book page 306 · b59

````text
Figure 12.11: Summary comparison of Sarsa(λ) algorithms on the Mountain Car task. True
online Sarsa(λ) performed better than regular Sarsa(λ) with both accumulating and replacing
traces. Also included is a version of Sarsa(λ) with replacing traces in which, on each time step,
the traces for the state and the actions not selected were set to zero.
````

### PDF page 328 · book page 306 · visual evidence

Page inventory records 3 embedded image placements and 355 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=328|View original page]]

### PDF page 329 · book page 307 · b01

````text
12.8. Variable λ and γ
307
````

### PDF page 329 · book page 307 · b02

````text
True online Sarsa(λ) for estimating w>x ⇡q⇡or q⇤
````

### PDF page 329 · book page 307 · b03

````text
Input: a feature function x : S+ ⇥A ! Rd such that x(terminal, ·) = 0
Input: a policy ⇡(if estimating q⇡)
Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1], small " > 0
Initialize: w 2 Rd (e.g., w = 0)
````

### PDF page 329 · book page 307 · b04

````text
Loop for each episode:
````

### PDF page 329 · book page 307 · b05

````text
Initialize S
Choose A ⇠⇡(·|S) or "-greedy according to ˆq(S, ·, w)
x x(S, A)
z 0
Qold 0
Loop for each step of episode:
|
Take action A, observe R, S0
````

### PDF page 329 · book page 307 · b06

````text
|
Choose A0 ⇠⇡(·|S0) or "-greedy according to ˆq(S0, ·, w)
|
x0 x(S0, A0)
|
Q w>x
|
Q0 w>x0
````

### PDF page 329 · book page 307 · b07

````text
|
δ R + γQ0 −Q
|
z γλz +
````

### PDF page 329 · book page 307 · b08

````text
#
````

### PDF page 329 · book page 307 · b09

````text
1 −↵γλz>x
$
````

### PDF page 329 · book page 307 · b10

````text
x
|
w w + ↵(δ + Q −Qold)z −↵(Q −Qold)x
|
Qold Q0
````

### PDF page 329 · book page 307 · b11

````text
|
x x0
````

### PDF page 329 · book page 307 · b12

````text
|
A A0
````

### PDF page 329 · book page 307 · b13

````text
until S0 is terminal
````

### PDF page 329 · book page 307 · b14

````text
Finally, there is also a truncated version of Sarsa(λ), called forward Sarsa(λ) (van
Seijen, 2016), which appears to be a particularly e↵ective model-free control method for
use in conjunction with multi-layer artiﬁcial neural networks.
````

### PDF page 329 · book page 307 · b15

````text
12.8
Variable λ and γ
````

### PDF page 329 · book page 307 · b16

````text
We are starting now to reach the end of our development of fundamental TD learning
````

### PDF page 329 · book page 307 · b17

````text
algorithms. To present the ﬁnal algorithms in their most general forms, it is useful to
generalize the degree of bootstrapping and discounting beyond constant parameters to
functions potentially dependent on the state and action. That is, each time step will have
a di↵erent λ and γ, denoted λt and γt. We change notation now so that λ : S⇥A ! [0, 1]
is now a function from states and actions to the unit interval such that λt .= λ(St, At), and
similarly, γ : S ! [0, 1] is a function from states to the unit interval such that γt
````

### PDF page 329 · book page 307 · b18

````text
.= γ(St).
Introducing the function γ, the termination function, is particularly signiﬁcant because
it changes the return, the fundamental random variable whose expectation we seek to
````

### PDF page 329 · book page 307 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=329|View original page]]

### PDF page 330 · book page 308 · b01

````text
308
Chapter 12: Eligibility Traces
````

### PDF page 330 · book page 308 · b02

````text
estimate. Now the return is deﬁned more generally as
````

### PDF page 330 · book page 308 · b03

````text
Gt .= Rt+1 + γt+1Gt+1
````

### PDF page 330 · book page 308 · b04

````text
= Rt+1 + γt+1Rt+2 + γt+1γt+2Rt+3 + γt+1γt+2γt+3Rt+4 + · · ·
````

### PDF page 330 · book page 308 · b05

````text
=
````

### PDF page 330 · book page 308 · b06

````text
Rk+1,
(12.17)
````

### PDF page 330 · book page 308 · b07

````text
γi
````

### PDF page 330 · book page 308 · b08

````text
!
````

### PDF page 330 · book page 308 · b09

````text
i=t+1
````

### PDF page 330 · book page 308 · b10

````text
k=t
````

### PDF page 330 · book page 308 · b11

````text
1
X
````

### PDF page 330 · book page 308 · b12

````text
 
k
Y
````

### PDF page 330 · book page 308 · b13

````text
where, to assure the sums are ﬁnite, we require that Q1
````

### PDF page 330 · book page 308 · b14

````text
k=t γk = 0 with probability one for
all t. One convenient aspect of this deﬁnition is that it enables the episodic setting and
its algorithms to be presented in terms of a single stream of experience, without special
terminal states, start distributions, or termination times. An erstwhile terminal state
becomes a state at which γ(s) = 0 and which transitions to the start distribution. In that
way (and by choosing γ(·) as a constant in all other states) we can recover the classical
episodic setting as a special case. State dependent termination includes other prediction
cases such as pseudo termination, in which we seek to predict a quantity without altering
the ﬂow of the Markov process. Discounted returns can be thought of as such a quantity,
in which case state-dependent termination uniﬁes the episodic and discounted-continuing
cases. (The undiscounted-continuing case still needs some special treatment.)
````

### PDF page 330 · book page 308 · b15

````text
The generalization to variable bootstrapping is not a change in the problem, like
discounting, but a change in the solution strategy. The generalization a↵ects the λ-
returns for states and actions. The new state-based λ-return can be written recursively
as
````

### PDF page 330 · book page 308 · b16

````text
Gλs
````

### PDF page 330 · book page 308 · b17

````text
,
(12.18)
````

### PDF page 330 · book page 308 · b18

````text
.= Rt+1 + γt+1
````

### PDF page 330 · book page 308 · b19

````text
t
````

### PDF page 330 · book page 308 · b20

````text
t+1
````

### PDF page 330 · book page 308 · b21

````text
(1 −λt+1)ˆv(St+1,wt) + λt+1Gλs
````

### PDF page 330 · book page 308 · b22

````text
#
````

### PDF page 330 · book page 308 · b23

````text
$
````

### PDF page 330 · book page 308 · b24

````text
where now we have added the “s” to the superscript λ to remind us that this is a return
that bootstraps from state values, distinguishing it from returns that bootstrap from
action values, which we present below with “a” in the superscript. This equation says
that the λ-return is the ﬁrst reward, undiscounted and una↵ected by bootstrapping, plus
possibly a second term to the extent that we are not discounting at the next state (that
is, according to γt+1; recall that this is zero if the next state is terminal). To the extent
that we aren’t terminating at the next state, we have a second term which is itself divided
into two cases depending on the degree of bootstrapping in the state. To the extent we
are bootstrapping, this term is the estimated value at the state, whereas, to the extent
that we are not bootstrapping, the term is the λ-return for the next time step. The
action-based λ-return is either the Sarsa form
````

### PDF page 330 · book page 308 · b25

````text
Gλa
````

### PDF page 330 · book page 308 · b26

````text
,
(12.19)
````

### PDF page 330 · book page 308 · b27

````text
.= Rt+1 + γt+1
````

### PDF page 330 · book page 308 · b28

````text
t
````

### PDF page 330 · book page 308 · b29

````text
t+1
````

### PDF page 330 · book page 308 · b30

````text
(1 −λt+1)ˆq(St+1, At+1, wt) + λt+1Gλa
````

### PDF page 330 · book page 308 · b31

````text
⇣
````

### PDF page 330 · book page 308 · b32

````text
⌘
````

### PDF page 330 · book page 308 · b33

````text
or the Expected Sarsa form,
````

### PDF page 330 · book page 308 · b34

````text
Gλa
````

### PDF page 330 · book page 308 · b35

````text
,
(12.20)
````

### PDF page 330 · book page 308 · b36

````text
.= Rt+1 + γt+1
````

### PDF page 330 · book page 308 · b37

````text
t
````

### PDF page 330 · book page 308 · b38

````text
t+1
````

### PDF page 330 · book page 308 · b39

````text
(1 −λt+1) ¯Vt(St+1) + λt+1Gλa
````

### PDF page 330 · book page 308 · b40

````text
⇣
````

### PDF page 330 · book page 308 · b41

````text
⌘
````

### PDF page 330 · book page 308 · b42

````text
where (7.8) is generalized to function approximation as
````

### PDF page 330 · book page 308 · b43

````text
¯Vt(s) .=
````

### PDF page 330 · book page 308 · b44

````text
⇡(a|s)ˆq(s, a, wt).
(12.21)
````

### PDF page 330 · book page 308 · b45

````text
a
````

### PDF page 330 · book page 308 · b46

````text
X
````

### PDF page 330 · book page 308 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=330|View original page]]

### PDF page 331 · book page 309 · b01

````text
12.9. O↵-policy Traces with Control Variates
309
````

### PDF page 331 · book page 309 · b02

````text
Exercise 12.7 Generalize the three recursive equations above to their truncated versions,
````

### PDF page 331 · book page 309 · b03

````text
deﬁning Gλs
````

### PDF page 331 · book page 309 · b04

````text
t:h.
⇤
````

### PDF page 331 · book page 309 · b05

````text
t:h and Gλa
````

### PDF page 331 · book page 309 · b06

````text
12.9
O↵-policy Traces with Control Variates
````

### PDF page 331 · book page 309 · b07

````text
The ﬁnal step is to incorporate importance sampling. For methods using non-truncated
λ-returns, there is not a practical option in which the importance-sampling weighting is
applied to the target return (as there is for n-step methods as explained in Section 7.3).
Instead, we move directly to the bootstrapping generalization of per-decision importance
sampling with control variates (Section 7.4).
````

### PDF page 331 · book page 309 · b08

````text
In the state case, our ﬁnal deﬁnition of the λ-return generalizes (12.18), after the model
of (7.13), to
````

### PDF page 331 · book page 309 · b09

````text
Gλs
````

### PDF page 331 · book page 309 · b10

````text
.= ⇢t
````

### PDF page 331 · book page 309 · b11

````text
Rt+1 +γt+1
````

### PDF page 331 · book page 309 · b12

````text
t
````

### PDF page 331 · book page 309 · b13

````text
t+1
````

### PDF page 331 · book page 309 · b14

````text
(1−λt+1)ˆv(St+1,wt)+λt+1Gλs
````

### PDF page 331 · book page 309 · b15

````text
+(1−⇢t)ˆv(St,wt), (12.22)
````

### PDF page 331 · book page 309 · b16

````text
⇣
````

### PDF page 331 · book page 309 · b17

````text
#
````

### PDF page 331 · book page 309 · b18

````text
$⌘
````

### PDF page 331 · book page 309 · b19

````text
where ⇢t = ⇡(At|St)
````

### PDF page 331 · book page 309 · b20

````text
b(At|St) is the usual single-step importance sampling ratio. Much like the
other returns we have seen in this book, this ﬁnal λ-return can be approximated simply
in terms of sums of the state-based TD error,
````

### PDF page 331 · book page 309 · b21

````text
δs
````

### PDF page 331 · book page 309 · b22

````text
t
````

### PDF page 331 · book page 309 · b23

````text
.= Rt+1 + γt+1ˆv(St+1,wt) −ˆv(St,wt),
(12.23)
````

### PDF page 331 · book page 309 · b24

````text
as
````

### PDF page 331 · book page 309 · b25

````text
Gλs
````

### PDF page 331 · book page 309 · b26

````text
δs
````

### PDF page 331 · book page 309 · b27

````text
γiλi⇢i,
(12.24)
````

### PDF page 331 · book page 309 · b28

````text
k
````

### PDF page 331 · book page 309 · b29

````text
t
⇡ˆv(St,wt) + ⇢t
````

### PDF page 331 · book page 309 · b30

````text
i=t+1
````

### PDF page 331 · book page 309 · b31

````text
k=t
````

### PDF page 331 · book page 309 · b32

````text
1
X
````

### PDF page 331 · book page 309 · b33

````text
k
Y
````

### PDF page 331 · book page 309 · b34

````text
with the approximation becoming exact if the approximate value function does not change.
````

### PDF page 331 · book page 309 · b35

````text
Exercise 12.8 Prove that (12.24) becomes exact if the value function does not change.
To save writing, consider the case of t = 0, and use the notation Vk .= ˆv(Sk,w).
⇤
````

### PDF page 331 · book page 309 · b36

````text
Exercise 12.9 The truncated version of the general o↵-policy return is denoted Gλs
````

### PDF page 331 · book page 309 · b37

````text
t:h.
Guess the correct equation, based on (12.24).
⇤
The above form of the λ-return (12.24) is convenient to use in a forward-view update,
````

### PDF page 331 · book page 309 · b38

````text
Gλs
````

### PDF page 331 · book page 309 · b39

````text
wt+1 = wt + ↵
````

### PDF page 331 · book page 309 · b40

````text
t
−ˆv(St,wt)
````

### PDF page 331 · book page 309 · b41

````text
rˆv(St,wt)
````

### PDF page 331 · book page 309 · b42

````text
#
````

### PDF page 331 · book page 309 · b43

````text
$
````

### PDF page 331 · book page 309 · b44

````text
δs
````

### PDF page 331 · book page 309 · b45

````text
γiλi⇢i
````

### PDF page 331 · book page 309 · b46

````text
k
````

### PDF page 331 · book page 309 · b47

````text
⇡wt + ↵⇢t
````

### PDF page 331 · book page 309 · b48

````text
rˆv(St,wt),
````

### PDF page 331 · book page 309 · b49

````text
!
````

### PDF page 331 · book page 309 · b50

````text
i=t+1
````

### PDF page 331 · book page 309 · b51

````text
k=t
````

### PDF page 331 · book page 309 · b52

````text
 1
X
````

### PDF page 331 · book page 309 · b53

````text
k
Y
````

### PDF page 331 · book page 309 · b54

````text
which to the experienced eye looks like an eligibility-based TD update—the product is
like an eligibility trace and it is multiplied by TD errors. But this is just one time step of
a forward view. The relationship that we are looking for is that the forward-view update,
summed over time, is approximately equal to a backward-view update, summed over
time (this relationship is only approximate because again we ignore changes in the value
````

### PDF page 331 · book page 309 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=331|View original page]]

### PDF page 332 · book page 310 · b01

````text
310
Chapter 12: Eligibility Traces
````

### PDF page 332 · book page 310 · b02

````text
function). The sum of the forward-view update over time is
````

### PDF page 332 · book page 310 · b03

````text
↵⇢tδs
````

### PDF page 332 · book page 310 · b04

````text
γiλi⇢i
````

### PDF page 332 · book page 310 · b05

````text
krˆv(St,wt)
````

### PDF page 332 · book page 310 · b06

````text
(wt+1 −wt) ⇡
````

### PDF page 332 · book page 310 · b07

````text
t=0
````

### PDF page 332 · book page 310 · b08

````text
t=0
````

### PDF page 332 · book page 310 · b09

````text
i=t+1
````

### PDF page 332 · book page 310 · b10

````text
k=t
````

### PDF page 332 · book page 310 · b11

````text
1
X
````

### PDF page 332 · book page 310 · b12

````text
1
X
````

### PDF page 332 · book page 310 · b13

````text
1
X
````

### PDF page 332 · book page 310 · b14

````text
k
Y
````

### PDF page 332 · book page 310 · b15

````text
=
````

### PDF page 332 · book page 310 · b16

````text
γiλi⇢i
````

### PDF page 332 · book page 310 · b17

````text
k
````

### PDF page 332 · book page 310 · b18

````text
↵⇢trˆv(St,wt)δs
````

### PDF page 332 · book page 310 · b19

````text
t=0
````

### PDF page 332 · book page 310 · b20

````text
i=t+1
````

### PDF page 332 · book page 310 · b21

````text
k=0
````

### PDF page 332 · book page 310 · b22

````text
1
X
````

### PDF page 332 · book page 310 · b23

````text
k
X
````

### PDF page 332 · book page 310 · b24

````text
k
Y
````

### PDF page 332 · book page 310 · b25

````text
t=x
````

### PDF page 332 · book page 310 · b26

````text
k=x
````

### PDF page 332 · book page 310 · b27

````text
t=x)
````

### PDF page 332 · book page 310 · b28

````text
Py
````

### PDF page 332 · book page 310 · b29

````text
Pk
````

### PDF page 332 · book page 310 · b30

````text
=
````

### PDF page 332 · book page 310 · b31

````text
↵δs
````

### PDF page 332 · book page 310 · b32

````text
(using the summation rule: Py
````

### PDF page 332 · book page 310 · b33

````text
k=t = Py
````

### PDF page 332 · book page 310 · b34

````text
γiλi⇢i,
````

### PDF page 332 · book page 310 · b35

````text
k
````

### PDF page 332 · book page 310 · b36

````text
⇢trˆv(St,wt)
````

### PDF page 332 · book page 310 · b37

````text
t=0
````

### PDF page 332 · book page 310 · b38

````text
i=t+1
````

### PDF page 332 · book page 310 · b39

````text
k=0
````

### PDF page 332 · book page 310 · b40

````text
1
X
````

### PDF page 332 · book page 310 · b41

````text
k
X
````

### PDF page 332 · book page 310 · b42

````text
k
Y
````

### PDF page 332 · book page 310 · b43

````text
which would be in the form of the sum of a backward-view TD update if the entire
expression from the second sum on could be written and updated incrementally as an
eligibility trace, which we now show can be done. That is, we show that if this expression
was the trace at time k, then we could update it from its value at time k −1 by:
````

### PDF page 332 · book page 310 · b44

````text
zk =
````

### PDF page 332 · book page 310 · b45

````text
γiλi⇢i
````

### PDF page 332 · book page 310 · b46

````text
⇢trˆv(St,wt)
````

### PDF page 332 · book page 310 · b47

````text
t=0
````

### PDF page 332 · book page 310 · b48

````text
i=t+1
````

### PDF page 332 · book page 310 · b49

````text
k
X
````

### PDF page 332 · book page 310 · b50

````text
k
Y
````

### PDF page 332 · book page 310 · b51

````text
=
````

### PDF page 332 · book page 310 · b52

````text
⇢trˆv(St,wt)
````

### PDF page 332 · book page 310 · b53

````text
γiλi⇢i
+
⇢krˆv(Sk,wk)
````

### PDF page 332 · book page 310 · b54

````text
t=0
````

### PDF page 332 · book page 310 · b55

````text
i=t+1
````

### PDF page 332 · book page 310 · b56

````text
k−1
X
````

### PDF page 332 · book page 310 · b57

````text
k
Y
````

### PDF page 332 · book page 310 · b58

````text
= γkλk⇢k
````

### PDF page 332 · book page 310 · b59

````text
γiλi⇢i
````

### PDF page 332 · book page 310 · b60

````text
⇢trˆv(St,wt)
````

### PDF page 332 · book page 310 · b61

````text
+
⇢krˆv(Sk,wk)
````

### PDF page 332 · book page 310 · b62

````text
t=0
````

### PDF page 332 · book page 310 · b63

````text
i=t+1
````

### PDF page 332 · book page 310 · b64

````text
k−1
X
````

### PDF page 332 · book page 310 · b65

````text
k−1
Y
````

### PDF page 332 · book page 310 · b66

````text
,
````

### PDF page 332 · book page 310 · b67

````text
= ⇢k
````

### PDF page 332 · book page 310 · b68

````text
|
{z
}
zk−1
````

### PDF page 332 · book page 310 · b69

````text
γkλkzk−1 + rˆv(Sk,wk)
````

### PDF page 332 · book page 310 · b70

````text
#
````

### PDF page 332 · book page 310 · b71

````text
$
````

### PDF page 332 · book page 310 · b72

````text
which, changing the index from k to t, is the general accumulating trace update for state
values:
````

### PDF page 332 · book page 310 · b73

````text
,
(12.25)
````

### PDF page 332 · book page 310 · b74

````text
zt .= ⇢t
````

### PDF page 332 · book page 310 · b75

````text
γtλtzt−1 + rˆv(St,wt)
````

### PDF page 332 · book page 310 · b76

````text
#
````

### PDF page 332 · book page 310 · b77

````text
$
````

### PDF page 332 · book page 310 · b78

````text
This eligibility trace, together with the usual semi-gradient parameter-update rule for
TD(λ) (12.7), forms a general TD(λ) algorithm that can be applied to either on-policy or
o↵-policy data. In the on-policy case, the algorithm is exactly TD(λ) because ⇢t is alway
1 and (12.25) becomes the usual accumulating trace (12.5) (extended to variable λ and
γ). In the o↵-policy case, the algorithm often works well but, as a semi-gradient method,
is not guaranteed to be stable. In the next few sections we will consider extensions of it
that do guarantee stability.
````

### PDF page 332 · book page 310 · b79

````text
A very similar series of steps can be followed to derive the o↵-policy eligibility traces
for action-value methods and corresponding general Sarsa(λ) algorithms. One could start
with either recursive form for the general action-based λ-return, (12.19) or (12.20), but
the latter (the Expected Sarsa form) works out to be simpler. We extend (12.20) to the
````

### PDF page 332 · book page 310 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=332|View original page]]

### PDF page 333 · book page 311 · b01

````text
12.9. O↵-policy Traces with Control Variates
311
````

### PDF page 333 · book page 311 · b02

````text
o↵-policy case after the model of (7.14) to produce
````

### PDF page 333 · book page 311 · b03

````text
Gλa
````

### PDF page 333 · book page 311 · b04

````text
⇢t+1Gλa
````

### PDF page 333 · book page 311 · b05

````text
.= Rt+1+γt+1
````

### PDF page 333 · book page 311 · b06

````text
t
````

### PDF page 333 · book page 311 · b07

````text
(1−λt+1) ¯Vt(St+1)+λt+1
````

### PDF page 333 · book page 311 · b08

````text
t+1+ ¯Vt(St+1)−⇢t+1ˆq(St+1, At+1, wt)
````

### PDF page 333 · book page 311 · b09

````text
⇣
````

### PDF page 333 · book page 311 · b10

````text
⇤⌘
````

### PDF page 333 · book page 311 · b11

````text
⇥
````

### PDF page 333 · book page 311 · b12

````text
Gλa
````

### PDF page 333 · book page 311 · b13

````text
(12.26)
````

### PDF page 333 · book page 311 · b14

````text
¯Vt(St+1) + λt+1⇢t+1
````

### PDF page 333 · book page 311 · b15

````text
= Rt+1 + γt+1
````

### PDF page 333 · book page 311 · b16

````text
t+1 −ˆq(St+1, At+1, wt)
````

### PDF page 333 · book page 311 · b17

````text
⇣
````

### PDF page 333 · book page 311 · b18

````text
⇥
````

### PDF page 333 · book page 311 · b19

````text
⇤⌘
````

### PDF page 333 · book page 311 · b20

````text
where ¯Vt(St+1) is as given by (12.21). Again the λ-return can be written approximately
as the sum of TD errors,
````

### PDF page 333 · book page 311 · b21

````text
Gλa
````

### PDF page 333 · book page 311 · b22

````text
δa
````

### PDF page 333 · book page 311 · b23

````text
γiλi⇢i,
(12.27)
````

### PDF page 333 · book page 311 · b24

````text
k
````

### PDF page 333 · book page 311 · b25

````text
t
⇡ˆq(St, At, wt) +
````

### PDF page 333 · book page 311 · b26

````text
i=t+1
````

### PDF page 333 · book page 311 · b27

````text
k=t
````

### PDF page 333 · book page 311 · b28

````text
1
X
````

### PDF page 333 · book page 311 · b29

````text
k
Y
````

### PDF page 333 · book page 311 · b30

````text
using the expectation form of the action-based TD error:
````

### PDF page 333 · book page 311 · b31

````text
δa
````

### PDF page 333 · book page 311 · b32

````text
t = Rt+1 + γt+1 ¯Vt(St+1) −ˆq(St, At, wt).
(12.28)
````

### PDF page 333 · book page 311 · b33

````text
As before, the approximation becomes exact if the approximate value function does not
change.
````

### PDF page 333 · book page 311 · b34

````text
Exercise 12.10 Prove that (12.27) becomes exact if the value function does not change.
To save writing, consider the case of t = 0, and use the notation Qk = ˆq(Sk, Ak, w). Hint:
Start by writing out δa
````

### PDF page 333 · book page 311 · b35

````text
0 and Gλa
0 , then Gλa
0 −Q0.
⇤
````

### PDF page 333 · book page 311 · b36

````text
Exercise 12.11 The truncated version of the general o↵-policy return is denoted Gλa
````

### PDF page 333 · book page 311 · b37

````text
t:h.
Guess the correct equation for it, based on (12.27).
⇤
Using steps entirely analogous to those for the state case, one can write a forward-view
update based on (12.27), transform the sum of the updates using the summation rule,
and ﬁnally derive the following form for the eligibility trace for action values:
````

### PDF page 333 · book page 311 · b38

````text
zt .= γtλt⇢tzt−1 + rˆq(St, At, wt).
(12.29)
````

### PDF page 333 · book page 311 · b39

````text
This eligibility trace, together with the expectation-based TD error (12.28) and the usual
semi-gradient parameter-update rule (12.7), forms an elegant, eﬃcient Expected Sarsa(λ)
algorithm that can be applied to either on-policy or o↵-policy data. It is probably the
best algorithm of this type at the current time (though of course it is not guaranteed to
be stable until combined in some way with one of the methods presented in the following
sections). In the on-policy case with constant λ and γ, and the usual state–action TD
error (12.16), the algorithm would be identical to the Sarsa(λ) algorithm presented in
Section 12.7.
````

### PDF page 333 · book page 311 · b40

````text
Exercise 12.12 Show in detail the steps outlined above for deriving (12.29) from (12.27).
````

### PDF page 333 · book page 311 · b41

````text
Start with the update (12.15), substitute Gλa
````

### PDF page 333 · book page 311 · b42

````text
t
from (12.26) for Gλ
````

### PDF page 333 · book page 311 · b43

````text
t , then follow similar
steps as led to (12.25).
⇤
At λ = 1, these algorithms become closely related to corresponding Monte Carlo
algorithms. One might expect that an exact equivalence would hold for episodic problems
and o↵-line updating, but in fact the relationship is subtler and slightly weaker than that.
Under these most favorable conditions still there is not an episode by episode equiva-
lence of updates, only of their expectations. This should not be surprising as these methods
````

### PDF page 333 · book page 311 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=333|View original page]]

### PDF page 334 · book page 312 · b01

````text
312
Chapter 12: Eligibility Traces
````

### PDF page 334 · book page 312 · b02

````text
make irrevocable updates as a trajectory unfolds, whereas true Monte Carlo methods
would make no update for a trajectory if any action within it has zero probability under
the target policy. In particular, all of these methods, even at λ = 1, still bootstrap in
the sense that their targets depend on the current value estimates—it’s just that the
dependence cancels out in expected value. Whether this is a good or bad property in
practice is another question. Recently, methods have been proposed that do achieve an
exact equivalence (Sutton, Mahmood, Precup and van Hasselt, 2014). These methods
require an additional vector of “provisional weights” that keep track of updates which
have been made but may need to be retracted (or emphasized) depending on the actions
taken later. The state and state–action versions of these methods are called PTD(λ) and
PQ(λ) respectively, where the ‘P’ stands for Provisional.
````

### PDF page 334 · book page 312 · b03

````text
The practical consequences of all these new o↵-policy methods have not yet been
established. Undoubtedly, issues of high variance will arise as they do in all o↵-policy
methods using importance sampling (Section 11.9).
````

### PDF page 334 · book page 312 · b04

````text
If λ < 1, then all these o↵-policy algorithms involve bootstrapping and the deadly
triad applies (Section 11.3), meaning that they can be guaranteed stable only for the
tabular case, for state aggregation, and for other limited forms of function approximation.
For linear and more-general forms of function approximation the parameter vector may
diverge to inﬁnity as in the examples in Chapter 11. As we discussed there, the challenge
of o↵-policy learning has two parts. O↵-policy eligibility traces deal e↵ectively with the
ﬁrst part of the challenge, correcting for the expected value of the targets, but not at
all with the second part of the challenge, having to do with the distribution of updates.
Algorithmic strategies for meeting the second part of the challenge of o↵-policy learning
with eligibility traces are summarized in Section 12.11.
````

### PDF page 334 · book page 312 · b05

````text
Exercise 12.13
What are the dutch-trace and replacing-trace versions of o↵-policy
eligibility traces for state-value and action-value methods?
⇤
````

### PDF page 334 · book page 312 · b06

````text
12.10
Watkins’s Q(λ) to Tree-Backup(λ)
````

### PDF page 334 · book page 312 · b07

````text
Several methods have been proposed over the years to extend Q-learning to eligibility
traces. The original is Watkins’s Q(λ), which decays its eligibility traces in the usual way
as long as a greedy action was taken, then cuts the traces to zero after the ﬁrst non-greedy
action. The backup diagram for Watkins’s Q(λ) is shown in Figure 12.12. In Chapter 6,
we uniﬁed Q-learning and Expected Sarsa in the o↵-policy version of the latter, which
includes Q-learning as a special case, and generalizes it to arbitrary target policies, and
in the previous section of this chapter we completed our treatment of Expected Sarsa by
generalizing it to o↵-policy eligibility traces. In Chapter 7, however, we distinguished
n-step Expected Sarsa from n-step Tree Backup, where the latter retained the property
````

### PDF page 334 · book page 312 · b08

````text
of not using importance sampling. It remains then to present the eligibility trace version
of Tree Backup, which we will call Tree-Backup(λ), or TB(λ) for short. This is arguably
the true successor to Q-learning because it retains its appealing absence of importance
sampling even though it can be applied to o↵-policy data.
````

### PDF page 334 · book page 312 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=334|View original page]]

### PDF page 335 · book page 313 · b01

````text
12.10.
Watkins’s Q(λ) to Tree-Backup(λ)
313
````

### PDF page 335 · book page 313 · b02

````text
Watkins’s Q(λ)
````

### PDF page 335 · book page 313 · b03

````text
St At
````

### PDF page 335 · book page 313 · b04

````text
St+1 Rt+1
````

### PDF page 335 · book page 313 · b05

````text
At+1
````

### PDF page 335 · book page 313 · b06

````text
1 −λ
````

### PDF page 335 · book page 313 · b07

````text
St+2 Rt+2
````

### PDF page 335 · book page 313 · b08

````text
OR
````

### PDF page 335 · book page 313 · b09

````text
At+2
````

### PDF page 335 · book page 313 · b10

````text
· · ·
````

### PDF page 335 · book page 313 · b11

````text
(1 −λ)λ
````

### PDF page 335 · book page 313 · b12

````text
· · ·
````

### PDF page 335 · book page 313 · b13

````text
· · ·
````

### PDF page 335 · book page 313 · b14

````text
(1 −λ)λ2
````

### PDF page 335 · book page 313 · b15

````text
ST RT
````

### PDF page 335 · book page 313 · b16

````text
St+n Rt+n
````

### PDF page 335 · book page 313 · b17

````text
= 1
````

### PDF page 335 · book page 313 · b18

````text
· · ·
````

### PDF page 335 · book page 313 · b19

````text
λT −t−1
````

### PDF page 335 · book page 313 · b20

````text
First non-greedy action
````

### PDF page 335 · book page 313 · b21

````text
X
````

### PDF page 335 · book page 313 · b22

````text
λn−1
````

### PDF page 335 · book page 313 · b23

````text
Figure 12.12: The backup diagram for Watkins’s Q(λ). The series of component updates ends
either with the end of the episode or with the ﬁrst nongreedy action, whichever comes ﬁrst.
````

### PDF page 335 · book page 313 · b24

````text
The concept of TB(λ) is straightforward. As shown in its backup diagram in Fig-
ure 12.13, the tree-backup updates of each length (from Section 7.5) are weighted in the
usual way dependent on the bootstrapping parameter λ. To get the detailed equations,
with the right indices on the general bootstrapping and discounting parameters, it is
best to start with a recursive form (12.20) for the λ-return using action values, and then
expand the bootstrapping case of the target after the model of (7.16):
````

### PDF page 335 · book page 313 · b25

````text
Gλa
````

### PDF page 335 · book page 313 · b26

````text
.= Rt+1+γt+1
````

### PDF page 335 · book page 313 · b27

````text
t
````

### PDF page 335 · book page 313 · b28

````text
t+1
````

### PDF page 335 · book page 313 · b29

````text
(1−λt+1) ¯Vt(St+1)+λt+1
````

### PDF page 335 · book page 313 · b30

````text
⇡(a|St+1)ˆq(St+1, a, wt)+⇡(At+1|St+1)Gλa
````

### PDF page 335 · book page 313 · b31

````text
✓
````

### PDF page 335 · book page 313 · b32

````text
i◆
````

### PDF page 335 · book page 313 · b33

````text
a6=At+1
````

### PDF page 335 · book page 313 · b34

````text
h X
````

### PDF page 335 · book page 313 · b35

````text
Gλa
````

### PDF page 335 · book page 313 · b36

````text
= Rt+1 + γt+1
````

### PDF page 335 · book page 313 · b37

````text
¯Vt(St+1) + λt+1⇡(At+1|St+1)
````

### PDF page 335 · book page 313 · b38

````text
t+1 −ˆq(St+1, At+1, wt)
````

### PDF page 335 · book page 313 · b39

````text
✓
````

### PDF page 335 · book page 313 · b40

````text
⇣
````

### PDF page 335 · book page 313 · b41

````text
⌘◆
````

### PDF page 335 · book page 313 · b42

````text
As per the usual pattern, it can also be written approximately (ignoring changes in the
approximate value function) as a sum of TD errors,
````

### PDF page 335 · book page 313 · b43

````text
Gλa
````

### PDF page 335 · book page 313 · b44

````text
δa
````

### PDF page 335 · book page 313 · b45

````text
k
````

### PDF page 335 · book page 313 · b46

````text
t
⇡ˆq(St, At, wt) +
````

### PDF page 335 · book page 313 · b47

````text
γiλi⇡(Ai|Si),
````

### PDF page 335 · book page 313 · b48

````text
i=t+1
````

### PDF page 335 · book page 313 · b49

````text
k=t
````

### PDF page 335 · book page 313 · b50

````text
1
X
````

### PDF page 335 · book page 313 · b51

````text
k
Y
````

### PDF page 335 · book page 313 · b52

````text
using the expectation form of the action-based TD error (12.28).
````

### PDF page 335 · book page 313 · b53

````text
Following the same steps as in the previous section, we arrive at a special eligibility
trace update involving the target-policy probabilities of the selected actions,
````

### PDF page 335 · book page 313 · b54

````text
zt .= γtλt⇡(At|St)zt−1 + rˆq(St, At, wt).
````

### PDF page 335 · book page 313 · visual evidence

Page inventory records 0 embedded image placements and 155 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=335|View original page]]

### PDF page 336 · book page 314 · b01

````text
314
Chapter 12: Eligibility Traces
````

### PDF page 336 · book page 314 · b02

````text
Tree Backup(λ)
````

### PDF page 336 · book page 314 · b03

````text
St At
````

### PDF page 336 · book page 314 · b04

````text
St+1 Rt+1
````

### PDF page 336 · book page 314 · b05

````text
At+1
````

### PDF page 336 · book page 314 · b06

````text
1 −λ
````

### PDF page 336 · book page 314 · b07

````text
St+2 Rt+2
````

### PDF page 336 · book page 314 · b08

````text
At+2
````

### PDF page 336 · book page 314 · b09

````text
· · ·
````

### PDF page 336 · book page 314 · b10

````text
(1 −λ)λ
````

### PDF page 336 · book page 314 · b11

````text
· · ·
````

### PDF page 336 · book page 314 · b12

````text
ST −1
````

### PDF page 336 · book page 314 · b13

````text
(1 −λ)λ2
````

### PDF page 336 · book page 314 · b14

````text
AT −1
````

### PDF page 336 · book page 314 · b15

````text
ST RT
````

### PDF page 336 · book page 314 · b16

````text
· · ·
````

### PDF page 336 · book page 314 · b17

````text
= 1
````

### PDF page 336 · book page 314 · b18

````text
λT −t−1
````

### PDF page 336 · book page 314 · b19

````text
X
````

### PDF page 336 · book page 314 · b20

````text
Figure 12.13: The backup diagram for the λ version of the Tree Backup algorithm.
````

### PDF page 336 · book page 314 · b21

````text
This, together with the usual parameter-update rule (12.7), deﬁnes the TB(λ) algorithm.
Like all semi-gradient algorithms, TB(λ) is not guaranteed to be stable when used with
o↵-policy data and with a powerful function approximator. To obtain those assurances,
TB(λ) would have to be combined with one of the methods presented in the next section.
````

### PDF page 336 · book page 314 · b22

````text
⇤Exercise 12.14 How might Double Expected Sarsa be extended to eligibility traces? ⇤
````

### PDF page 336 · book page 314 · b23

````text
12.11
Stable O↵-policy Methods with Traces
````

### PDF page 336 · book page 314 · b24

````text
Several methods using eligibility traces have been proposed that achieve guarantees
of stability under o↵-policy training, and here we present four of the most important
using this book’s standard notation, including general bootstrapping and discounting
functions. All are based on either the Gradient-TD or the Emphatic-TD ideas presented
in Sections 11.7 and 11.8. All the algorithms assume linear function approximation,
though extensions to nonlinear function approximation can also be found in the literature.
````

### PDF page 336 · book page 314 · b25

````text
GTD(λ) is the eligibility-trace algorithm analogous to TDC, the better of the two
state-value Gradient-TD prediction algorithms discussed in Section 11.7. Its goal is to
learn a parameter wt such that ˆv(s,w) .= w>
````

### PDF page 336 · book page 314 · b26

````text
t x(s) ⇡v⇡(s), even from data that is due to
following another policy b. Its update is
````

### PDF page 336 · book page 314 · b27

````text
z>
````

### PDF page 336 · book page 314 · b28

````text
xt+1,
````

### PDF page 336 · book page 314 · b29

````text
wt+1 .= wt + ↵δs
````

### PDF page 336 · book page 314 · b30

````text
t vt
````

### PDF page 336 · book page 314 · b31

````text
t zt −↵γt+1(1 −λt+1)
````

### PDF page 336 · book page 314 · b32

````text
#
````

### PDF page 336 · book page 314 · b33

````text
$
````

### PDF page 336 · book page 314 · visual evidence

Page inventory records 0 embedded image placements and 251 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=336|View original page]]

### PDF page 337 · book page 315 · b01

````text
12.11.
Stable O↵-policy Methods with Traces
315
````

### PDF page 337 · book page 315 · b02

````text
with δs
````

### PDF page 337 · book page 315 · b03

````text
t , zt, and ⇢t deﬁned in the usual ways for state values (12.23) (12.25) (11.1), and
````

### PDF page 337 · book page 315 · b04

````text
v>
````

### PDF page 337 · book page 315 · b05

````text
xt,
(12.30)
````

### PDF page 337 · book page 315 · b06

````text
vt+1 .= vt + βδs
````

### PDF page 337 · book page 315 · b07

````text
t xt
````

### PDF page 337 · book page 315 · b08

````text
t zt −β
````

### PDF page 337 · book page 315 · b09

````text
#
````

### PDF page 337 · book page 315 · b10

````text
$
````

### PDF page 337 · book page 315 · b11

````text
where, as in Section 11.7, v 2 Rd is a vector of the same dimension as w, initialized to
v0 = 0, and β > 0 is a second step-size parameter.
````

### PDF page 337 · book page 315 · b12

````text
GQ(λ) is the Gradient-TD algorithm for action values with eligibility traces. Its goal
is to learn a parameter wt such that ˆq(s, a, wt) .= w>
````

### PDF page 337 · book page 315 · b13

````text
t x(s, a) ⇡q⇡(s, a) from o↵-policy
data. If the target policy is "-greedy, or otherwise biased toward the greedy policy for ˆq,
then GQ(λ) can be used as a control algorithm. Its update is
````

### PDF page 337 · book page 315 · b14

````text
z>
````

### PDF page 337 · book page 315 · b15

````text
wt+1 .= wt + ↵δa
````

### PDF page 337 · book page 315 · b16

````text
t vt
````

### PDF page 337 · book page 315 · b17

````text
t zt −↵γt+1(1 −λt+1)
````

### PDF page 337 · book page 315 · b18

````text
#
````

### PDF page 337 · book page 315 · b19

````text
$ ¯xt+1,
````

### PDF page 337 · book page 315 · b20

````text
where ¯xt is the average feature vector for St under the target policy,
````

### PDF page 337 · book page 315 · b21

````text
¯xt .=
````

### PDF page 337 · book page 315 · b22

````text
⇡(a|St)x(St, a),
````

### PDF page 337 · book page 315 · b23

````text
a
````

### PDF page 337 · book page 315 · b24

````text
X
````

### PDF page 337 · book page 315 · b25

````text
δa
````

### PDF page 337 · book page 315 · b26

````text
t is the expectation form of the TD error, which can be written
````

### PDF page 337 · book page 315 · b27

````text
δa
````

### PDF page 337 · book page 315 · b28

````text
.= Rt+1 + γt+1w>
````

### PDF page 337 · book page 315 · b29

````text
t
````

### PDF page 337 · book page 315 · b30

````text
t xt,
````

### PDF page 337 · book page 315 · b31

````text
t ¯xt+1 −w>
````

### PDF page 337 · book page 315 · b32

````text
zt is deﬁned in the usual way for action values (12.29), and the rest is as in GTD(λ),
including the update for vt (12.30).
````

### PDF page 337 · book page 315 · b33

````text
HTD(λ) is a hybrid state-value algorithm combining aspects of GTD(λ) and TD(λ). Its
most appealing feature is that it is a strict generalization of TD(λ) to o↵-policy learning,
meaning that if the behavior policy happens to be the same as the target policy, then
HTD(λ) becomes the same as TD(λ), which is not true for GTD(λ). This is appealing
because TD(λ) is often faster than GTD(λ) when both algorithms converge, and TD(λ)
requires setting only a single step size. HTD(λ) is deﬁned by
````

### PDF page 337 · book page 315 · b34

````text
wt+1 .= wt + ↵δs
````

### PDF page 337 · book page 315 · b35

````text
t)>vt
````

### PDF page 337 · book page 315 · b36

````text
t zt + ↵
````

### PDF page 337 · book page 315 · b37

````text
(zt −zb
````

### PDF page 337 · book page 315 · b38

````text
(xt −γt+1xt+1),
````

### PDF page 337 · book page 315 · b39

````text
#
````

### PDF page 337 · book page 315 · b40

````text
$
````

### PDF page 337 · book page 315 · b41

````text
zb
````

### PDF page 337 · book page 315 · b42

````text
>vt
````

### PDF page 337 · book page 315 · b43

````text
vt+1 .= vt + βδs
````

### PDF page 337 · book page 315 · b44

````text
t
````

### PDF page 337 · book page 315 · b45

````text
t zt −β
````

### PDF page 337 · book page 315 · b46

````text
(xt −γt+1xt+1),
with v0 .= 0,
````

### PDF page 337 · book page 315 · b47

````text
⇣
````

### PDF page 337 · book page 315 · b48

````text
⌘
````

### PDF page 337 · book page 315 · b49

````text
zt .= ⇢t
````

### PDF page 337 · book page 315 · b50

````text
γtλtzt−1 + xt
````

### PDF page 337 · book page 315 · b51

````text
,
with z−1 .= 0,
````

### PDF page 337 · book page 315 · b52

````text
zb
````

### PDF page 337 · book page 315 · b53

````text
.= 0,
````

### PDF page 337 · book page 315 · b54

````text
.= γtλtzb
````

### PDF page 337 · book page 315 · b55

````text
t
````

### PDF page 337 · book page 315 · b56

````text
#
````

### PDF page 337 · book page 315 · b57

````text
$
````

### PDF page 337 · book page 315 · b58

````text
t−1 + xt,
with zb
````

### PDF page 337 · book page 315 · b59

````text
−1
````

### PDF page 337 · book page 315 · b60

````text
where β > 0 again is a second step-size parameter. In addition to the second set of
weights, vt, HTD(λ) also has a second set of eligibility traces, zb
````

### PDF page 337 · book page 315 · b61

````text
t. These are conventional
accumulating eligibility traces for the behavior policy and become equal to zt if all the ⇢t
are 1, which causes the last term in the wt update to be zero and the overall update to
reduce to TD(λ).
````

### PDF page 337 · book page 315 · b62

````text
Emphatic TD(λ) is the extension of the one-step Emphatic-TD algorithm (Sections
9.11 and 11.8) to eligibility traces. The resultant algorithm retains strong o↵-policy
convergence guarantees while enabling any degree of bootstrapping, albeit at the cost of
````

### PDF page 337 · book page 315 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=337|View original page]]

### PDF page 338 · book page 316 · b01

````text
316
Chapter 12: Eligibility Traces
````

### PDF page 338 · book page 316 · b02

````text
high variance and potentially slow convergence. Emphatic TD(λ) is deﬁned by
````

### PDF page 338 · book page 316 · b03

````text
wt+1 .= wt + ↵δtzt
````

### PDF page 338 · book page 316 · b04

````text
δt .= Rt+1 + γt+1w>
````

### PDF page 338 · book page 316 · b05

````text
t xt+1 −w>
````

### PDF page 338 · book page 316 · b06

````text
t xt
zt .= ⇢t
````

### PDF page 338 · book page 316 · b07

````text
γtλtzt−1 + Mtxt
````

### PDF page 338 · book page 316 · b08

````text
,
with z−1 .= 0,
````

### PDF page 338 · book page 316 · b09

````text
#
````

### PDF page 338 · book page 316 · b10

````text
$
````

### PDF page 338 · book page 316 · b11

````text
Mt .= λtIt + (1 −λt)Ft
````

### PDF page 338 · book page 316 · b12

````text
Ft .= ⇢t−1γtFt−1 + It,
with F0 .= i(S0),
````

### PDF page 338 · book page 316 · b13

````text
where Mt ≥0 is the general form of emphasis, Ft ≥0 is termed the followon trace, and
It ≥0 is the interest, as described in Section 11.8. Note that Mt, like δt, is not really an
additional memory variable. It can be removed from the algorithm by substituting its
deﬁnition into the eligibility-trace equation. Pseudocode and software for the true online
version of Emphatic-TD(λ) are available on the web (Sutton, 2015b).
````

### PDF page 338 · book page 316 · b14

````text
In the on-policy case (⇢t = 1, for all t), Emphatic-TD(λ) is similar to conventional
TD(λ), but still signiﬁcantly di↵erent. In fact, whereas Emphatic-TD(λ) is guaranteed
to converge for all state-dependent λ functions, TD(λ) is not. TD(λ) is guaranteed
convergent only for all constant λ. See Yu’s counterexample (Ghiassian, Raﬁee, and
Sutton, 2016).
````

### PDF page 338 · book page 316 · b15

````text
12.12
Implementation Issues
````

### PDF page 338 · book page 316 · b16

````text
It might at ﬁrst appear that tabular methods using eligibility traces are much more
complex than one-step methods. A naive implementation would require every state (or
state–action pair) to update both its value estimate and its eligibility trace on every time
step. This would not be a problem for implementations on single-instruction, multiple-
data, parallel computers or in plausible artiﬁcial neural network (ANN) implementations,
but it is a problem for implementations on conventional serial computers. Fortunately,
for typical values of λ and γ the eligibility traces of almost all states are almost always
nearly zero; only those states that have recently been visited will have traces signiﬁcantly
greater than zero and only these few states need to be updated to closely approximate
these algorithms.
````

### PDF page 338 · book page 316 · b17

````text
In practice, then, implementations on conventional computers may keep track of and
update only the few traces that are signiﬁcantly greater than zero. Using this trick, the
computational expense of using traces in tabular methods is typically just a few times
that of a one-step method. The exact multiple of course depends on λ and γ and on the
expense of the other computations. Note that the tabular case is in some sense the worst
case for the computational complexity of eligibility traces. When function approximation
is used, the computational advantages of not using traces generally decrease. For example,
if ANNs and backpropagation are used, then eligibility traces generally cause only a
doubling of the required memory and computation per step. Truncated λ-return methods
(Section 12.3) can be computationally eﬃcient on conventional computers though they
````

### PDF page 338 · book page 316 · b18

````text
always require some additional memory.
````

### PDF page 338 · book page 316 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=338|View original page]]

### PDF page 339 · book page 317 · b01

````text
12.13.
Conclusions
317
````

### PDF page 339 · book page 317 · b02

````text
12.13
Conclusions
````

### PDF page 339 · book page 317 · b03

````text
Eligibility traces in conjunction with TD errors provide an eﬃcient, incremental way of
shifting and choosing between Monte Carlo and TD methods. The n-step methods of
Chapter 7 also enabled this, but eligibility trace methods are more general, often faster to
learn, and o↵er di↵erent computational complexity tradeo↵s. This chapter has o↵ered an
introduction to the elegant, emerging theoretical understanding of eligibility traces for on-
and o↵-policy learning and for variable bootstrapping and discounting. One aspect of this
elegant theory is true online methods, which exactly reproduce the behavior of expensive
ideal methods while retaining the computational congeniality of conventional TD methods.
Another aspect is the possibility of derivations that automatically convert from intuitive
forward-view methods to more eﬃcient incremental backward-view algorithms.
We
illustrated this general idea in a derivation that started with a classical, expensive Monte
Carlo algorithm and ended with a cheap incremental non-TD implementation using the
same novel eligibility trace used in true online TD methods.
````

### PDF page 339 · book page 317 · b04

````text
As we mentioned in Chapter 5, Monte Carlo methods may have advantages in non-
Markov tasks because they do not bootstrap. Because eligibility traces make TD methods
more like Monte Carlo methods, they also can have advantages in these cases. If one
wants to use TD methods because of their other advantages, but the task is at least
partially non-Markov, then the use of an eligibility trace method is indicated. Eligibility
traces are the ﬁrst line of defense against both long-delayed rewards and non-Markov
tasks.
````

### PDF page 339 · book page 317 · b05

````text
By adjusting λ, we can place eligibility trace methods anywhere along a continuum
from Monte Carlo to one-step TD methods. Where shall we place them? We do not yet
have a good theoretical answer to this question, but a clear empirical answer appears to
be emerging. On tasks with many steps per episode, or many steps within the half-life of
discounting, it appears signiﬁcantly better to use eligibility traces than not to (e.g., see
Figure 12.14). On the other hand, if the traces are so long as to produce a pure Monte
Carlo method, or nearly so, then performance degrades sharply. An intermediate mixture
appears to be the best choice. Eligibility traces should be used to bring us toward Monte
Carlo methods, but not all the way there. In the future it may be possible to more ﬁnely
vary the trade-o↵between TD and Monte Carlo methods by using variable λ, but at
present it is not clear how this can be done reliably and usefully.
````

### PDF page 339 · book page 317 · b06

````text
Methods using eligibility traces require more computation than one-step methods, but
in return they o↵er signiﬁcantly faster learning, particularly when rewards are delayed by
many steps. Thus it often makes sense to use eligibility traces when data are scarce and
cannot be repeatedly processed, as is often the case in online applications. On the other
hand, in o↵-line applications in which data can be generated cheaply, perhaps from an
inexpensive simulation, then it often does not pay to use eligibility traces. In these cases
the objective is not to get more out of a limited amount of data, but simply to process as
much data as possible as quickly as possible. In these cases the speedup per datum due to
traces is typically not worth their computational cost, and one-step methods are favored.
````

### PDF page 339 · book page 317 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=339|View original page]]

### PDF page 340 · book page 318 · b01

````text
318
Chapter 12: Eligibility Traces
````

### PDF page 340 · book page 318 · b02

````text
MOUNTAIN CAR
````

### PDF page 340 · book page 318 · b03

````text
RANDOM WALK
````

### PDF page 340 · book page 318 · b04

````text
700
````

### PDF page 340 · book page 318 · b05

````text
0.5
````

### PDF page 340 · book page 318 · b06

````text
650
````

### PDF page 340 · book page 318 · b07

````text
0.4
````

### PDF page 340 · book page 318 · b08

````text
600
````

### PDF page 340 · book page 318 · b09

````text
accumulating
````

### PDF page 340 · book page 318 · b10

````text
accumulating
````

### PDF page 340 · book page 318 · b11

````text
traces  
````

### PDF page 340 · book page 318 · b12

````text
traces 
````

### PDF page 340 · book page 318 · b13

````text
 Steps per
````

### PDF page 340 · book page 318 · b14

````text
550
````

### PDF page 340 · book page 318 · b15

````text
RMS error
````

### PDF page 340 · book page 318 · b16

````text
episode
````

### PDF page 340 · book page 318 · b17

````text
0.3
````

### PDF page 340 · book page 318 · b18

````text
500
````

### PDF page 340 · book page 318 · b19

````text
450
````

### PDF page 340 · book page 318 · b20

````text
replacing
````

### PDF page 340 · book page 318 · b21

````text
replacing
````

### PDF page 340 · book page 318 · b22

````text
0.2
````

### PDF page 340 · book page 318 · b23

````text
traces
````

### PDF page 340 · book page 318 · b24

````text
traces
````

### PDF page 340 · book page 318 · b25

````text
400
````

### PDF page 340 · book page 318 · b26

````text
0
0.2
0.4
0.6
0.8
1
!
````

### PDF page 340 · book page 318 · b27

````text
0
0.2
0.4
0.6
0.8
1
!
````

### PDF page 340 · book page 318 · b28

````text
CART AND POLE
````

### PDF page 340 · book page 318 · b29

````text
PUDDLE WORLD
````

### PDF page 340 · book page 318 · b30

````text
300
````

### PDF page 340 · book page 318 · b31

````text
240
````

### PDF page 340 · book page 318 · b32

````text
230
````

### PDF page 340 · book page 318 · b33

````text
250
````

### PDF page 340 · book page 318 · b34

````text
220
````

### PDF page 340 · book page 318 · b35

````text
210
````

### PDF page 340 · book page 318 · b36

````text
200
````

### PDF page 340 · book page 318 · b37

````text
200
````

### PDF page 340 · book page 318 · b38

````text
Cost per
````

### PDF page 340 · book page 318 · b39

````text
Failures per
100,000 steps
````

### PDF page 340 · book page 318 · b40

````text
replacing
````

### PDF page 340 · book page 318 · b41

````text
episode
````

### PDF page 340 · book page 318 · b42

````text
190
````

### PDF page 340 · book page 318 · b43

````text
accumulating
````

### PDF page 340 · book page 318 · b44

````text
150
````

### PDF page 340 · book page 318 · b45

````text
traces
````

### PDF page 340 · book page 318 · b46

````text
traces
````

### PDF page 340 · book page 318 · b47

````text
180
````

### PDF page 340 · book page 318 · b48

````text
170
````

### PDF page 340 · book page 318 · b49

````text
100
````

### PDF page 340 · book page 318 · b50

````text
160
````

### PDF page 340 · book page 318 · b51

````text
50
````

### PDF page 340 · book page 318 · b52

````text
150
````

### PDF page 340 · book page 318 · b53

````text
0
0.2
0.4
0.6
0.8
1
!
````

### PDF page 340 · book page 318 · b54

````text
0
0.2
0.4
0.6
0.8
1
!
````

### PDF page 340 · book page 318 · b55

````text
Figure 12.14: The e↵ect of λ on reinforcement learning performance in four di↵erent test
problems. In all cases, performance is generally best (a lower number in the graph) at an
intermediate value of λ. The two left panels are applications to simple continuous-state control
tasks using the Sarsa(λ) algorithm and tile coding, with either replacing or accumulating traces
(Sutton, 1996). The upper-right panel is for policy evaluation on a random walk task using TD(λ)
(Singh and Sutton, 1996). The lower right panel is unpublished data for the pole-balancing task
(Example 3.4) from an earlier study (Sutton, 1984).
````

### PDF page 340 · book page 318 · visual evidence

Page inventory records 0 embedded image placements and 99 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=340|View original page]]

### PDF page 341 · book page 319 · b01

````text
12.13.
Conclusions
319
````

### PDF page 341 · book page 319 · b02

````text
Bibliographical and Historical Remarks
````

### PDF page 341 · book page 319 · b03

````text
Eligibility traces came into reinforcement learning via the fecund ideas of Klopf (1972).
Our use of eligibility traces is based on Klopf’s work (Sutton, 1978a, 1978b, 1978c; Barto
and Sutton, 1981a, 1981b; Sutton and Barto, 1981a; Barto, Sutton, and Anderson, 1983;
Sutton, 1984). We may have been the ﬁrst to use the term “eligibility trace” (Sutton
and Barto, 1981a). The idea that stimuli produce after e↵ects in the nervous system
that are important for learning is very old (see Chapter 14). Some of the earliest uses of
eligibility traces were in the actor–critic methods discussed in Chapter 13 (Barto, Sutton,
and Anderson, 1983; Sutton, 1984).
````

### PDF page 341 · book page 319 · b04

````text
12.1
Compound updates were called “complex backups” in the ﬁrst edition of this
book.
````

### PDF page 341 · book page 319 · b05

````text
The λ-return and its error-reduction properties were introduced by Watkins (1989)
and further developed by Jaakkola, Jordan, and Singh (1994). The random walk
results in this and subsequent sections are new to this text, as are the terms
“forward view” and “backward view.” The notion of a λ-return algorithm was
````

### PDF page 341 · book page 319 · b06

````text
introduced in the ﬁrst edition of this text. The more reﬁned treatment presented
here was developed in conjunction with Harm van Seijen (e.g., van Seijen and
Sutton, 2014).
````

### PDF page 341 · book page 319 · b07

````text
12.2
TD(λ) with accumulating traces was introduced by Sutton (1988, 1984). Con-
vergence in the mean was proved by Dayan (1992), and with probability 1 by
many researchers, including Peng (1993), Dayan and Sejnowski (1994), Tsitsiklis
(1994), and Gurvits, Lin, and Hanson (1994). The bound on the error of the
````

### PDF page 341 · book page 319 · b08

````text
asymptotic λ-dependent solution of linear TD(λ) is due to Tsitsiklis and Van
Roy (1997).
````

### PDF page 341 · book page 319 · b09

````text
12.3
Truncated TD methods were developed by Cichosz (1995) and van Seijen (2016).
````

### PDF page 341 · book page 319 · b10

````text
12.4
The idea of redoing updates was extensively developed by van Seijen, originally
under the name “best-match learning” (van Seijen, 2011; van Seijen, Whiteson,
van Hasselt, and Weiring, 2011).
````

### PDF page 341 · book page 319 · b11

````text
12.5
True online TD(λ) is primarily due to Harm van Seijen (van Seijen and Sutton,
2014; van Seijen et al., 2016) though some of its key ideas were discovered
independently by Hado van Hasselt (personal communication). The name “dutch
traces” is in recognition of the contributions of both scientists. Replacing traces
are due to Singh and Sutton (1996).
````

### PDF page 341 · book page 319 · b12

````text
12.6
The material in this section is from van Hasselt and Sutton (2015).
````

### PDF page 341 · book page 319 · b13

````text
12.7
Sarsa(λ) with accumulating traces was ﬁrst explored as a control method by
Rummery and Niranjan (1994; Rummery, 1995). True Online Sarsa(λ) was
````

### PDF page 341 · book page 319 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=341|View original page]]

### PDF page 342 · book page 320 · b01

````text
320
Chapter 12: Eligibility Traces
````

### PDF page 342 · book page 320 · b02

````text
introduced by van Seijen and Sutton (2014). The algorithm on page 307 was
adapted from van Seijen et al. (2016). The Mountain Car results were made for
this text, except for Figure 12.11 which is adapted from van Seijen and Sutton
(2014).
````

### PDF page 342 · book page 320 · b03

````text
12.8
Perhaps the ﬁrst published discussion of variable λ was by Watkins (1989), who
pointed out that the cutting o↵of the update sequence (Figure 12.12) in his
Q(λ) when a nongreedy action was selected could be implemented by temporarily
setting λ to 0.
````

### PDF page 342 · book page 320 · b04

````text
Variable λ was introduced in the ﬁrst edition of this text. The roots of variable γ
are in the work on options (Sutton, Precup, and Singh, 1999) and its precursors
(Sutton, 1995a), becoming explicit in the GQ(λ) paper (Maei and Sutton, 2010),
````

### PDF page 342 · book page 320 · b05

````text
which also introduced some of these recursive forms for the λ-returns.
````

### PDF page 342 · book page 320 · b06

````text
A di↵erent notion of variable λ has been developed by Yu (2012).
````

### PDF page 342 · book page 320 · b07

````text
12.9
O↵-policy eligibility traces were introduced by Precup et al. (2000, 2001), then
further developed by Bertsekas and Yu (2009), Maei (2011; Maei and Sutton,
2010), Yu (2012), and by Sutton, Mahmood, Precup, and van Hasselt (2014).
The last reference in particular gives a powerful forward view for o↵-policy TD
methods with general state-dependent λ and γ. The presentation here seems to
be new.
````

### PDF page 342 · book page 320 · b08

````text
This section ends with an elegant Expected Sarsa(λ) algorithm. Although it is
a natural algorithm, to our knowledge it has not previously been described or
tested in the literature.
````

### PDF page 342 · book page 320 · b09

````text
12.10
Watkins’s Q(λ) is due to Watkins (1989). The tabular, episodic, o↵-line version
has been proven convergent by Munos, Stepleton, Harutyunyan, and Bellemare
(2016). Alternative Q(λ) algorithms were proposed by Peng and Williams (1994,
````

### PDF page 342 · book page 320 · b10

````text
1996) and by Sutton, Mahmood, Precup, and van Hasselt (2014). Tree Backup(λ)
is due to Precup, Sutton, and Singh (2000).
````

### PDF page 342 · book page 320 · b11

````text
12.11
GTD(λ) is due to Maei (2011).
GQ(λ) is due to Maei and Sutton (2010).
HTD(λ) is due to White and White (2016) based on the one-step HTD algorithm
introduced by Hackman (2012).
The latest developments in the theory of
Gradient-TD methods are by Yu (2017). Emphatic TD(λ) was introduced by
Sutton, Mahmood, and White (2016), who proved its stability. Yu (2015, 2016)
proved its convergence, and the algorithm was developed further by Hallak et
al. (2015, 2016).
````

### PDF page 342 · book page 320 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=342|View original page]]
