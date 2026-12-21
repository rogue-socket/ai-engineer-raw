# Off-policy Methods with Approximation continued

[[AI Engineer - Knowledge Graph/Graph/Books/Sutton and Barto — Reinforcement Learning|Book and coverage index]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=301|Original PDF pages 301–308]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

# Off-policy Methods with Approximation continued

### PDF page 301 · book page 279 · b01

````text
11.7. Gradient-TD Methods
279
````

### PDF page 301 · book page 279 · b02

````text
Substituting these expectations for the three factors in our expression for the gradient of
the PBE, we get
````

### PDF page 301 · book page 279 · b03

````text
xtx>
````

### PDF page 301 · book page 279 · b04

````text
E
````

### PDF page 301 · book page 279 · b05

````text
t
````

### PDF page 301 · book page 279 · b06

````text
t
````

### PDF page 301 · book page 279 · b07

````text
rPBE(w) = 2E
````

### PDF page 301 · book page 279 · b08

````text
⇢t(γxt+1 −xt)x>
````

### PDF page 301 · book page 279 · b09

````text
⇥
````

### PDF page 301 · book page 279 · b10

````text
⇤
````

### PDF page 301 · book page 279 · b11

````text
⇥
````

### PDF page 301 · book page 279 · b12

````text
⇤−1 E[⇢tδtxt] .
(11.27)
````

### PDF page 301 · book page 279 · b13

````text
It might not be obvious that we have made any progress by writing the gradient in this
form. It is a product of three expressions and the ﬁrst and last are not independent.
They both depend on the next feature vector xt+1; we cannot simply sample both of
these expectations and then multiply the samples. This would give us a biased estimate
of the gradient just as in the residual-gradient algorithm.
````

### PDF page 301 · book page 279 · b14

````text
Another idea would be to estimate the three expectations separately and then combine
them to produce an unbiased estimate of the gradient. This would work, but would
require a lot of computational resources, particularly to store the ﬁrst two expectations,
which are d ⇥d matrices, and to compute the inverse of the second. This idea can be
improved. If two of the three expectations are estimated and stored, then the third could
be sampled and used in conjunction with the two stored quantities. For example, you
could store estimates of the second two quantities (using the increment inverse-updating
techniques in Section 9.8) and then sample the ﬁrst expression. Unfortunately, the overall
algorithm would still be of quadratic complexity (of order O(d2)).
````

### PDF page 301 · book page 279 · b15

````text
The idea of storing some estimates separately and then combining them with samples
is a good one and is also used in Gradient-TD methods. Gradient-TD methods estimate
and store the product of the second two factors in (11.27). These factors are a d ⇥d
matrix and a d-vector, so their product is just a d-vector, like w itself. We denote this
second learned vector as v:
````

### PDF page 301 · book page 279 · b16

````text
xtx>
````

### PDF page 301 · book page 279 · b17

````text
t
````

### PDF page 301 · book page 279 · b18

````text
v ⇡E
````

### PDF page 301 · book page 279 · b19

````text
⇥
````

### PDF page 301 · book page 279 · b20

````text
⇤−1 E[⇢tδtxt] .
(11.28)
````

### PDF page 301 · book page 279 · b21

````text
This form is familiar to students of linear supervised learning. It is the solution to a linear
least-squares problem that tries to approximate ⇢tδt from the features. The standard
SGD method for incrementally ﬁnding the vector v that minimizes the expected squared
error
````

### PDF page 301 · book page 279 · b22

````text
v>xt −⇢tδt
````

### PDF page 301 · book page 279 · b23

````text
$2 is known as the Least Mean Square (LMS) rule (here augmented
with an importance sampling ratio):
````

### PDF page 301 · book page 279 · b24

````text
#
````

### PDF page 301 · book page 279 · b25

````text
xt,
````

### PDF page 301 · book page 279 · b26

````text
vt+1 .= vt + β⇢t
````

### PDF page 301 · book page 279 · b27

````text
t xt
````

### PDF page 301 · book page 279 · b28

````text
δt −v>
````

### PDF page 301 · book page 279 · b29

````text
#
````

### PDF page 301 · book page 279 · b30

````text
$
````

### PDF page 301 · book page 279 · b31

````text
where β > 0 is another step-size parameter. We can use this method to e↵ectively achieve
(11.28) with O(d) storage and per-step computation.
````

### PDF page 301 · book page 279 · b32

