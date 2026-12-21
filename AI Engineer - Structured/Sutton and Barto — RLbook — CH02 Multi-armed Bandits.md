# Multi-armed Bandits

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=45|Original PDF pages 45–68]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Multi-armed Bandits

### PDF page 45 · book page 23 · b01

````text
Part I: Tabular Solution Methods
````

### PDF page 45 · book page 23 · b02

````text
In this part of the book we describe almost all the core ideas of reinforcement learning
algorithms in their simplest forms: that in which the state and action spaces are small
enough for the approximate value functions to be represented as arrays, or tables. In
this case, the methods can often ﬁnd exact solutions, that is, they can often ﬁnd exactly
the optimal value function and the optimal policy. This contrasts with the approximate
methods described in the next part of the book, which only ﬁnd approximate solutions,
but which in return can be applied e↵ectively to much larger problems.
````

### PDF page 45 · book page 23 · b03

````text
The ﬁrst chapter of this part of the book describes solution methods for the special
case of the reinforcement learning problem in which there is only a single state, called
bandit problems. The second chapter describes the general problem formulation that we
treat throughout the rest of the book—ﬁnite Markov decision processes—and its main
ideas including Bellman equations and value functions.
````

### PDF page 45 · book page 23 · b04

````text
The next three chapters describe three fundamental classes of methods for solving ﬁnite
Markov decision problems: dynamic programming, Monte Carlo methods, and temporal-
di↵erence learning. Each class of methods has its strengths and weaknesses. Dynamic
programming methods are well developed mathematically, but require a complete and
accurate model of the environment. Monte Carlo methods don’t require a model and are
conceptually simple, but are not well suited for step-by-step incremental computation.
Finally, temporal-di↵erence methods require no model and are fully incremental, but are
more complex to analyze. The methods also di↵er in several ways with respect to their
eﬃciency and speed of convergence.
````

### PDF page 45 · book page 23 · b05

````text
The remaining two chapters describe how these three classes of methods can be
combined to obtain the best features of each of them. In one chapter we describe how
the strengths of Monte Carlo methods can be combined with the strengths of temporal-
di↵erence methods via multi-step bootstrapping methods. In the ﬁnal chapter of this part
of the book we show how temporal-di↵erence learning methods can be combined with
model learning and planning methods (such as dynamic programming) for a complete
and uniﬁed solution to the tabular reinforcement learning problem.
````

### PDF page 45 · book page 23 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=45|View original page]]

### PDF page 46 · book page 24 · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=46|View original page]]

### PDF page 47 · book page 25 · b01

````text
Chapter 2
````

### PDF page 47 · book page 25 · b02

````text
Multi-armed Bandits
````

### PDF page 47 · book page 25 · b03

````text
The most important feature distinguishing reinforcement learning from other types of
learning is that it uses training information that evaluates the actions taken rather
than instructs by giving correct actions.
This is what creates the need for active
exploration, for an explicit search for good behavior. Purely evaluative feedback indicates
how good the action taken was, but not whether it was the best or the worst action
possible. Purely instructive feedback, on the other hand, indicates the correct action to
take, independently of the action actually taken. This kind of feedback is the basis of
supervised learning, which includes large parts of pattern classiﬁcation, artiﬁcial neural
networks, and system identiﬁcation. In their pure forms, these two kinds of feedback
are quite distinct: evaluative feedback depends entirely on the action taken, whereas
instructive feedback is independent of the action taken.
````

### PDF page 47 · book page 25 · b04

````text
In this chapter we study the evaluative aspect of reinforcement learning in a simpliﬁed
setting, one that does not involve learning to act in more than one situation. This
nonassociative setting is the one in which most prior work involving evaluative feedback
````

### PDF page 47 · book page 25 · b05

````text
has been done, and it avoids much of the complexity of the full reinforcement learning
problem. Studying this case enables us to see most clearly how evaluative feedback di↵ers
from, and yet can be combined with, instructive feedback.
````

### PDF page 47 · book page 25 · b06

````text
The particular nonassociative, evaluative feedback problem that we explore is a simple
version of the k-armed bandit problem. We use this problem to introduce a number
of basic learning methods which we extend in later chapters to apply to the full rein-
forcement learning problem. At the end of this chapter, we take a step closer to the full
reinforcement learning problem by discussing what happens when the bandit problem
becomes associative, that is, when the best action depends on the situation.
````

### PDF page 47 · book page 25 · b07

````text
2.1
A k-armed Bandit Problem
````

### PDF page 47 · book page 25 · b08

````text
Consider the following learning problem. You are faced repeatedly with a choice among
k di↵erent options, or actions. After each choice you receive a numerical reward chosen
from a stationary probability distribution that depends on the action you selected. Your
````

### PDF page 48 · book page 26 · b01

````text
26
Chapter 2: Multi-armed Bandits
````

### PDF page 48 · book page 26 · b02

````text
objective is to maximize the expected total reward over some time period, for example,
over 1000 action selections, or time steps.
````

### PDF page 48 · book page 26 · b03

````text
This is the original form of the k-armed bandit problem, so named by analogy to a slot
machine, or “one-armed bandit,” except that it has k levers instead of one. Each action
selection is like a play of one of the slot machine’s levers, and the rewards are the payo↵s
for hitting the jackpot. Through repeated action selections you are to maximize your
winnings by concentrating your actions on the best levers. Another analogy is that of
a doctor choosing between experimental treatments for a series of seriously ill patients.
Each action is the selection of a treatment, and each reward is the survival or well-being
of the patient. Today the term “bandit problem” is sometimes used for a generalization
of the problem described above, but in this book we use it to refer just to this simple
case.
````

### PDF page 48 · book page 26 · b04

````text
In our k-armed bandit problem, each of the k actions has an expected or mean reward
given that that action is selected; let us call this the value of that action. We denote the
action selected on time step t as At, and the corresponding reward as Rt. The value then
of an arbitrary action a, denoted q⇤(a), is the expected reward given that a is selected:
````

### PDF page 48 · book page 26 · b05

````text
q⇤(a) .= E[Rt | At =a] .
````

### PDF page 48 · book page 26 · b06

````text
If you knew the value of each action, then it would be trivial to solve the k-armed bandit
problem: you would always select the action with highest value. We assume that you do
not know the action values with certainty, although you may have estimates. We denote
the estimated value of action a at time step t as Qt(a). We would like Qt(a) to be close
to q⇤(a).
````

### PDF page 48 · book page 26 · b07

````text
If you maintain estimates of the action values, then at any time step there is at least
one action whose estimated value is greatest. We call these the greedy actions. When you
select one of these actions, we say that you are exploiting your current knowledge of the
values of the actions. If instead you select one of the nongreedy actions, then we say you
are exploring, because this enables you to improve your estimate of the nongreedy action’s
value. Exploitation is the right thing to do to maximize the expected reward on the one
step, but exploration may produce the greater total reward in the long run. For example,
suppose a greedy action’s value is known with certainty, while several other actions are
estimated to be nearly as good but with substantial uncertainty. The uncertainty is
such that at least one of these other actions probably is actually better than the greedy
action, but you don’t know which one. If you have many time steps ahead on which
to make action selections, then it may be better to explore the nongreedy actions and
discover which of them are better than the greedy action. Reward is lower in the short
run, during exploration, but higher in the long run because after you have discovered
the better actions, you can exploit them many times. Because it is not possible both to
explore and to exploit with any single action selection, one often refers to the “conﬂict”
between exploration and exploitation.
````

### PDF page 48 · book page 26 · b08

````text
In any speciﬁc case, whether it is better to explore or exploit depends in a complex
way on the precise values of the estimates, uncertainties, and the number of remaining
steps. There are many sophisticated methods for balancing exploration and exploitation
for particular mathematical formulations of the k-armed bandit and related problems.
````

### PDF page 48 · book page 26 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=48|View original page]]

### PDF page 49 · book page 27 · b01

````text
2.2. Action-value Methods
27
````

### PDF page 49 · book page 27 · b02

````text
However, most of these methods make strong assumptions about stationarity and prior
knowledge that are either violated or impossible to verify in most applications and in
the full reinforcement learning problem that we consider in subsequent chapters. The
guarantees of optimality or bounded loss for these methods are of little comfort when the
assumptions of their theory do not apply.
````

### PDF page 49 · book page 27 · b03

````text
In this book we do not worry about balancing exploration and exploitation in a
sophisticated way; we worry only about balancing them at all. In this chapter we present
several simple balancing methods for the k-armed bandit problem and show that they
work much better than methods that always exploit.
The need to balance exploration
and exploitation is a distinctive challenge that arises in reinforcement learning; the
simplicity of our version of the k-armed bandit problem enables us to show this in a
particularly clear form.
````

### PDF page 49 · book page 27 · b04

````text
2.2
Action-value Methods
````

### PDF page 49 · book page 27 · b05

````text
We begin by looking more closely at methods for estimating the values of actions and
````

### PDF page 49 · book page 27 · b06

````text
for using the estimates to make action selection decisions, which we collectively call
action-value methods. Recall that the true value of an action is the mean reward when
````

### PDF page 49 · book page 27 · b07

````text
that action is selected. One natural way to estimate this is by averaging the rewards
actually received:
````

### PDF page 49 · book page 27 · b08

````text
,
(2.1)
````

### PDF page 49 · book page 27 · b09

````text
Qt(a) .= sum of rewards when a taken prior to t
````

### PDF page 49 · book page 27 · b10

````text
number of times a taken prior to t
=
````

### PDF page 49 · book page 27 · b11

````text
i=1
Ai=a
````

### PDF page 49 · book page 27 · b12

````text
Pt−1
````

### PDF page 49 · book page 27 · b13

````text
i=1 Ri ·
Ai=a
Pt−1
````

### PDF page 49 · book page 27 · b14

````text
where
predicate denotes the random variable that is 1 if predicate is true and 0 if it is not.
If the denominator is zero, then we instead deﬁne Qt(a) as some default value, such as
0. As the denominator goes to inﬁnity, by the law of large numbers, Qt(a) converges to
q⇤(a). We call this the sample-average method for estimating action values because each
estimate is an average of the sample of relevant rewards. Of course this is just one way
to estimate action values, and not necessarily the best one. Nevertheless, for now let us
stay with this simple estimation method and turn to the question of how the estimates
might be used to select actions.
````

### PDF page 49 · book page 27 · b15

````text
The simplest action selection rule is to select one of the actions with the highest
estimated value, that is, one of the greedy actions as deﬁned in the previous section.
If there is more than one greedy action, then a selection is made among them in some
arbitrary way, perhaps randomly. We write this greedy action selection method as
````

### PDF page 49 · book page 27 · b16

````text
At .= argmax
````

### PDF page 49 · book page 27 · b17

````text
a
Qt(a),
(2.2)
````

### PDF page 49 · book page 27 · b18

````text
where argmaxa denotes the action a for which the expression that follows is maximized
(with ties broken arbitrarily). Greedy action selection always exploits current knowledge to
````

### PDF page 49 · book page 27 · b19

````text
maximize immediate reward; it spends no time at all sampling apparently inferior actions
to see if they might really be better. A simple alternative is to behave greedily most of
the time, but every once in a while, say with small probability ", instead select randomly
````

### PDF page 49 · book page 27 · visual evidence

Page inventory records 3 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=49|View original page]]

### PDF page 50 · book page 28 · b01

````text
28
Chapter 2: Multi-armed Bandits
````

### PDF page 50 · book page 28 · b02

````text
from among all the actions with equal probability, independently of the action-value
estimates. We call methods using this near-greedy action selection rule "-greedy methods.
An advantage of these methods is that, in the limit as the number of steps increases,
every action will be sampled an inﬁnite number of times, thus ensuring that all the Qt(a)
converge to their respective q⇤(a). This of course implies that the probability of selecting
the optimal action converges to greater than 1 −", that is, to near certainty. These are
just asymptotic guarantees, however, and say little about the practical e↵ectiveness of
the methods.
````

### PDF page 50 · book page 28 · b03

````text
Exercise 2.1 In "-greedy action selection, for the case of two actions and " = 0.5, what is
````

### PDF page 50 · book page 28 · b04

````text
the probability that the greedy action is selected?
⇤
````

### PDF page 50 · book page 28 · b05

````text
2.3
The 10-armed Testbed
````

### PDF page 50 · book page 28 · b06

````text
To roughly assess the relative e↵ectiveness of the greedy and "-greedy action-value
methods, we compared them numerically on a suite of test problems. This was a set
of 2000 randomly generated k-armed bandit problems with k = 10. For each bandit
problem, such as the one shown in Figure 2.1, the action values, q⇤(a), a = 1, . . . , 10,
````

### PDF page 50 · book page 28 · b07

````text
3
````

### PDF page 50 · book page 28 · b08

````text
2
````

### PDF page 50 · book page 28 · b09

````text
q⇤(3)
````

### PDF page 50 · book page 28 · b10

````text
q⇤(5)
````

### PDF page 50 · book page 28 · b11

````text
1
````

### PDF page 50 · book page 28 · b12

````text
q⇤(9)
````

### PDF page 50 · book page 28 · b13

````text
q⇤(4)
````

### PDF page 50 · book page 28 · b14

````text
q⇤(1)
````

### PDF page 50 · book page 28 · b15

````text
0
````

### PDF page 50 · book page 28 · b16

````text
q⇤(7)
````

### PDF page 50 · book page 28 · b17

````text
q⇤(10)
Reward
distribution
````

### PDF page 50 · book page 28 · b18

````text
q⇤(2)
````

### PDF page 50 · book page 28 · b19

````text
-1
````

### PDF page 50 · book page 28 · b20

````text
q⇤(8)
````

### PDF page 50 · book page 28 · b21

````text
q⇤(6)
````

### PDF page 50 · book page 28 · b22

````text
-2
````

### PDF page 50 · book page 28 · b23

````text
-3
````

### PDF page 50 · book page 28 · b24

````text
1
2
6
3
5
4
7
8
9
10
````

### PDF page 50 · book page 28 · b25

````text
Action
````

### PDF page 50 · book page 28 · b26

````text
Figure 2.1: An example bandit problem from the 10-armed testbed. The true value q⇤(a) of
each of the ten actions was selected according to a normal distribution with mean zero and unit
variance, and then the actual rewards were selected according to a mean q⇤(a), unit-variance
normal distribution, as suggested by these gray distributions.
````

### PDF page 50 · book page 28 · visual evidence

Page inventory records 0 embedded image placements and 53 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=50|View original page]]

### PDF page 51 · book page 29 · b01

````text
2.3. The 10-armed Testbed
29
````

### PDF page 51 · book page 29 · b02

````text
were selected according to a normal (Gaussian) distribution with mean 0 and variance 1.
Then, when a learning method applied to that problem selected action At at time step t,
the actual reward, Rt, was selected from a normal distribution with mean q⇤(At) and
variance 1. These distributions are shown in gray in Figure 2.1. We call this suite of test
tasks the 10-armed testbed. For any learning method, we can measure its performance
and behavior as it improves with experience over 1000 time steps when applied to one of
the bandit problems. This makes up one run. Repeating this for 2000 independent runs,
each with a di↵erent bandit problem, we obtained measures of the learning algorithm’s
average behavior.
````

### PDF page 51 · book page 29 · b03

````text
Figure 2.2 compares a greedy method with two "-greedy methods ("=0.01 and "=0.1),
as described above, on the 10-armed testbed. All the methods formed their action-value
estimates using the sample-average technique (with an initial estimate of 0). The upper
graph shows the increase in expected reward with experience.
The greedy method
improved slightly faster than the other methods at the very beginning, but then leveled
o↵at a lower level. It achieved a reward-per-step of only about 1, compared with the best
possible of about 1.54 on this testbed. The greedy method performed signiﬁcantly worse
in the long run because it often got stuck performing suboptimal actions. The lower graph
````

### PDF page 51 · book page 29 · b04

````text
1.5
````

### PDF page 51 · book page 29 · b05

````text
"=0.1
````

### PDF page 51 · book page 29 · b06

````text
 
````

### PDF page 51 · book page 29 · b07

````text
"=0.01
````

### PDF page 51 · book page 29 · b08

````text
1
````

### PDF page 51 · book page 29 · b09

````text
 (greedy)
````

### PDF page 51 · book page 29 · b10

````text
"=0
````

### PDF page 51 · book page 29 · b11

````text
Average
````

### PDF page 51 · book page 29 · b12

````text
reward
````

### PDF page 51 · book page 29 · b13

````text
0.5
````

### PDF page 51 · book page 29 · b14

````text
0
````

### PDF page 51 · book page 29 · b15

````text
1
````

### PDF page 51 · book page 29 · b16

````text
0
250
500
750
1000
Steps
````

### PDF page 51 · book page 29 · b17

````text
100%
````

### PDF page 51 · book page 29 · b18

````text
80%
````

### PDF page 51 · book page 29 · b19

````text
 
````

### PDF page 51 · book page 29 · b20

````text
"=0.1
````

### PDF page 51 · book page 29 · b21

````text
60%
````

### PDF page 51 · book page 29 · b22

````text
"=0.01
````

### PDF page 51 · book page 29 · b23

````text
%
Optimal
````

### PDF page 51 · book page 29 · b24

````text
40%
````

### PDF page 51 · book page 29 · b25

````text
action
````

### PDF page 51 · book page 29 · b26

````text
 (greedy)
"=0
````

### PDF page 51 · book page 29 · b27

````text
20%
````

### PDF page 51 · book page 29 · b28

````text
0%
````

### PDF page 51 · book page 29 · b29

````text
1
````

### PDF page 51 · book page 29 · b30

````text
0
250
500
750
1000
Steps
````

### PDF page 51 · book page 29 · b31

````text
Figure 2.2: Average performance of "-greedy action-value methods on the 10-armed testbed.
These data are averages over 2000 runs with di↵erent bandit problems. All methods used sample
averages as their action-value estimates.
````

### PDF page 51 · book page 29 · visual evidence

Page inventory records 0 embedded image placements and 93 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=51|View original page]]

### PDF page 52 · book page 30 · b01

````text
30
Chapter 2: Multi-armed Bandits
````

### PDF page 52 · book page 30 · b02

````text
shows that the greedy method found the optimal action in only approximately one-third
of the tasks. In the other two-thirds, its initial samples of the optimal action were
disappointing, and it never returned to it. The "-greedy methods eventually performed
better because they continued to explore and to improve their chances of recognizing
the optimal action. The " = 0.1 method explored more, and usually found the optimal
action earlier, but it never selected that action more than 91% of the time. The " = 0.01
method improved more slowly, but eventually would perform better than the " = 0.1
method on both performance measures shown in the ﬁgure. It is also possible to reduce "
over time to try to get the best of both high and low values.
````

### PDF page 52 · book page 30 · b03

````text
The advantage of "-greedy over greedy methods depends on the task. For example,
suppose the reward variance had been larger, say 10 instead of 1. With noisier rewards
it takes more exploration to ﬁnd the optimal action, and "-greedy methods should fare
even better relative to the greedy method. On the other hand, if the reward variances
were zero, then the greedy method would know the true value of each action after trying
it once. In this case the greedy method might actually perform best because it would
soon ﬁnd the optimal action and then never explore. But even in the deterministic case
there is a large advantage to exploring if we weaken some of the other assumptions. For
example, suppose the bandit task were nonstationary, that is, the true values of the
actions changed over time. In this case exploration is needed even in the deterministic
case to make sure one of the nongreedy actions has not changed to become better than
the greedy one. As we shall see in the next few chapters, nonstationarity is the case
most commonly encountered in reinforcement learning. Even if the underlying task is
stationary and deterministic, the learner faces a set of banditlike decision tasks each of
which changes over time as learning proceeds and the agent’s decision-making policy
changes. Reinforcement learning requires a balance between exploration and exploitation.
````