````text
Given a stored estimate vt approximating (11.28), we can update our main parameter
vector wt using SGD methods based on (11.27). The simplest such rule is
````

### PDF page 301 · book page 279 · b33

````text
2↵rPBE(wt)
(the general SGD rule)
````

### PDF page 301 · book page 279 · b34

````text
wt+1 = wt −1
````

### PDF page 301 · book page 279 · b35

````text
xtx>
````

### PDF page 301 · book page 279 · b36

````text
E
````

### PDF page 301 · book page 279 · b37

````text
t
````

### PDF page 301 · book page 279 · b38

````text
t
````

### PDF page 301 · book page 279 · b39

````text
= wt −1
````

### PDF page 301 · book page 279 · b40

````text
⇢t(γxt+1 −xt)x>
````

### PDF page 301 · book page 279 · b41

````text
2↵2E
⇥
````

### PDF page 301 · book page 279 · b42

````text
⇤
````

### PDF page 301 · book page 279 · b43

````text
⇥
````

### PDF page 301 · book page 279 · b44

````text
⇤−1 E[⇢tδtxt]
(from (11.27))
````

### PDF page 301 · book page 279 · b45

````text
xtx>
````

### PDF page 301 · book page 279 · b46

````text
= wt + ↵E
````

### PDF page 301 · book page 279 · b47

````text
E
````

### PDF page 301 · book page 279 · b48

````text
t
````

### PDF page 301 · book page 279 · b49

````text
t
````

### PDF page 301 · book page 279 · b50

````text
⇢t(xt −γxt+1)x>
````

### PDF page 301 · book page 279 · b51

````text
vt
(based on (11.28))
````

### PDF page 301 · book page 279 · b52

````text
t
````

### PDF page 301 · book page 279 · b53

````text
⇥
````

### PDF page 301 · book page 279 · b54

````text
⇤
````

### PDF page 301 · book page 279 · b55

````text
⇥
````

### PDF page 301 · book page 279 · b56

````text
⇤−1 E[⇢tδtxt]
(11.29)
````

### PDF page 301 · book page 279 · b57

````text
⇡wt + ↵E
````

### PDF page 301 · book page 279 · b58

````text
⇢t(xt −γxt+1)x>
````

### PDF page 301 · book page 279 · b59

````text
⇥
````

### PDF page 301 · book page 279 · b60

````text
⇤
````

### PDF page 301 · book page 279 · b61

````text
t vt.
(sampling)
````

### PDF page 301 · book page 279 · b62

````text
⇡wt + ↵⇢t (xt −γxt+1) x>
````

### PDF page 301 · book page 279 · visual evidence

Page inventory records 0 embedded image placements and 6 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=301|View original page]]

### PDF page 302 · book page 280 · b01

````text
280
Chapter 11: O↵-policy Methods with Approximation
````

### PDF page 302 · book page 280 · b02

````text
This algorithm is called GTD2. Note that if the ﬁnal inner product (x>
````

### PDF page 302 · book page 280 · b03

````text
t vt) is done ﬁrst,
then the entire algorithm is of O(d) complexity.
````

### PDF page 302 · book page 280 · b04

````text
A slightly better algorithm can be derived by doing a few more analytic steps before
substituting in vt. Continuing from (11.29):
````

### PDF page 302 · book page 280 · b05

````text
xtx>
````

### PDF page 302 · book page 280 · b06

````text
wt+1 = wt + ↵E
````

### PDF page 302 · book page 280 · b07

````text
E
````

### PDF page 302 · book page 280 · b08

````text
t
````

### PDF page 302 · book page 280 · b09

````text
t
````

### PDF page 302 · book page 280 · b10

````text
⇢t(xt −γxt+1)x>
````

### PDF page 302 · book page 280 · b11

````text
⇥
````

### PDF page 302 · book page 280 · b12

````text
⇤
````

### PDF page 302 · book page 280 · b13

````text
⇥
````

### PDF page 302 · book page 280 · b14

````text
⇤−1 E[⇢tδtxt]
````

### PDF page 302 · book page 280 · b15

````text
⇢txtx>
````

### PDF page 302 · book page 280 · b16

````text
⇢txt+1x>
````

### PDF page 302 · book page 280 · b17

````text
xtx>
````

### PDF page 302 · book page 280 · b18

````text
= wt + ↵
````

### PDF page 302 · book page 280 · b19

````text
E
````

### PDF page 302 · book page 280 · b20

````text
E
````

### PDF page 302 · book page 280 · b21