### PDF page 52 · book page 30 · b04

````text
Exercise 2.2: Bandit example
Consider a k-armed bandit problem with k = 4 actions,
denoted 1, 2, 3, and 4. Consider applying to this problem a bandit algorithm using
"-greedy action selection, sample-average action-value estimates, and initial estimates
of Q1(a) = 0, for all a. Suppose the initial sequence of actions and rewards is A1 = 1,
R1 = −1, A2 = 2, R2 = 1, A3 = 2, R3 = −2, A4 = 2, R4 = 2, A5 = 3, R5 = 0. On some
of these time steps the " case may have occurred, causing an action to be selected at
random. On which time steps did this deﬁnitely occur? On which time steps could this
possibly have occurred?
⇤
````

### PDF page 52 · book page 30 · b05

````text
Exercise 2.3 In the comparison shown in Figure 2.2, which method will perform best in
````

### PDF page 52 · book page 30 · b06

````text
the long run in terms of cumulative reward and probability of selecting the best action?
How much better will it be? Express your answer quantitatively.
⇤
````

### PDF page 52 · book page 30 · b07

````text
2.4
Incremental Implementation
````

### PDF page 52 · book page 30 · b08

````text
The action-value methods we have discussed so far all estimate action values as sample
averages of observed rewards. We now turn to the question of how these averages can be
computed in a computationally eﬃcient manner, in particular, with constant memory
and constant per-time-step computation.
````

### PDF page 52 · book page 30 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=52|View original page]]

### PDF page 53 · book page 31 · b01

````text
2.4. Incremental Implementation
31
````

### PDF page 53 · book page 31 · b02

````text
To simplify notation we concentrate on a single action. Let Ri now denote the reward
received after the ith selection of this action, and let Qn denote the estimate of its action
value after it has been selected n −1 times, which we can now write simply as
````

### PDF page 53 · book page 31 · b03

````text
Qn .= R1 + R2 + · · · + Rn−1
````

### PDF page 53 · book page 31 · b04

````text
n −1
.
````

### PDF page 53 · book page 31 · b05

````text
The obvious implementation would be to maintain a record of all the rewards and then
perform this computation whenever the estimated value was needed. However, if this is
done, then the memory and computational requirements would grow over time as more
rewards are seen. Each additional reward would require additional memory to store it
and additional computation to compute the sum in the numerator.
````

### PDF page 53 · book page 31 · b06

````text
As you might suspect, this is not really necessary. It is easy to devise incremental
formulas for updating averages with small, constant computation required to process
each new reward. Given Qn and the nth reward, Rn, the new average of all n rewards
can be computed by
````

### PDF page 53 · book page 31 · b07

````text
Ri
````

### PDF page 53 · book page 31 · b08

````text
Qn+1
=
1
n
````

### PDF page 53 · book page 31 · b09

````text
i=1
````

### PDF page 53 · book page 31 · b10

````text
n
X
````

### PDF page 53 · book page 31 · b11

````text
Ri
````

### PDF page 53 · book page 31 · b12

````text
Rn +
````

### PDF page 53 · book page 31 · b13

````text
=
1
n
````

### PDF page 53 · book page 31 · b14

````text
 
````

### PDF page 53 · book page 31 · b15

````text
!
````

### PDF page 53 · book page 31 · b16

````text
i=1
````

### PDF page 53 · book page 31 · b17

````text
n−1
X
````

### PDF page 53 · book page 31 · b18

````text
Ri
````

### PDF page 53 · book page 31 · b19

````text
=
1
n
````

### PDF page 53 · book page 31 · b20

````text
 
````

### PDF page 53 · book page 31 · b21

````text
!
````

### PDF page 53 · book page 31 · b22

````text
i=1
````

### PDF page 53 · book page 31 · b23

````text
Rn + (n −1)
1
n −1
````

### PDF page 53 · book page 31 · b24

````text
n−1
X
````

### PDF page 53 · book page 31 · b25

````text
=
1
n
````

### PDF page 53 · book page 31 · b26

````text
Rn + (n −1)Qn
````

### PDF page 53 · book page 31 · b27

````text
⇣
````

### PDF page 53 · book page 31 · b28

````text
⌘
````

### PDF page 53 · book page 31 · b29

````text
=
1
n
````

### PDF page 53 · book page 31 · b30

````text
Rn + nQn −Qn
````

### PDF page 53 · book page 31 · b31

````text
⇣
````

### PDF page 53 · book page 31 · b32

````text
⌘
````

### PDF page 53 · book page 31 · b33

````text
,
(2.3)
````

### PDF page 53 · book page 31 · b34

````text
=
Qn + 1
````

### PDF page 53 · book page 31 · b35

````text
n
````

### PDF page 53 · book page 31 · b36

````text
Rn −Qn
````

### PDF page 53 · book page 31 · b37

````text
h
````

### PDF page 53 · book page 31 · b38

````text
i
````

### PDF page 53 · book page 31 · b39

````text
which holds even for n = 1, obtaining Q2 = R1 for arbitrary Q1. This implementation
requires memory only for Qn and n, and only the small computation (2.3) for each new
reward.
````

### PDF page 53 · book page 31 · b40

````text
This update rule (2.3) is of a form that occurs frequently throughout this book. The
general form is
````

### PDF page 53 · book page 31 · b41

````text
.
(2.4)
````

### PDF page 53 · book page 31 · b42

````text
NewEstimate OldEstimate + StepSize
````

### PDF page 53 · book page 31 · b43

````text
Target −OldEstimate
````

### PDF page 53 · book page 31 · b44

````text
h
````

### PDF page 53 · book page 31 · b45

````text
i
````

### PDF page 53 · book page 31 · b46

````text
The expression
````

### PDF page 53 · book page 31 · b47

````text
Target−OldEstimate
````

### PDF page 53 · book page 31 · b48

````text
⇥
````

### PDF page 53 · book page 31 · b49

````text
⇤
````

### PDF page 53 · book page 31 · b50

````text
is an error in the estimate. It is reduced by taking
a step toward the “Target.” The target is presumed to indicate a desirable direction in
which to move, though it may be noisy. In the case above, for example, the target is the
nth reward.
````

### PDF page 53 · book page 31 · b51

````text
Note that the step-size parameter (StepSize) used in the incremental method (2.3)
changes from time step to time step. In processing the nth reward for action a, the
````

### PDF page 53 · book page 31 · visual evidence

Page inventory records 0 embedded image placements and 9 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=53|View original page]]

### PDF page 54 · book page 32 · b01

````text
32
Chapter 2: Multi-armed Bandits
````

### PDF page 54 · book page 32 · b02

````text
method uses the step-size parameter 1
````

### PDF page 54 · book page 32 · b03

````text
n. In this book we denote the step-size parameter
by ↵or, more generally, by ↵t(a).
````

### PDF page 54 · book page 32 · b04

````text
Pseudocode for a complete bandit algorithm using incrementally computed sample
averages and "-greedy action selection is shown in the box below. The function bandit(a)
is assumed to take an action and return a corresponding reward.
````

### PDF page 54 · book page 32 · b05

````text
A simple bandit algorithm
````

### PDF page 54 · book page 32 · b06

````text
Initialize, for a = 1 to k:
````

### PDF page 54 · book page 32 · b07

````text
Q(a) 0
N(a) 0
````

### PDF page 54 · book page 32 · b08

````text
Loop forever:
````

### PDF page 54 · book page 32 · b09

````text
A 
````

### PDF page 54 · book page 32 · b10

````text
⇢argmaxa Q(a)
with probability 1 −"
(breaking ties randomly)
a random action
with probability "
R bandit(A)
N(A) N(A) + 1
Q(A) Q(A) +
1
N(A)
````

### PDF page 54 · book page 32 · b11

````text
R −Q(A)
````

### PDF page 54 · book page 32 · b12

````text
⇥
````

### PDF page 54 · book page 32 · b13

````text
⇤
````

### PDF page 54 · book page 32 · b14

````text
2.5
Tracking a Nonstationary Problem
````

### PDF page 54 · book page 32 · b15

````text
The averaging methods discussed so far are appropriate for stationary bandit problems,
that is, for bandit problems in which the reward probabilities do not change over time.
As noted earlier, we often encounter reinforcement learning problems that are e↵ectively
nonstationary. In such cases it makes sense to give more weight to recent rewards than
to long-past rewards. One of the most popular ways of doing this is to use a constant
step-size parameter. For example, the incremental update rule (2.3) for updating an
average Qn of the n −1 past rewards is modiﬁed to be
````

### PDF page 54 · book page 32 · b16

````text
,
(2.5)
````

### PDF page 54 · book page 32 · b17

````text
Qn+1 .= Qn + ↵
````

### PDF page 54 · book page 32 · b18

````text
Rn −Qn
````

### PDF page 54 · book page 32 · b19

````text
h
````

### PDF page 54 · book page 32 · b20

````text
i
````

### PDF page 54 · book page 32 · b21

````text
where the step-size parameter ↵2 (0, 1] is constant. This results in Qn+1 being a weighted
average of past rewards and the initial estimate Q1:
````

### PDF page 54 · book page 32 · b22

````text
Qn+1
=
Qn + ↵
````

### PDF page 54 · book page 32 · b23

````text
Rn −Qn
````

### PDF page 54 · book page 32 · b24

````text
h
````

### PDF page 54 · book page 32 · b25

````text
i
````

### PDF page 54 · book page 32 · b26

````text
=
↵Rn + (1 −↵)Qn
=
↵Rn + (1 −↵) [↵Rn−1 + (1 −↵)Qn−1]
````

### PDF page 54 · book page 32 · b27

````text
=
↵Rn + (1 −↵)↵Rn−1 + (1 −↵)2Qn−1
=
↵Rn + (1 −↵)↵Rn−1 + (1 −↵)2↵Rn−2 +
````

### PDF page 54 · book page 32 · b28

````text
· · · + (1 −↵)n−1↵R1 + (1 −↵)nQ1
````

### PDF page 54 · book page 32 · b29

````text
=
(1 −↵)nQ1 +
````

### PDF page 54 · book page 32 · b30

````text
↵(1 −↵)n−iRi.
(2.6)
````

### PDF page 54 · book page 32 · b31

````text
i=1
````

### PDF page 54 · book page 32 · b32

````text
n
X
````

### PDF page 54 · book page 32 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=54|View original page]]

### PDF page 55 · book page 33 · b01

````text
2.5. Tracking a Nonstationary Problem
33
````

### PDF page 55 · book page 33 · b02

````text
We call this a weighted average because the sum of the weights is (1 −↵)n + Pn
````

### PDF page 55 · book page 33 · b03

````text
i=1 ↵(1 −
↵)n−i = 1, as you can check for yourself. Note that the weight, ↵(1 −↵)n−i, given to the
reward Ri depends on how many rewards ago, n −i, it was observed. The quantity 1 −↵
is less than 1, and thus the weight given to Ri decreases as the number of intervening
rewards increases. In fact, the weight decays exponentially according to the exponent
on 1 −↵. (If 1 −↵= 0, then all the weight goes on the very last reward, Rn, because
of the convention that 00 = 1.) Accordingly, this is sometimes called an exponential
recency-weighted average.
````

### PDF page 55 · book page 33 · b04

````text
Sometimes it is convenient to vary the step-size parameter from step to step. Let ↵n(a)
denote the step-size parameter used to process the reward received after the nth selection
of action a. As we have noted, the choice ↵n(a) = 1
````

### PDF page 55 · book page 33 · b05

````text
n results in the sample-average method,
which is guaranteed to converge to the true action values by the law of large numbers.
But of course convergence is not guaranteed for all choices of the sequence {↵n(a)}. A
well-known result in stochastic approximation theory gives us the conditions required to
assure convergence with probability 1:
````

### PDF page 55 · book page 33 · b06

````text
↵2
````

### PDF page 55 · book page 33 · b07

````text
↵n(a) = 1
and
````

### PDF page 55 · book page 33 · b08

````text
n(a) < 1.
(2.7)
````

### PDF page 55 · book page 33 · b09

````text
n=1
````

### PDF page 55 · book page 33 · b10

````text
n=1
````

### PDF page 55 · book page 33 · b11

````text
1
X
````

### PDF page 55 · book page 33 · b12

````text
1
X
````

### PDF page 55 · book page 33 · b13

````text
The ﬁrst condition is required to guarantee that the steps are large enough to eventually
overcome any initial conditions or random ﬂuctuations. The second condition guarantees
that eventually the steps become small enough to assure convergence.
````

### PDF page 55 · book page 33 · b14

````text
Note that both convergence conditions are met for the sample-average case, ↵n(a) = 1
````

### PDF page 55 · book page 33 · b15

````text
n,
but not for the case of constant step-size parameter, ↵n(a) = ↵. In the latter case, the
second condition is not met, indicating that the estimates never completely converge but
continue to vary in response to the most recently received rewards. As we mentioned
above, this is actually desirable in a nonstationary environment, and problems that are
e↵ectively nonstationary are the most common in reinforcement learning. In addition,
sequences of step-size parameters that meet the conditions (2.7) often converge very slowly
or need considerable tuning in order to obtain a satisfactory convergence rate. Although
sequences of step-size parameters that meet these convergence conditions are often used
in theoretical work, they are seldom used in applications and empirical research.
````

### PDF page 55 · book page 33 · b16

````text
Exercise 2.4 If the step-size parameters, ↵n, are not constant, then the estimate Qn is
````

### PDF page 55 · book page 33 · b17

````text
a weighted average of previously received rewards with a weighting di↵erent from that
given by (2.6). What is the weighting on each prior reward for the general case, analogous
to (2.6), in terms of the sequence of step-size parameters?
⇤
````

### PDF page 55 · book page 33 · b18

````text
Exercise 2.5 (programming)
Design and conduct an experiment to demonstrate the
diﬃculties that sample-average methods have for nonstationary problems. Use a modiﬁed
version of the 10-armed testbed in which all the q⇤(a) start out equal and then take
independent random walks (say by adding a normally distributed increment with mean 0
and standard deviation 0.01 to all the q⇤(a) on each step). Prepare plots like Figure 2.2
for an action-value method using sample averages, incrementally computed, and another
action-value method using a constant step-size parameter, ↵= 0.1. Use " = 0.1 and
longer runs, say of 10,000 steps.
⇤
````

### PDF page 55 · book page 33 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=55|View original page]]

### PDF page 56 · book page 34 · b01

````text
34
Chapter 2: Multi-armed Bandits
````

### PDF page 56 · book page 34 · b02

````text
2.6
Optimistic Initial Values
````

### PDF page 56 · book page 34 · b03

````text
All the methods we have discussed so far are dependent to some extent on the initial
action-value estimates, Q1(a). In the language of statistics, these methods are biased
by their initial estimates. For the sample-average methods, the bias disappears once all
actions have been selected at least once, but for methods with constant ↵, the bias is
permanent, though decreasing over time as given by (2.6). In practice, this kind of bias
is usually not a problem and can sometimes be very helpful. The downside is that the
initial estimates become, in e↵ect, a set of parameters that must be picked by the user, if
only to set them all to zero. The upside is that they provide an easy way to supply some
prior knowledge about what level of rewards can be expected.
````

### PDF page 56 · book page 34 · b04

````text
Initial action values can also be used as a simple way to encourage exploration. Suppose
that instead of setting the initial action values to zero, as we did in the 10-armed testbed,
we set them all to +5. Recall that the q⇤(a) in this problem are selected from a normal
distribution with mean 0 and variance 1. An initial estimate of +5 is thus wildly optimistic.
But this optimism encourages action-value methods to explore. Whichever actions are
initially selected, the reward is less than the starting estimates; the learner switches to
other actions, being “disappointed” with the rewards it is receiving. The result is that all
actions are tried several times before the value estimates converge. The system does a
fair amount of exploration even if greedy actions are selected all the time.
````

### PDF page 56 · book page 34 · b05

````text
Figure 2.3 shows the performance on the 10-armed bandit testbed of a greedy method
using Q1(a) = +5, for all a. For comparison, also shown is an "-greedy method with
Q1(a) = 0. Initially, the optimistic method performs worse because it explores more,
but eventually it performs better because its exploration decreases with time. We call
this technique for encouraging exploration optimistic initial values. We regard it as
a simple trick that can be quite e↵ective on stationary problems, but it is far from
being a generally useful approach to encouraging exploration. For example, it is not
well suited to nonstationary problems because its drive for exploration is inherently
````

### PDF page 56 · book page 34 · b06

````text
100%
````

### PDF page 56 · book page 34 · b07

````text
Optimistic, greedy
````

### PDF page 56 · book page 34 · b08

````text
optimistic, greedy
````

### PDF page 56 · book page 34 · b09

````text
Q1 =5, "=0
````

### PDF page 56 · book page 34 · b10

````text
80%
````

### PDF page 56 · book page 34 · b11

````text
Q0 = 5,  = 0
````

### PDF page 56 · book page 34 · b12

````text
1
````

### PDF page 56 · book page 34 · b13

````text
60%
````

### PDF page 56 · book page 34 · b14

````text
realistic, -greedy
````

### PDF page 56 · book page 34 · b15

````text
Realistic,   -greedy
"
Q1 =0, "=0.1
````

### PDF page 56 · book page 34 · b16

````text
%
Optimal
````

### PDF page 56 · book page 34 · b17

````text
Q0 = 0,  = 0.1
1
````

### PDF page 56 · book page 34 · b18

````text
40%
````

### PDF page 56 · book page 34 · b19

````text
action
````

### PDF page 56 · book page 34 · b20

````text
20%
````

### PDF page 56 · book page 34 · b21

````text
0%
````

### PDF page 56 · book page 34 · b22

````text
1
````

### PDF page 56 · book page 34 · b23

````text
0
200
400
600
800
1000
Plays
````

### PDF page 56 · book page 34 · b24

````text
Steps
````

### PDF page 56 · book page 34 · b25

````text
Figure 2.3: The e↵ect of optimistic initial action-value estimates on the 10-armed testbed.
Both methods used a constant step-size parameter, ↵= 0.1.
````

### PDF page 56 · book page 34 · visual evidence

Page inventory records 0 embedded image placements and 35 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=56|View original page]]

### PDF page 57 · book page 35 · b01

````text
2.7. Upper-Conﬁdence-Bound Action Selection
35
````

### PDF page 57 · book page 35 · b02

````text
temporary. If the task changes, creating a renewed need for exploration, this method
cannot help. Indeed, any method that focuses on the initial conditions in any special way
is unlikely to help with the general nonstationary case. The beginning of time occurs
only once, and thus we should not focus on it too much. This criticism applies as well to
the sample-average methods, which also treat the beginning of time as a special event,
averaging all subsequent rewards with equal weights. Nevertheless, all of these methods
are very simple, and one of them—or some simple combination of them—is often adequate
in practice. In the rest of this book we make frequent use of several of these simple
exploration techniques.
````

### PDF page 57 · book page 35 · b03

````text
Exercise 2.6: Mysterious Spikes
The results shown in Figure 2.3 should be quite reliable
because they are averages over 2000 individual, randomly chosen 10-armed bandit tasks.
Why, then, are there oscillations and spikes in the early part of the curve for the optimistic
````

### PDF page 57 · book page 35 · b04

````text
method? In other words, what might make this method perform particularly better or
worse, on average, on particular early steps?
⇤
````

### PDF page 57 · book page 35 · b05

````text
Exercise 2.7: Unbiased Constant-Step-Size Trick
In most of this chapter we have used
sample averages to estimate action values because sample averages do not produce the
initial bias that constant step sizes do (see the analysis leading to (2.6)). However, sample
averages are not a completely satisfactory solution because they may perform poorly
on nonstationary problems. Is it possible to avoid the bias of constant step sizes while
retaining their advantages on nonstationary problems? One way is to use a step size of
````

### PDF page 57 · book page 35 · b06