````text
t
````

### PDF page 302 · book page 280 · b22

````text
t
````

### PDF page 302 · book page 280 · b23

````text
t
````

### PDF page 302 · book page 280 · b24

````text
−γE
````

### PDF page 302 · book page 280 · b25

````text
#
````

### PDF page 302 · book page 280 · b26

````text
⇥
````

### PDF page 302 · book page 280 · b27

````text
⇤
````

### PDF page 302 · book page 280 · b28

````text
⇥
````

### PDF page 302 · book page 280 · b29

````text
⇤$
````

### PDF page 302 · book page 280 · b30

````text
⇥
````

### PDF page 302 · book page 280 · b31

````text
⇤−1 E[⇢tδtxt]
````

### PDF page 302 · book page 280 · b32

````text
xtx>
````

### PDF page 302 · book page 280 · b33

````text
⇢txt+1x>
````

### PDF page 302 · book page 280 · b34

````text
xtx>
````

### PDF page 302 · book page 280 · b35

````text
= wt + ↵
````

### PDF page 302 · book page 280 · b36

````text
E
````

### PDF page 302 · book page 280 · b37

````text
E
````

### PDF page 302 · book page 280 · b38

````text
t
````

### PDF page 302 · book page 280 · b39

````text
t
````

### PDF page 302 · book page 280 · b40

````text
t
````

### PDF page 302 · book page 280 · b41

````text
−γE
````

### PDF page 302 · book page 280 · b42

````text
#
````

### PDF page 302 · book page 280 · b43

````text
⇥
````

### PDF page 302 · book page 280 · b44

````text
⇤
````

### PDF page 302 · book page 280 · b45

````text
⇥
````

### PDF page 302 · book page 280 · b46

````text
⇤$
````

### PDF page 302 · book page 280 · b47

````text
⇥
````

### PDF page 302 · book page 280 · b48

````text
⇤−1 E[⇢tδtxt]
````

### PDF page 302 · book page 280 · b49

````text
⇢txt+1x>
````

### PDF page 302 · book page 280 · b50

````text
xtx>
````

### PDF page 302 · book page 280 · b51

````text
= wt + ↵
````

### PDF page 302 · book page 280 · b52

````text
E
````

### PDF page 302 · book page 280 · b53

````text
t
````

### PDF page 302 · book page 280 · b54

````text
t
````

### PDF page 302 · book page 280 · b55

````text
E[⇢tδtxt] −γE
````

### PDF page 302 · book page 280 · b56

````text
⇣
````

### PDF page 302 · book page 280 · b57

````text
⌘
````

### PDF page 302 · book page 280 · b58

````text
⇥
````

### PDF page 302 · book page 280 · b59

````text
⇤
````

### PDF page 302 · book page 280 · b60

````text
⇥
````

### PDF page 302 · book page 280 · b61

````text
⇤−1 E[⇢tδtxt]
````

### PDF page 302 · book page 280 · b62

````text
(based on (11.28))
````

### PDF page 302 · book page 280 · b63

````text
⇢txt+1x>
````

### PDF page 302 · book page 280 · b64

````text
vt
````

### PDF page 302 · book page 280 · b65

````text
t
````

### PDF page 302 · book page 280 · b66

````text
⇡wt + ↵
````

### PDF page 302 · book page 280 · b67

````text
E[⇢tδtxt] −γE
````

### PDF page 302 · book page 280 · b68

````text
,
(sampling)
````

### PDF page 302 · book page 280 · b69

````text
#
````

### PDF page 302 · book page 280 · b70

````text
⇥
````

### PDF page 302 · book page 280 · b71

````text
⇤
````

### PDF page 302 · book page 280 · b72

````text
$
````

### PDF page 302 · book page 280 · b73

````text
t vt
````

### PDF page 302 · book page 280 · b74

````text
⇡wt + ↵⇢t
````

### PDF page 302 · book page 280 · b75

````text
δtxt −γxt+1x>
````

### PDF page 302 · book page 280 · b76

````text
#
````

### PDF page 302 · book page 280 · b77

````text
$
````

### PDF page 302 · book page 280 · b78

````text
which again is O(d) if the ﬁnal product (x>
````

### PDF page 302 · book page 280 · b79

````text
t vt) is done ﬁrst. This algorithm is known as
either TD(0) with gradient correction (TDC) or, alternatively, as GTD(0).
````

### PDF page 302 · book page 280 · b80