````text
βn .= ↵/¯on,
(2.8)
````

### PDF page 57 · book page 35 · b07

````text
to process the nth reward for a particular action, where ↵> 0 is a conventional constant
step size, and ¯on is a trace of one that starts at 0:
````

### PDF page 57 · book page 35 · b08

````text
¯on .= ¯on−1 + ↵(1 −¯on−1),
for n > 0,
with ¯o0 .= 0.
(2.9)
````

### PDF page 57 · book page 35 · b09

````text
Carry out an analysis like that in (2.6) to show that Qn is an exponential recency-weighted
average without initial bias.
⇤
````

### PDF page 57 · book page 35 · b10

````text
2.7
Upper-Conﬁdence-Bound Action Selection
````

### PDF page 57 · book page 35 · b11

````text
Exploration is needed because there is always uncertainty about the accuracy of the
action-value estimates. The greedy actions are those that look best at present, but some of
the other actions may actually be better. "-greedy action selection forces the non-greedy
actions to be tried, but indiscriminately, with no preference for those that are nearly
greedy or particularly uncertain. It would be better to select among the non-greedy
actions according to their potential for actually being optimal, taking into account both
how close their estimates are to being maximal and the uncertainties in those estimates.
One e↵ective way of doing this is to select actions according to
````

### PDF page 57 · book page 35 · b12

````text
,
(2.10)
````

### PDF page 57 · book page 35 · b13

````text
Qt(a) + c
````

### PDF page 57 · book page 35 · b14

````text
At .= argmax
````

### PDF page 57 · book page 35 · b15

````text
a
````

### PDF page 57 · book page 35 · b16

````text
ln t
Nt(a)
````

### PDF page 57 · book page 35 · b17

````text
s
````

### PDF page 57 · book page 35 · b18

````text
"
````

### PDF page 57 · book page 35 · b19

````text
#
````

### PDF page 57 · book page 35 · b20

````text
where ln t denotes the natural logarithm of t (the number that e ⇡2.71828 would have
to be raised to in order to equal t), Nt(a) denotes the number of times that action a has
````

### PDF page 57 · book page 35 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=57|View original page]]

### PDF page 58 · book page 36 · b01

````text
36
Chapter 2: Multi-armed Bandits
````

### PDF page 58 · book page 36 · b02

````text
been selected prior to time t (the denominator in (2.1)), and the number c > 0 controls
the degree of exploration. If Nt(a) = 0, then a is considered to be a maximizing action.
````

### PDF page 58 · book page 36 · b03

````text
The idea of this upper conﬁdence bound (UCB) action selection is that the square-root
term is a measure of the uncertainty or variance in the estimate of a’s value. The quantity
being max’ed over is thus a sort of upper bound on the possible true value of action a, with
c determining the conﬁdence level. Each time a is selected the uncertainty is presumably
reduced: Nt(a) increments, and, as it appears in the denominator, the uncertainty term
decreases. On the other hand, each time an action other than a is selected, t increases but
Nt(a) does not; because t appears in the numerator, the uncertainty estimate increases.
The use of the natural logarithm means that the increases get smaller over time, but are
unbounded; all actions will eventually be selected, but actions with lower value estimates,
or that have already been selected frequently, will be selected with decreasing frequency
over time.
````

### PDF page 58 · book page 36 · b04

````text
Results with UCB on the 10-armed testbed are shown in Figure 2.4. UCB often
performs well, as shown here, but is more diﬃcult than "-greedy to extend beyond bandits
to the more general reinforcement learning settings considered in the rest of this book.
One diﬃculty is in dealing with nonstationary problems; methods more complex than
those presented in Section 2.5 would be needed. Another diﬃculty is dealing with large
state spaces, particularly when using function approximation as developed in Part II of
this book. In these more advanced settings the idea of UCB action selection is usually
not practical.
````

### PDF page 58 · book page 36 · b05

````text
1.5
````

### PDF page 58 · book page 36 · b06

````text
UCB  c = 2
````

### PDF page 58 · book page 36 · b07

````text
휀-greedy  휀 = 0.1
````

### PDF page 58 · book page 36 · b08

````text
1
````

### PDF page 58 · book page 36 · b09

````text
Average
````

### PDF page 58 · book page 36 · b10

````text
reward
````

### PDF page 58 · book page 36 · b11

````text
0.5
````

### PDF page 58 · book page 36 · b12

````text
0
````

### PDF page 58 · book page 36 · b13

````text
1
250
500
750
1000
````

### PDF page 58 · book page 36 · b14

````text
Steps
````

### PDF page 58 · book page 36 · b15

````text
Figure 2.4: Average performance of UCB action selection on the 10-armed testbed. As shown,
UCB generally performs better than "-greedy action selection, except in the ﬁrst k steps, when
it selects randomly among the as-yet-untried actions.
````

### PDF page 58 · book page 36 · b16

````text
Exercise 2.8: UCB Spikes
In Figure 2.4 the UCB algorithm shows a distinct spike
in performance on the 11th step. Why is this? Note that for your answer to be fully
satisfactory it must explain both why the reward increases on the 11th step and why it
decreases on the subsequent steps. Hint: If c = 1, then the spike is less prominent.
⇤
````

### PDF page 58 · book page 36 · visual evidence

Page inventory records 1 embedded image placements and 17 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=58|View original page]]

### PDF page 59 · book page 37 · b01

````text
2.8. Gradient Bandit Algorithms
37
````

### PDF page 59 · book page 37 · b02

````text
2.8
Gradient Bandit Algorithms
````

### PDF page 59 · book page 37 · b03

````text
So far in this chapter we have considered methods that estimate action values and use
those estimates to select actions. This is often a good approach, but it is not the only
one possible. In this section we consider learning a numerical preference for each action
a, which we denote Ht(a) 2 R. The larger the preference, the more often that action is
taken, but the preference has no interpretation in terms of reward. Only the relative
preference of one action over another is important; if we add 1000 to all the action
preferences there is no e↵ect on the action probabilities, which are determined according
to a soft-max distribution (i.e., Gibbs or Boltzmann distribution) as follows:
````

### PDF page 59 · book page 37 · b04

````text
.= ⇡t(a),
(2.11)
````

### PDF page 59 · book page 37 · b05

````text
b=1 eHt(b)
````

### PDF page 59 · book page 37 · b06

````text
Pr{At =a} .=
eHt(a)
Pk
````

### PDF page 59 · book page 37 · b07

````text
where here we have also introduced a useful new notation, ⇡t(a), for the probability of
taking action a at time t. Initially all action preferences are the same (e.g., H1(a) = 0,
for all a) so that all actions have an equal probability of being selected.
````

### PDF page 59 · book page 37 · b08

````text
Exercise 2.9 Show that in the case of two actions, the soft-max distribution is the same
````

### PDF page 59 · book page 37 · b09

````text
as that given by the logistic, or sigmoid, function often used in statistics and artiﬁcial
neural networks.
⇤
````

### PDF page 59 · book page 37 · b10

````text
There is a natural learning algorithm for soft-max action preferences based on the idea
of stochastic gradient ascent. On each step, after selecting action At and receiving the
reward Rt, the action preferences are updated by:
````

### PDF page 59 · book page 37 · b11

````text
,
and
````

### PDF page 59 · book page 37 · b12

````text
Ht+1(At) .= Ht(At) + ↵
````

### PDF page 59 · book page 37 · b13

````text
Rt −¯Rt
````

### PDF page 59 · book page 37 · b14

````text
#
````

### PDF page 59 · book page 37 · b15

````text
$#
````

### PDF page 59 · book page 37 · b16

````text
1 −⇡t(At)
$
````

### PDF page 59 · book page 37 · b17

````text
Ht+1(a) .= Ht(a) −↵
````

### PDF page 59 · book page 37 · b18

````text
⇡t(a),
for all a 6= At,
(2.12)
````

### PDF page 59 · book page 37 · b19

````text
Rt −¯Rt
````

### PDF page 59 · book page 37 · b20

````text
#
````

### PDF page 59 · book page 37 · b21

````text
$
````

### PDF page 59 · book page 37 · b22

````text
where ↵> 0 is a step-size parameter, and ¯Rt 2 R is the average of the rewards up to but
not including time t (with ¯R1 .= R1), which can be computed incrementally as described
in Section 2.4 (or Section 2.5 if the problem is nonstationary).1 The ¯Rt term serves as a
baseline with which the reward is compared. If the reward is higher than the baseline,
then the probability of taking At in the future is increased, and if the reward is below
baseline, then the probability is decreased. The non-selected actions move in the opposite
direction.
````

### PDF page 59 · book page 37 · b23

````text
Figure 2.5 shows results with the gradient bandit algorithm on a variant of the 10-
armed testbed in which the true expected rewards were selected according to a normal
distribution with a mean of +4 instead of zero (and with unit variance as before). This
shifting up of all the rewards has absolutely no e↵ect on the gradient bandit algorithm
because of the reward baseline term, which instantaneously adapts to the new level. But
if the baseline were omitted (that is, if ¯Rt was taken to be constant zero in (2.12)), then
performance would be signiﬁcantly degraded, as shown in the ﬁgure.
````

### PDF page 59 · book page 37 · b24

````text
1In the empirical results in this chapter, the baseline ¯Rt also included Rt.
````

### PDF page 59 · book page 37 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=59|View original page]]

### PDF page 60 · book page 38 · b01

````text
38
Chapter 2: Multi-armed Bandits
````

### PDF page 60 · book page 38 · b02

````text
100%
````

### PDF page 60 · book page 38 · b03

````text
α = 0.1
````

### PDF page 60 · book page 38 · b04

````text
80%
````

### PDF page 60 · book page 38 · b05

````text
with baseline
````

### PDF page 60 · book page 38 · b06

````text
α = 0.4
````

### PDF page 60 · book page 38 · b07

````text
60%
````

### PDF page 60 · book page 38 · b08

````text
%
Optimal
````

### PDF page 60 · book page 38 · b09

````text
α = 0.1
````

### PDF page 60 · book page 38 · b10

````text
40%
````

### PDF page 60 · book page 38 · b11

````text
action
````

### PDF page 60 · book page 38 · b12

````text
without baseline
````

### PDF page 60 · book page 38 · b13

````text
α = 0.4
````

### PDF page 60 · book page 38 · b14

````text
20%
````

### PDF page 60 · book page 38 · b15

````text
0%
````

### PDF page 60 · book page 38 · b16

````text
1
250
500
750
1000
````

### PDF page 60 · book page 38 · b17

````text
Steps
````

### PDF page 60 · book page 38 · b18

````text
Figure 2.5: Average performance of the gradient bandit algorithm with and without a reward
baseline on the 10-armed testbed when the q⇤(a) are chosen to be near +4 rather than near zero.
````

### PDF page 60 · book page 38 · b19

````text
The Bandit Gradient Algorithm as Stochastic Gradient Ascent
````

### PDF page 60 · book page 38 · b20

````text
One can gain a deeper insight into the gradient bandit algorithm by understanding
it as a stochastic approximation to gradient ascent. In exact gradient ascent, each
action preference Ht(a) would be incremented in proportion to the increment’s
e↵ect on performance:
````

### PDF page 60 · book page 38 · b21

````text
Ht+1(a) .= Ht(a) + ↵@E[Rt]
````

### PDF page 60 · book page 38 · b22

````text
@Ht(a) ,
(2.13)
````

### PDF page 60 · book page 38 · b23

````text
where the measure of performance here is the expected reward:
````

### PDF page 60 · book page 38 · b24

````text
E[Rt] =
````

### PDF page 60 · book page 38 · b25

````text
⇡t(x)q⇤(x),
````

### PDF page 60 · book page 38 · b26

````text
x
````

### PDF page 60 · book page 38 · b27

````text
X
````

### PDF page 60 · book page 38 · b28

````text
and the measure of the increment’s e↵ect is the partial derivative of this performance
measure with respect to the action preference. Of course, it is not possible to
implement gradient ascent exactly in our case because by assumption we do not
know the q⇤(x), but in fact the updates of our algorithm (2.12) are equal to (2.13)
in expected value, making the algorithm an instance of stochastic gradient ascent.
The calculations showing this require only beginning calculus, but take several
````

### PDF page 60 · book page 38 · visual evidence

Page inventory records 2 embedded image placements and 22 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=60|View original page]]

### PDF page 61 · book page 39 · b01

````text
2.8. Gradient Bandit Algorithms
39
````

### PDF page 61 · book page 39 · b02

````text
steps. First we take a closer look at the exact performance gradient:
````

### PDF page 61 · book page 39 · b03

````text
⇡t(x)q⇤(x)
````

### PDF page 61 · book page 39 · b04

````text
@E[Rt]
@Ht(a) =
@
@Ht(a)
````

### PDF page 61 · book page 39 · b05

````text
#
````

### PDF page 61 · book page 39 · b06

````text
x
````

### PDF page 61 · book page 39 · b07

````text
"X
````

### PDF page 61 · book page 39 · b08

````text
=
````

### PDF page 61 · book page 39 · b09

````text
q⇤(x) @⇡t(x)
````

### PDF page 61 · book page 39 · b10

````text
@Ht(a)
````

### PDF page 61 · book page 39 · b11

````text
x
````

### PDF page 61 · book page 39 · b12

````text
X
````

### PDF page 61 · book page 39 · b13

````text
=
````

### PDF page 61 · book page 39 · b14

````text
q⇤(x) −Bt
````

### PDF page 61 · book page 39 · b15

````text
@Ht(a),
````

### PDF page 61 · book page 39 · b16

````text
x
````

### PDF page 61 · book page 39 · b17

````text
X
````

### PDF page 61 · book page 39 · b18

````text
#
````

### PDF page 61 · book page 39 · b19

````text
$ @⇡t(x)
````

### PDF page 61 · book page 39 · b20

````text
x
````

### PDF page 61 · book page 39 · b21

````text
@ ⇡t(x)
@Ht(a) = 0. As Ht(a) is changed, some actions’
probabilities go up and some go down, but the sum of the changes must be zero
because the sum of the probabilities is always one.
````

### PDF page 61 · book page 39 · b22

````text
where Bt, called the baseline, can be any scalar that does not depend on x. We can
include a baseline here without changing the equality because the gradient sums
to zero over all the actions, P
````

### PDF page 61 · book page 39 · b23

````text
Next we multiply each term of the sum by ⇡t(x)/⇡t(x):
````

### PDF page 61 · book page 39 · b24

````text
⇡t(x)
````

### PDF page 61 · book page 39 · b25

````text
q⇤(x) −Bt
````

### PDF page 61 · book page 39 · b26

````text
@E[Rt]
@Ht(a) =
````

### PDF page 61 · book page 39 · b27

````text
@Ht(a)/⇡t(x).
````

### PDF page 61 · book page 39 · b28

````text
x
````

### PDF page 61 · book page 39 · b29

````text
X
````

### PDF page 61 · book page 39 · b30

````text
#
````

### PDF page 61 · book page 39 · b31

````text
$ @⇡t(x)
````

### PDF page 61 · book page 39 · b32

````text
The equation is now in the form of an expectation, summing over all possible values
x of the random variable At, then multiplying by the probability of taking those
values. Thus:
````

### PDF page 61 · book page 39 · b33

````text
= E
````

### PDF page 61 · book page 39 · b34

````text
q⇤(At) −Bt
````

### PDF page 61 · book page 39 · b35

````text
@Ht(a) /⇡t(At)
````

### PDF page 61 · book page 39 · b36

````text
3
````

### PDF page 61 · book page 39 · b37

````text
#
````

### PDF page 61 · book page 39 · b38

````text
$@⇡t(At)
````

### PDF page 61 · book page 39 · b39

````text
= E
````

### PDF page 61 · book page 39 · b40

````text
@Ht(a) /⇡t(At)
````

### PDF page 61 · book page 39 · b41

````text
Rt −¯Rt
````

### PDF page 61 · book page 39 · b42

````text
3
,
````

### PDF page 61 · book page 39 · b43

````text
#
````

### PDF page 61 · book page 39 · b44

````text
$@⇡t(At)
````

### PDF page 61 · book page 39 · b45

````text
where here we have chosen the baseline Bt = ¯Rt and substituted Rt for q⇤(At),
which is permitted because E[Rt|At] = q⇤(At). Shortly we will establish that
````

### PDF page 61 · book page 39 · b46

````text
@ ⇡t(x)
@Ht(a) = ⇡t(x)
````

### PDF page 61 · book page 39 · b47

````text
a=x −⇡t(a)
````

### PDF page 61 · book page 39 · b48

````text
, where
a=x is deﬁned to be 1 if a = x, else 0.
Assuming that for now, we have
````

### PDF page 61 · book page 39 · b49

````text
#
````

### PDF page 61 · book page 39 · b50

````text
$
````

### PDF page 61 · book page 39 · b51

````text
⇡t(At)
````

### PDF page 61 · book page 39 · b52

````text
/⇡t(At)
````

### PDF page 61 · book page 39 · b53

````text
= E
````

### PDF page 61 · book page 39 · b54

````text
Rt −¯Rt
````

### PDF page 61 · book page 39 · b55

````text
a=At −⇡t(a)
````

### PDF page 61 · book page 39 · b56

````text
.
````

### PDF page 61 · book page 39 · b57

````text
= E
````

### PDF page 61 · book page 39 · b58

````text
⇥#
````

### PDF page 61 · book page 39 · b59

````text
$
````

### PDF page 61 · book page 39 · b60

````text
#
````

### PDF page 61 · book page 39 · b61

````text
$
````

### PDF page 61 · book page 39 · b62

````text
⇤
````

### PDF page 61 · book page 39 · b63

````text
Rt −¯Rt
````

### PDF page 61 · book page 39 · b64

````text
a=At −⇡t(a)
````

### PDF page 61 · book page 39 · b65

````text
⇥#
````

### PDF page 61 · book page 39 · b66

````text
$#
````

### PDF page 61 · book page 39 · b67

````text
$⇤
````

### PDF page 61 · book page 39 · b68

````text
Recall that our plan has been to write the performance gradient as an expectation
of something that we can sample on each step, as we have just done, and then
update on each step in proportion to the sample. Substituting a sample of the
expectation above for the performance gradient in (2.13) yields:
````

### PDF page 61 · book page 39 · b69

````text
,
for all a,
````

### PDF page 61 · book page 39 · b70

````text
Ht+1(a) = Ht(a) + ↵
````

### PDF page 61 · book page 39 · b71

````text
Rt −¯Rt
````

### PDF page 61 · book page 39 · b72

````text
a=At −⇡t(a)
````

### PDF page 61 · book page 39 · b73

````text
#
````

### PDF page 61 · book page 39 · b74

````text
$#
````

### PDF page 61 · book page 39 · b75

````text
$
````

### PDF page 61 · book page 39 · b76

````text
which you may recognize as being equivalent to our original algorithm (2.12).
````

### PDF page 61 · book page 39 · visual evidence

Page inventory records 5 embedded image placements and 13 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=61|View original page]]

### PDF page 62 · book page 40 · b01

````text
40
Chapter 2: Multi-armed Bandits
````

### PDF page 62 · book page 40 · b02

````text
Thus it remains only to show that @ ⇡t(x)
````

### PDF page 62 · book page 40 · b03

````text
@Ht(a) = ⇡t(x)
````

### PDF page 62 · book page 40 · b04

````text
a=x −⇡t(a)
````

### PDF page 62 · book page 40 · b05

````text
, as we assumed.
Recall the standard quotient rule for derivatives:
````

### PDF page 62 · book page 40 · b06

````text
#
````

### PDF page 62 · book page 40 · b07

````text
$
````

### PDF page 62 · book page 40 · b08

````text
@f(x)
````

### PDF page 62 · book page 40 · b09

````text
@x g(x) −f(x) @g(x)
````

### PDF page 62 · book page 40 · b10