````text
Figure 11.5 shows a sample and the expected behavior of TDC on Baird’s counterex-
ample. As intended, the PBE falls to zero, but note that the individual components
of the parameter vector do not approach zero. In fact, these values are still far from
````

### PDF page 302 · book page 280 · b81

````text
10
````

### PDF page 302 · book page 280 · b82

````text
TDC
Expected TDC
````

### PDF page 302 · book page 280 · b83

````text
w7
````

### PDF page 302 · book page 280 · b84

````text
w7
````

### PDF page 302 · book page 280 · b85

````text
5
````

### PDF page 302 · book page 280 · b86

````text
VE
````

### PDF page 302 · book page 280 · b87

````text
w1– w6
````

### PDF page 302 · book page 280 · b88

````text
w1– w6
````

### PDF page 302 · book page 280 · b89

````text
p
````

### PDF page 302 · book page 280 · b90

````text
2
````

### PDF page 302 · book page 280 · b91

````text
VE
p
````

### PDF page 302 · book page 280 · b92

````text
PBE
````

### PDF page 302 · book page 280 · b93

````text
PBE
````

### PDF page 302 · book page 280 · b94

````text
0
````

### PDF page 302 · book page 280 · b95

````text
p
````

### PDF page 302 · book page 280 · b96

````text
p
````

### PDF page 302 · book page 280 · b97

````text
w8
w8
````

### PDF page 302 · book page 280 · b98

````text
-2.34
````

### PDF page 302 · book page 280 · b99

````text
0
1000
0
1000
Steps
````

### PDF page 302 · book page 280 · b100

````text
Sweeps
````

### PDF page 302 · book page 280 · b101

````text
Figure 11.5: The behavior of the TDC algorithm on Baird’s counterexample. On the left is
shown a typical single run, and on the right is shown the expected behavior of this algorithm if
the updates are done synchronously (analogous to (11.9), except for the two TDC parameter
vectors). The step sizes were ↵= 0.005 and β = 0.05.
````

### PDF page 302 · book page 280 · visual evidence

Page inventory records 2 embedded image placements and 18 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=302|View original page]]

### PDF page 303 · book page 281 · b01

````text
11.8. Emphatic-TD Methods
281
````

### PDF page 303 · book page 281 · b02

````text
an optimal solution, ˆv(s) = 0, for all s, for which w would have to be proportional to
(1, 1, 1, 1, 1, 1, 4, −2)>. After 1000 iterations we are still far from an optimal solution, as
````

### PDF page 303 · book page 281 · b03

````text
we can see from the VE, which remains almost 2. The system is actually converging to
an optimal solution, but progress is extremely slow because the PBE is already so close
to zero.
````

### PDF page 303 · book page 281 · b04

````text
GTD2 and TDC both involve two learning processes, a primary one for w and a
secondary one for v. The logic of the primary learning process relies on the secondary
learning process having ﬁnished, at least approximately, whereas the secondary learning
process proceeds without being inﬂuenced by the ﬁrst. We call this sort of asymmetrical
dependence a cascade. In cascades we often assume that the secondary learning process
is proceeding faster and thus is always at its asymptotic value, ready and accurate to
assist the primary learning process. The convergence proofs for these methods often make
this assumption explicitly. These are called two-time-scale proofs. The fast time scale is
that of the secondary learning process, and the slower time scale is that of the primary
learning process. If ↵is the step size of the primary learning process, and β is the step
size of the secondary learning process, then these convergence proofs will typically require
that in the limit β ! 0 and ↵
````

### PDF page 303 · book page 281 · b05

````text
β ! 0.
Gradient-TD methods are currently the most well understood and widely used stable
o↵-policy methods. There are extensions to action values and control (GQ, Maei et al.,
2010), to eligibility traces (GTD(λ) and GQ(λ), Maei, 2011; Maei and Sutton, 2010), and
to nonlinear function approximation (Maei et al., 2009). There have also been proposed
hybrid algorithms midway between semi-gradient TD and gradient TD (Hackman, 2012;
White and White, 2016). Hybrid-TD algorithms behave like Gradient-TD algorithms in
````

### PDF page 303 · book page 281 · b06

````text
states where the target and behavior policies are very di↵erent, and behave like semi-
gradient algorithms in states where the target and behavior policies are the same. Finally,
the Gradient-TD idea has been combined with the ideas of proximal methods and control
variates to produce more eﬃcient methods (Mahadevan et al., 2014; Du et al., 2017).
````

### PDF page 303 · book page 281 · b07

````text
11.8
Emphatic-TD Methods
````

### PDF page 303 · book page 281 · b08

````text
We turn now to the second major strategy that has been extensively explored for obtaining
````

### PDF page 303 · book page 281 · b09

````text
a cheap and eﬃcient o↵-policy learning method with function approximation. Recall
that linear semi-gradient TD methods are eﬃcient and stable when trained under the
on-policy distribution, and that we showed in Section 9.4 that this has to do with the
positive deﬁniteness of the matrix A (9.11)4 and the match between the on-policy state
distribution µ⇡and the state-transition probabilities p(s|s, a) under the target policy. In
o↵-policy learning, we reweight the state transitions using importance sampling so that
they become appropriate for learning about the target policy, but the state distribution
is still that of the behavior policy. There is a mismatch. A natural idea is to somehow
reweight the states, emphasizing some and de-emphasizing others, so as to return the
distribution of updates to the on-policy distribution. There would then be a match,
and stability and convergence would follow from existing results. This is the idea of
````

### PDF page 303 · book page 281 · b10

````text
.
````

### PDF page 303 · book page 281 · b11

````text
x(s)E
````

### PDF page 303 · book page 281 · b12

````text
4In the o↵-policy case, the matrix A is generally deﬁned as Es⇠b
⇥
````

### PDF page 303 · book page 281 · b13

````text
⇥
````

### PDF page 303 · book page 281 · b14

````text
⇤⇤
````

### PDF page 303 · book page 281 · b15

````text
x(St+1)>"" St =s, At ⇠⇡
````

### PDF page 303 · book page 281 · visual evidence

Page inventory records 0 embedded image placements and 5 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=303|View original page]]

### PDF page 304 · book page 282 · b01

````text
282
Chapter 11: O↵-policy Methods with Approximation
````

### PDF page 304 · book page 282 · b02

````text
Emphatic-TD methods, ﬁrst introduced for on-policy training in Section 9.11.
````

### PDF page 304 · book page 282 · b03

````text
Actually, the notion of “the on-policy distribution” is not quite right, as there are many
on-policy distributions, and any one of these is suﬃcient to guarantee stability. Consider
an undiscounted episodic problem. The way episodes terminate is fully determined by the
transition probabilities, but there may be several di↵erent ways the episodes might begin.
However the episodes start, if all state transitions are due to the target policy, then the
state distribution that results is an on-policy distribution. You might start close to the
terminal state and visit only a few states with high probability before ending the episode.
Or you might start far away and pass through many states before terminating. Both are
on-policy distributions, and training on both with a linear semi-gradient method would
be guaranteed to be stable. However the process starts, an on-policy distribution results
as long as all states encountered are updated up until termination.
````

### PDF page 304 · book page 282 · b04

````text
If there is discounting, it can be treated as partial or probabilistic termination for these
purposes. If γ = 0.9, then we can consider that with probability 0.1 the process terminates
on every time step and then immediately restarts in the state that is transitioned to. A
discounted problem is one that is continually terminating and restarting with probability
1 −γ on every step. This way of thinking about discounting is an example of a more
general notion of pseudo termination—termination that does not a↵ect the sequence of
state transitions, but does a↵ect the learning process and the quantities being learned.
This kind of pseudo termination is important to o↵-policy learning because the restarting
is optional—remember we can start any way we want to—and the termination relieves
the need to keep including encountered states within the on-policy distribution. That is,
if we don’t consider the new states as restarts, then discounting quickly gives us a limited
on-policy distribution.
````

### PDF page 304 · book page 282 · b05

````text
The one-step Emphatic-TD algorithm for learning episodic state values is deﬁned by:
````

### PDF page 304 · book page 282 · b06

````text
δt = Rt+1 + γˆv(St+1,wt) −ˆv(St,wt),
````

### PDF page 304 · book page 282 · b07

````text
wt+1 = wt + ↵Mt⇢tδtrˆv(St,wt),
````

### PDF page 304 · book page 282 · b08

````text
Mt = γ⇢t−1Mt−1 + It,
````

### PDF page 304 · book page 282 · b09