````text
@
@x
````

### PDF page 62 · book page 40 · b11

````text
g(x)
````

### PDF page 62 · book page 40 · b12

````text
@x
g(x)2
.
````

### PDF page 62 · book page 40 · b13

````text
f(x)
````

### PDF page 62 · book page 40 · b14

````text
3
=
````

### PDF page 62 · book page 40 · b15

````text
Using this, we can write
````

### PDF page 62 · book page 40 · b16

````text
@⇡t(x)
@Ht(a) =
@
@Ht(a) ⇡t(x)
````

### PDF page 62 · book page 40 · b17

````text
=
@
@Ht(a)
````

### PDF page 62 · book page 40 · b18

````text
"
````

### PDF page 62 · book page 40 · b19

````text
#
````

### PDF page 62 · book page 40 · b20

````text
y=1 eHt(y)
````

### PDF page 62 · book page 40 · b21

````text
y=1 eHt(y)
````

### PDF page 62 · book page 40 · b22

````text
@eHt(x)
````

### PDF page 62 · book page 40 · b23

````text
eHt(x)
Pk
````

### PDF page 62 · book page 40 · b24

````text
@Ht(a)
````

### PDF page 62 · book page 40 · b25

````text
=
````

### PDF page 62 · book page 40 · b26

````text
y=1 eHt(y) −eHt(x) @ Pk
````

### PDF page 62 · book page 40 · b27

````text
Pk
````

### PDF page 62 · book page 40 · b28

````text
y=1 eHt(y)
````

### PDF page 62 · book page 40 · b29

````text
⌘2
(by the quotient rule)
````

### PDF page 62 · book page 40 · b30

````text
@Ht(a)
⇣Pk
````

### PDF page 62 · book page 40 · b31

````text
=
````

### PDF page 62 · book page 40 · b32

````text
@x = ex)
````

### PDF page 62 · book page 40 · b33

````text
a=xeHt(x) Pk
````

### PDF page 62 · book page 40 · b34

````text
y=1 eHt(y)
````

### PDF page 62 · book page 40 · b35

````text
⌘2
(because @ex
````

### PDF page 62 · book page 40 · b36

````text
y=1 eHt(y) −eHt(x)eHt(a)
⇣Pk
````

### PDF page 62 · book page 40 · b37

````text
y=1 eHt(y)
````

### PDF page 62 · book page 40 · b38

````text
=
a=xeHt(x)
Pk
````

### PDF page 62 · book page 40 · b39

````text
⌘2
````

### PDF page 62 · book page 40 · b40

````text
y=1 eHt(y) −
eHt(x)eHt(a)
⇣Pk
````

### PDF page 62 · book page 40 · b41

````text
=
a=x⇡t(x) −⇡t(x)⇡t(a)
````

### PDF page 62 · book page 40 · b42

````text
.
Q.E.D.
````

### PDF page 62 · book page 40 · b43

````text
= ⇡t(x)
````

### PDF page 62 · book page 40 · b44

````text
a=x −⇡t(a)
````

### PDF page 62 · book page 40 · b45

````text
#
````

### PDF page 62 · book page 40 · b46

````text
$
````

### PDF page 62 · book page 40 · b47

````text
We have just shown that the expected update of the gradient bandit algorithm
is equal to the gradient of expected reward, and thus that the algorithm is an
instance of stochastic gradient ascent. This assures us that the algorithm has robust
convergence properties.
````

### PDF page 62 · book page 40 · b48

````text
Note that we did not require any properties of the reward baseline other than
that it does not depend on the selected action. For example, we could have set
it to zero, or to 1000, and the algorithm would still be an instance of stochastic
gradient ascent. The choice of the baseline does not a↵ect the expected update
of the algorithm, but it does a↵ect the variance of the update and thus the rate of
convergence (as shown, for example, in Figure 2.5). Choosing it as the average of
the rewards may not be the very best, but it is simple and works well in practice.
````

### PDF page 62 · book page 40 · visual evidence

Page inventory records 5 embedded image placements and 20 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=62|View original page]]

### PDF page 63 · book page 41 · b01

````text
2.9. Associative Search (Contextual Bandits)
41
````

### PDF page 63 · book page 41 · b02

````text
2.9
Associative Search (Contextual Bandits)
````

### PDF page 63 · book page 41 · b03

````text
So far in this chapter we have considered only nonassociative tasks, that is, tasks in which
there is no need to associate di↵erent actions with di↵erent situations. In these tasks
the learner either tries to ﬁnd a single best action when the task is stationary, or tries to
track the best action as it changes over time when the task is nonstationary. However,
in a general reinforcement learning task there is more than one situation, and the goal
is to learn a policy: a mapping from situations to the actions that are best in those
situations. To set the stage for the full problem, we brieﬂy discuss the simplest way in
which nonassociative tasks extend to the associative setting.
````

### PDF page 63 · book page 41 · b04

````text
As an example, suppose there are several di↵erent k-armed bandit tasks, and that on
each step you confront one of these chosen at random. Thus, the bandit task changes
randomly from step to step. If the probabilities with which each task is selected for you
do not change over time, this would appear as a single stationary k-armed bandit task,
and you could use one of the methods described in this chapter. Now suppose, however,
that when a bandit task is selected for you, you are given some distinctive clue about its
identity (but not its action values). Maybe you are facing an actual slot machine that
changes the color of its display as it changes its action values. Now you can learn a policy
associating each task, signaled by the color you see, with the best action to take when
facing that task—for instance, if red, select arm 1; if green, select arm 2. With the right
policy you can usually do much better than you could in the absence of any information
distinguishing one bandit task from another.
````

### PDF page 63 · book page 41 · b05

````text
This is an example of an associative search task, so called because it involves both
trial-and-error learning to search for the best actions, and association of these actions
with the situations in which they are best. Associative search tasks are often now called
contextual bandits in the literature. Associative search tasks are intermediate between
````

### PDF page 63 · book page 41 · b06

````text
the k-armed bandit problem and the full reinforcement learning problem. They are like
the full reinforcement learning problem in that they involve learning a policy, but they
are also like our version of the k-armed bandit problem in that each action a↵ects only
the immediate reward. If actions are allowed to a↵ect the next situation as well as the
reward, then we have the full reinforcement learning problem. We present this problem
in the next chapter and consider its ramiﬁcations throughout the rest of the book.
````

### PDF page 63 · book page 41 · b07

````text
Exercise 2.10 Suppose you face a 2-armed bandit task whose true action values change
````

### PDF page 63 · book page 41 · b08

````text
randomly from time step to time step. Speciﬁcally, suppose that, for any time step,
the true values of actions 1 and 2 are respectively 10 and 20 with probability 0.5 (case
A), and 90 and 80 with probability 0.5 (case B). If you are not able to tell which case
you face at any step, what is the best expected reward you can achieve and how should
you behave to achieve it? Now suppose that on each step you are told whether you are
facing case A or case B (although you still don’t know the true action values). This is an
associative search task. What is the best expected reward you can achieve in this task,
and how should you behave to achieve it?
⇤
````

### PDF page 63 · book page 41 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=63|View original page]]

### PDF page 64 · book page 42 · b01

````text
42
Chapter 2: Multi-armed Bandits
````

### PDF page 64 · book page 42 · b02

````text
2.10
Summary
````

### PDF page 64 · book page 42 · b03

````text
We have presented in this chapter several simple ways of balancing exploration and
````

### PDF page 64 · book page 42 · b04

````text
exploitation. The "-greedy methods choose randomly a small fraction of the time, whereas
UCB methods choose deterministically but achieve exploration by subtly favoring at each
step the actions that have so far received fewer samples. Gradient bandit algorithms
estimate not action values, but action preferences, and favor the more preferred actions
in a graded, probabilistic manner using a soft-max distribution. The simple expedient of
initializing estimates optimistically causes even greedy methods to explore signiﬁcantly.
````

### PDF page 64 · book page 42 · b05

````text
It is natural to ask which of these methods is best. Although this is a diﬃcult question
to answer in general, we can certainly run them all on the 10-armed testbed that we
have used throughout this chapter and compare their performances. A complication is
that they all have a parameter; to get a meaningful comparison we have to consider
their performance as a function of their parameter. Our graphs so far have shown the
course of learning over time for each algorithm and parameter setting, to produce a
learning curve for that algorithm and parameter setting. If we plotted learning curves
````

### PDF page 64 · book page 42 · b06

````text
for all algorithms and all parameter settings, then the graph would be too complex and
crowded to make clear comparisons. Instead we summarize a complete learning curve
by its average value over the 1000 steps; this value is proportional to the area under the
learning curve. Figure 2.6 shows this measure for the various bandit algorithms from
this chapter, each as a function of its own parameter shown on a single scale on the
x-axis. This kind of graph is called a parameter study. Note that the parameter values
are varied by factors of two and presented on a log scale. Note also the characteristic
inverted-U shapes of each algorithm’s performance; all the algorithms perform best at
an intermediate value of their parameter, neither too large nor too small. In assessing
````

### PDF page 64 · book page 42 · b07

````text
1.5
````

### PDF page 64 · book page 42 · b08

````text
greedy with
````

### PDF page 64 · book page 42 · b09

````text
UCB
````

### PDF page 64 · book page 42 · b10

````text
1.4
````

### PDF page 64 · book page 42 · b11

````text
optimistic
initialization
````

### PDF page 64 · book page 42 · b12

````text
α = 0.1
````

### PDF page 64 · book page 42 · b13

````text
Average
````

### PDF page 64 · book page 42 · b14

````text
1.3
````

### PDF page 64 · book page 42 · b15

````text
휀-greedy
````

### PDF page 64 · book page 42 · b16

````text
gradient
````

### PDF page 64 · book page 42 · b17

````text
bandit
````

### PDF page 64 · book page 42 · b18

````text
1.2
````

### PDF page 64 · book page 42 · b19

````text
reward
over ﬁrst 
1000 steps
````

### PDF page 64 · book page 42 · b20

````text
1.1
````

### PDF page 64 · book page 42 · b21