````text
with It, the interest, being arbitrary and Mt, the emphasis, being initialized to M−1 = 0.
How does this algorithm perform on Baird’s counterexample? Figure 11.6 shows the
trajectory in expectation of the components of the parameter vector (for the case in
which It =1, for all t). There are some oscillations but eventually everything converges
and the VE goes to zero. These trajectories are obtained by iteratively computing the
expectation of the parameter vector trajectory without any of the variance due to sampling
of transitions and rewards. We do not show the results of applying the Emphatic-TD
algorithm directly because its variance on Baird’s counterexample is so high that it is
nigh impossible to get consistent results in computational experiments. The algorithm
converges to the optimal solution in theory on this problem, but in practice it does
not. We turn to the topic of reducing the variance of all these algorithms in the next
section.
````

### PDF page 304 · book page 282 · visual evidence

Page inventory records 0 embedded image placements and 2 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=304|View original page]]

### PDF page 305 · book page 283 · b01

````text
11.9. Reducing Variance
283
````

### PDF page 305 · book page 283 · b02

````text
10
````

### PDF page 305 · book page 283 · b03

````text
w7
````

### PDF page 305 · book page 283 · b04

````text
5
````

### PDF page 305 · book page 283 · b05

````text
VE
````

### PDF page 305 · book page 283 · b06

````text
w1– w6
````

### PDF page 305 · book page 283 · b07

````text
2
````

### PDF page 305 · book page 283 · b08

````text
p
````

### PDF page 305 · book page 283 · b09

````text
0
````

### PDF page 305 · book page 283 · b10

````text
w8
````

### PDF page 305 · book page 283 · b11

````text
-5
````

### PDF page 305 · book page 283 · b12

````text
0
1000
````

### PDF page 305 · book page 283 · b13

````text
Sweeps
````

### PDF page 305 · book page 283 · b14

````text
Figure 11.6: The behavior of the one-step Emphatic-TD algorithm in expectation on Baird’s
counterexample. The step size was ↵= 0.03.
````

### PDF page 305 · book page 283 · b15

````text
11.9
Reducing Variance
````

### PDF page 305 · book page 283 · b16

````text
O↵-policy learning is inherently of greater variance than on-policy learning. This is not
surprising; if you receive data less closely related to a policy, you should expect to learn
less about the policy’s values. In the extreme, one may be able to learn nothing. You
can’t expect to learn how to drive by cooking dinner, for example. Only if the target and
behavior policies are related, if they visit similar states and take similar actions, should
one be able to make signiﬁcant progress in o↵-policy training.
````

### PDF page 305 · book page 283 · b17

````text
On the other hand, any policy has many neighbors, many similar policies with con-
siderable overlap in states visited and actions chosen, and yet which are not identical.
The raison d’ˆetre of o↵-policy learning is to enable generalization to this vast number
of related-but-not-identical policies. The problem remains of how to make the best use
of the experience. Now that we have some methods that are stable in expected value
(if the step sizes are set right), attention naturally turns to reducing the variance of the
````

### PDF page 305 · book page 283 · b18

````text
estimates. There are many possible ideas, and we can just touch on a few of them in this
introductory text.
````

### PDF page 305 · book page 283 · b19

````text
Why is controlling variance especially critical in o↵-policy methods based on importance
sampling? As we have seen, importance sampling often involves products of policy ratios.
The ratios are always one in expectation (5.13), but their actual values may be very high
or as low as zero. Successive ratios are uncorrelated, so their products are also always one
in expected value, but they can be of very high variance. Recall that these ratios multiply
the step size in SGD methods, so high variance means taking steps that vary greatly in
their sizes. This is problematic for SGD because of the occasional very large steps. They
must not be so large as to take the parameter to a part of the space with a very di↵erent
gradient. SGD methods rely on averaging over multiple steps to get a good sense of
the gradient, and if they make large moves from single samples they become unreliable.
If the step-size parameter is set small enough to prevent this, then the expected step
````

### PDF page 305 · book page 283 · visual evidence

Page inventory records 1 embedded image placements and 15 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=305|View original page]]

### PDF page 306 · book page 284 · b01

````text
284
Chapter 11: O↵-policy Methods with Approximation
````

### PDF page 306 · book page 284 · b02

````text
can end up being very small, resulting in very slow learning. The notions of momentum
(Derthick, 1984), of Polyak-Ruppert averaging (Polyak, 1990; Ruppert, 1988; Polyak and
````

### PDF page 306 · book page 284 · b03

````text
Juditsky, 1992), or further extensions of these ideas may signiﬁcantly help. Methods for
adaptively setting separate step sizes for di↵erent components of the parameter vector
are also pertinent (e.g., Jacobs, 1988; Sutton, 1992b, c), as are the “importance weight
aware” updates of Karampatziakis and Langford (2010).
````

### PDF page 306 · book page 284 · b04

````text
In Chapter 5 we saw how weighted importance sampling is signiﬁcantly better behaved,
with lower variance updates, than ordinary importance sampling. However, adapting
weighted importance sampling to function approximation is challenging and can probably
only be done approximately with O(d) complexity (Mahmood and Sutton, 2015).
````

### PDF page 306 · book page 284 · b05

````text
The Tree Backup algorithm (Section 7.5) shows that it is possible to perform some
o↵-policy learning without using importance sampling. This idea has been extended to
the o↵-policy case to produce stable and more eﬃcient methods by Munos, Stepleton,
Harutyunyan, and Bellemare (2016) and by Mahmood, Yu and Sutton (2017).
````

### PDF page 306 · book page 284 · b06

````text
Another, complementary strategy is to allow the target policy to be determined in
part by the behavior policy, in such a way that it never can be so di↵erent from it to
create large importance sampling ratios. For example, the target policy can be deﬁned by
reference to the behavior policy, as in the “recognizers” proposed by Precup et al. (2006).
````

### PDF page 306 · book page 284 · b07

````text
11.10
Summary
````

### PDF page 306 · book page 284 · b08

````text
O↵-policy learning is a tempting challenge, testing our ingenuity in designing stable and
eﬃcient learning algorithms. Tabular Q-learning makes o↵-policy learning seem easy,
and it has natural generalizations to Expected Sarsa and to the Tree Backup algorithm.
But as we have seen in this chapter, the extension of these ideas to signiﬁcant function
approximation, even linear function approximation, involves new challenges and forces us
to deepen our understanding of reinforcement learning algorithms.
````

### PDF page 306 · book page 284 · b09

````text
Why go to such lengths? One reason to seek o↵-policy algorithms is to give ﬂexibility
in dealing with the tradeo↵between exploration and exploitation. Another is to free
behavior from learning, and avoid the tyranny of the target policy. TD learning appears
to hold out the possibility of learning about multiple things in parallel, of using one
stream of experience to solve many tasks simultaneously. We can certainly do this in
special cases, just not in every case that we would like to or as eﬃciently as we would
like to.
````

### PDF page 306 · book page 284 · b10

````text
In this chapter we divided the challenge of o↵-policy learning into two parts. The
ﬁrst part, correcting the targets of learning for the behavior policy, is straightforwardly
dealt with using the techniques devised earlier for the tabular case, albeit at the cost of
increasing the variance of the updates and thereby slowing learning. High variance will
probably always remains a challenge for o↵-policy learning.
````

### PDF page 306 · book page 284 · b11

````text
The second part of the challenge of o↵-policy learning emerges as the instability
of semi-gradient TD methods that involve bootstrapping. We seek powerful function
approximation, o↵-policy learning, and the eﬃciency and ﬂexibility of bootstrapping
````

### PDF page 306 · book page 284 · visual evidence

Page inventory records 0 embedded image placements and 1 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=306|View original page]]

### PDF page 307 · book page 285 · b01

````text
11.10.
Summary
285
````

### PDF page 307 · book page 285 · b02

````text
TD methods, but it is challenging to combine all three aspects of this deadly triad in
one algorithm without introducing the potential for instability. There have been several
attempts. The most popular has been to seek to perform true stochastic gradient descent
(SGD) in the Bellman error (a.k.a. the Bellman residual). However, our analysis concludes
````

### PDF page 307 · book page 285 · b03

````text
that this is not an appealing goal in many cases, and that anyway it is impossible to
achieve with a learning algorithm—the gradient of the BE is not learnable from experience
that reveals only feature vectors and not underlying states. Another approach, Gradient-
TD methods, performs SGD in the projected Bellman error. The gradient of the PBE
is learnable with O(d) complexity, but at the cost of a second parameter vector with a
second step size. The newest family of methods, Emphatic-TD methods, reﬁne an old idea
for reweighting updates, emphasizing some and de-emphasizing others. In this way they
restore the special properties that make on-policy learning stable with computationally
simple semi-gradient methods.
````

### PDF page 307 · book page 285 · b04

````text
The whole area of o↵-policy learning is relatively new and unsettled. Which methods
are best or even adequate is not yet clear. Are the complexities of the new methods
introduced at the end of this chapter really necessary? Which of them can be combined
e↵ectively with variance reduction methods? The potential for o↵-policy learning remains
tantalizing, the best way to achieve it still a mystery.
````