````text
1
````

### PDF page 64 · book page 42 · b22

````text
1
2
4
1/2
1/4
1/8
1/16
1/32
1/64
1/128
" ↵c Q0
````

### PDF page 64 · book page 42 · b23

````text
Figure 2.6: A parameter study of the various bandit algorithms presented in this chapter.
Each point is the average reward obtained over 1000 steps with a particular algorithm at a
particular setting of its parameter.
````

### PDF page 64 · book page 42 · visual evidence

Page inventory records 0 embedded image placements and 25 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=64|View original page]]

### PDF page 65 · book page 43 · b01

````text
2.10. Summary
43
````

### PDF page 65 · book page 43 · b02

````text
a method, we should attend not just to how well it does at its best parameter setting,
but also to how sensitive it is to its parameter value. All of these algorithms are fairly
insensitive, performing well over a range of parameter values varying by about an order
of magnitude. Overall, on this problem, UCB seems to perform best.
````

### PDF page 65 · book page 43 · b03

````text
Despite their simplicity, in our opinion the methods presented in this chapter can
fairly be considered the state of the art. There are more sophisticated methods, but their
complexity and assumptions make them impractical for the full reinforcement learning
problem that is our real focus. Starting in Chapter 5 we present learning methods for
solving the full reinforcement learning problem that use in part the simple methods
explored in this chapter.
````

### PDF page 65 · book page 43 · b04

````text
Although the simple methods explored in this chapter may be the best we can do
at present, they are far from a fully satisfactory solution to the problem of balancing
exploration and exploitation.
````

### PDF page 65 · book page 43 · b05

````text
One well-studied approach to balancing exploration and exploitation in k-armed bandit
problems is to compute a special kind of action value called a Gittins index. In certain
important special cases, this computation is tractable and leads directly to optimal
solutions, although it does require complete knowledge of the prior distribution of possible
problems, which we generally assume is not available. In addition, neither the theory
nor the computational tractability of this approach appear to generalize to the full
reinforcement learning problem that we consider in the rest of the book.
````

### PDF page 65 · book page 43 · b06

````text
The Gittins-index approach is an instance of Bayesian methods, which assume a known
initial distribution over the action values and then update the distribution exactly after
each step (assuming that the true action values are stationary). In general, the update
computations can be very complex, but for certain special distributions (called conjugate
priors) they are easy. One possibility is to then select actions at each step according
to their posterior probability of being the best action. This method, sometimes called
posterior sampling or Thompson sampling, often performs similarly to the best of the
distribution-free methods we have presented in this chapter.
````

### PDF page 65 · book page 43 · b07

````text
In the Bayesian setting it is even conceivable to compute the optimal balance between
exploration and exploitation. One can compute for any possible action the probability
of each possible immediate reward and the resultant posterior distributions over action
values. This evolving distribution becomes the information state of the problem. Given
a horizon, say of 1000 steps, one can consider all possible actions, all possible resulting
rewards, all possible next actions, all next rewards, and so on for all 1000 steps. Given
the assumptions, the rewards and probabilities of each possible chain of events can be
determined; one need only pick the best. But the tree of possibilities grows extremely
rapidly; even if there were only two actions and two rewards, the tree would have 22000
````

### PDF page 65 · book page 43 · b08

````text
leaves. It is generally not feasible to perform this immense computation exactly, but
perhaps it could be approximated eﬃciently. This approach would e↵ectively turn the
bandit problem into an instance of the full reinforcement learning problem. In the end, we
may be able to use approximate reinforcement learning methods such as those presented
in Part II of this book to approach this optimal solution. But that is a topic for research
and beyond the scope of this introductory book.
````

### PDF page 65 · book page 43 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=65|View original page]]

### PDF page 66 · book page 44 · b01

````text
44
Chapter 2: Multi-armed Bandits
````

### PDF page 66 · book page 44 · b02

````text
Exercise 2.11 (programming) Make a ﬁgure analogous to Figure 2.6 for the nonstationary
````

### PDF page 66 · book page 44 · b03

````text
case outlined in Exercise 2.5. Include the constant-step-size "-greedy algorithm with
↵=0.1. Use runs of 200,000 steps and, as a performance measure for each algorithm and
parameter setting, use the average reward over the last 100,000 steps.
⇤
````

### PDF page 66 · book page 44 · b04

````text
Bibliographical and Historical Remarks
````

### PDF page 66 · book page 44 · b05

````text
2.1
Bandit problems have been studied in statistics, engineering, and psychology. In
statistics, bandit problems fall under the heading “sequential design of experi-
ments,” introduced by Thompson (1933, 1934) and Robbins (1952), and studied
by Bellman (1956). Berry and Fristedt (1985) provide an extensive treatment of
bandit problems from the perspective of statistics. Narendra and Thathachar
(1989) treat bandit problems from the engineering perspective, providing a good
````

### PDF page 66 · book page 44 · b06

````text
discussion of the various theoretical traditions that have focused on them. In
psychology, bandit problems have played roles in statistical learning theory (e.g.,
Bush and Mosteller, 1955; Estes, 1950).
````

### PDF page 66 · book page 44 · b07

````text
The term greedy is often used in the heuristic search literature (e.g., Pearl, 1984).
The conﬂict between exploration and exploitation is known in control engineering
as the conﬂict between identiﬁcation (or estimation) and control (e.g., Witten,
1976b). Feldbaum (1965) called it the dual control problem, referring to the
need to solve the two problems of identiﬁcation and control simultaneously when
trying to control a system under uncertainty. In discussing aspects of genetic
algorithms, Holland (1975) emphasized the importance of this conﬂict, referring
to it as the conﬂict between the need to exploit and the need for new information.
````

### PDF page 66 · book page 44 · b08

````text
2.2
Action-value methods for our k-armed bandit problem were ﬁrst proposed by
Thathachar and Sastry (1985). These are often called estimator algorithms in the
learning automata literature. The term action value is due to Watkins (1989).
The ﬁrst to use "-greedy methods may also have been Watkins (1989, p. 187),
but the idea is so simple that some earlier use seems likely.
````

### PDF page 66 · book page 44 · b09

````text
2.4–5
This material falls under the general heading of stochastic iterative algorithms,
which is well covered by Bertsekas and Tsitsiklis (1996).
````

### PDF page 66 · book page 44 · b10

````text
2.6
Optimistic initialization was used in reinforcement learning by Sutton (1996).
````

### PDF page 66 · book page 44 · b11

````text
2.7
Early work on using estimates of the upper conﬁdence bound to select actions
was done by Lai and Robbins (1985), Kaelbling (1993b), and Agrawal (1995).
The UCB algorithm we present here is called UCB1 in the literature and was
ﬁrst developed by Auer, Cesa-Bianchi and Fischer (2002).
````

### PDF page 66 · book page 44 · b12

````text
2.8
Gradient bandit algorithms are a special case of the gradient-based reinforcement
learning algorithms introduced by Williams (1992) that later developed into the
actor–critic and policy-gradient algorithms that we treat later in this book. Our
development here was inﬂuenced by that by Balaraman Ravindran (personal
````

### PDF page 66 · book page 44 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=66|View original page]]

### PDF page 67 · book page 45 · b01

````text
2.10. Summary
45
````

### PDF page 67 · book page 45 · b02

````text
communication). Further discussion of the choice of baseline is provided by
Greensmith, Bartlett, and Baxter (2002, 2004) and by Dick (2015).
Early
systematic studies of algorithms like this were done by Sutton (1984).
````

### PDF page 67 · book page 45 · b03

````text
The term soft-max for the action selection rule (2.11) is due to Bridle (1990).
This rule appears to have been ﬁrst proposed by Luce (1959).
````

### PDF page 67 · book page 45 · b04

````text
2.9
The term associative search and the corresponding problem were introduced by
Barto, Sutton, and Brouwer (1981). The term associative reinforcement learning
has also been used for associative search (Barto and Anandan, 1985), but we
prefer to reserve that term as a synonym for the full reinforcement learning
problem (as in Sutton, 1984). (And, as we noted, the modern literature also
uses the term “contextual bandits” for this problem.) We note that Thorndike’s
Law of E↵ect (quoted in Chapter 1) describes associative search by referring
to the formation of associative links between situations (states) and actions.
According to the terminology of operant, or instrumental, conditioning (e.g.,
Skinner, 1938), a discriminative stimulus is a stimulus that signals the presence
of a particular reinforcement contingency. In our terms, di↵erent discriminative
stimuli correspond to di↵erent states.
````

### PDF page 67 · book page 45 · b05

````text
2.10
Bellman (1956) was the ﬁrst to show how dynamic programming could be used
to compute the optimal balance between exploration and exploitation within a
Bayesian formulation of the problem. The Gittins index approach is due to Gittins
and Jones (1974). Du↵(1995) showed how it is possible to learn Gittins indices
for bandit problems through reinforcement learning. The survey by Kumar (1985)
provides a good discussion of Bayesian and non-Bayesian approaches to these
problems. The term information state comes from the literature on partially
observable MDPs; see, for example, Lovejoy (1991).
````

### PDF page 67 · book page 45 · b06

````text
Other theoretical research focuses on the eﬃciency of exploration, usually ex-
pressed as how quickly an algorithm can approach an optimal decision-making
policy. One way to formalize exploration eﬃciency is by adapting to reinforcement
learning the notion of sample complexity for a supervised learning algorithm,
which is the number of training examples the algorithm needs to attain a desired
degree of accuracy in learning the target function. A deﬁnition of the sample
complexity of exploration for a reinforcement learning algorithm is the number of
time steps in which the algorithm does not select near-optimal actions (Kakade,
2003). Li (2012) discusses this and several other approaches in a survey of theo-
retical approaches to exploration eﬃciency in reinforcement learning. A thorough
modern treatment of Thompson sampling is provided by Russo et al. (2018).
````

### PDF page 67 · book page 45 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=67|View original page]]

### PDF page 68 · book page 46 · visual evidence

Page inventory records 0 embedded image placements and 0 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=68|View original page]]