### PDF page 307 · book page 285 · b05

````text
Bibliographical and Historical Remarks
````

### PDF page 307 · book page 285 · b06

````text
11.1
The ﬁrst semi-gradient method was linear TD(λ) (Sutton, 1988). The name
“semi-gradient” is more recent (Sutton, 2015a). Semi-gradient o↵-policy TD(0)
````

### PDF page 307 · book page 285 · b07

````text
with general importance-sampling ratio may not have been explicitly stated until
Sutton, Mahmood, and White (2016), but the action-value forms were introduced
by Precup, Sutton, and Singh (2000), who also did eligibility trace forms of these
algorithms (see Chapter 12). Their continuing, undiscounted forms have not
been signiﬁcantly explored. The n-step forms given here are new.
````

### PDF page 307 · book page 285 · b08

````text
11.2
The earliest w-to-2w example was given by Tsitsiklis and Van Roy (1996), who
also introduced the speciﬁc counterexample in the box on page 263. Baird’s
counterexample is due to Baird (1995), though the version we present here is
slightly modiﬁed. Averaging methods for function approximation were developed
by Gordon (1995, 1996b). Other examples of instability with o↵-policy DP
methods and more complex methods of function approximation are given by
Boyan and Moore (1995). Bradtke (1993) gives an example in which Q-learning
using linear function approximation in a linear quadratic regulation problem
converges to a destabilizing policy.
````

### PDF page 307 · book page 285 · b09

````text
11.3
The deadly triad was ﬁrst identiﬁed by Sutton (1995b) and thoroughly analyzed
by Tsitsiklis and Van Roy (1997). The name “deadly triad” is due to Sutton
(2015a).
````

### PDF page 307 · book page 285 · b10

````text
11.4
This kind of linear analysis was pioneered by Tsitsiklis and Van Roy (1996; 1997),
including the dynamic programming operator. Diagrams like Figure 11.3 were
````

### PDF page 307 · book page 285 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=307|View original page]]

### PDF page 308 · book page 286 · b01

````text
286
Chapter 11: O↵-policy Methods with Approximation
````

### PDF page 308 · book page 286 · b02

````text
introduced by Lagoudakis and Parr (2003).
````

### PDF page 308 · book page 286 · b03

````text
What we have called the Bellman operator, and denoted B⇡, is more commonly
````

### PDF page 308 · book page 286 · b04

````text
denoted T ⇡and called a “dynamic programming operator,” while a generalized
form, denoted T (λ), is called the “TD(λ) operator” (Tsitsiklis and Van Roy, 1996,
1997).
````

### PDF page 308 · book page 286 · b05

````text
11.5
The BE was ﬁrst proposed as an objective function for dynamic programming by
Schweitzer and Seidmann (1985). Baird (1995, 1999) extended it to TD learning
based on stochastic gradient descent. In the literature, BE minimization is often
referred to as Bellman residual minimization.
````

### PDF page 308 · book page 286 · b06

````text
The earliest A-split example is due to Dayan (1992). The two forms given here
were introduced by Sutton et al. (2009a).
````

### PDF page 308 · book page 286 · b07

````text
11.6
The contents of this section are new to this text.
````

### PDF page 308 · book page 286 · b08

````text
11.7
Gradient-TD methods were introduced by Sutton, Szepesv´ari, and Maei (2009b).
The methods highlighted in this section were introduced by Sutton et al. (2009a)
and Mahmood et al. (2014).
A major extension to proximal TD methods
was developed by Mahadevan et al.
(2014).
The most sensitive empirical
investigations to date of Gradient-TD and related methods are given by Geist
and Scherrer (2014), Dann, Neumann, and Peters (2014), White (2015), and
Ghiassian, Patterson, White, Sutton, and White (2018). Recent developments in
the theory of Gradient-TD methods are presented by Yu (2017).
````

### PDF page 308 · book page 286 · b09

````text
11.8
Emphatic-TD methods were introduced by Sutton, Mahmood, and White (2016).
Full convergence proofs and other theory were later established by Yu (2015;
2016; Yu, Mahmood, and Sutton, 2017), Hallak, Tamar, and Mannor (2015), and
Hallak, Tamar, Munos, and Mannor (2016).
````

### PDF page 308 · book page 286 · visual evidence

Page inventory records 0 embedded image placements and 3 vector paths. [[AI Engineer - Attachments/RLbook2020.pdf#page=308|View original page]]
