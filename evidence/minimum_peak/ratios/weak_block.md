# A uniform exclusion from the lower half of the abilities

**Theorem.** For $n=2k+1$ with $k\ge4$, every optimal order places the strongest voter by position $k+1$ if
$$
a_k\le \frac{9}{2^{n+3}} a_n .
$$
For nine voters it suffices that $a_4/a_9\le9/4096$, with **no restriction** on the intervening four abilities. A profile-dependent version below is often stronger.

Normalize by $M=a_n$ and set $b_0=1$, $b_i=a_{n-i}/M$ in decreasing order. Fix $0\le d\le k$ and take $b_{d+1}\le w\le b_d/2$. Call the top $d+1$ voters leaders. The remaining abilities are at most $w$. Put
$$
\gamma_d=\prod_{j=1}^d(1-2^{-j}),\qquad
z=2^{-d}w+\sum_{i=1}^d 2^{-i}b_i,
$$
$$
P=\frac w4+\frac{w^2}4\left(\frac1{b_d}+\sum_{i=0}^d\frac1{b_i}\right),
\qquad D=\frac{\gamma_d(1-w)(1-z)}{2^{k+1}} .
$$
**Test.** The conclusion holds whenever $P<D$. This test also applies for $1\le k<4$.

## Upper bound on the value of all weak votes

Take any late order. Evaluate its expected terminal magnitude in units of $M$, first ignoring majority stopping. Let $V$ be the corresponding unstopped value from just its leaders, preserving their order. Putting those leaders first is early and yields at least $V$ since there are at most $k+1$ of them. We show that ignoring stopping in the original order gives at most $V+P$.

Every fixed unstopped continuation has an even convex value function of the signed posterior by the [ballot lemma](../../peak_bound/first_dissent.md). It is 1-Lipschitz since it equals absolute value beyond all the abilities. The lemma applies in normalized units upon dividing inputs, abilities and payoffs by $M$, extending by absolute value outside the physically reachable interval. At absolute input $x$, any block of weak votes leaves magnitude at most $\max(x,w)$. Replacing the block by the map $x\mapsto\max(x,w)$ in a continuation is therefore an upper bound. The new function remains even, convex and 1-Lipschitz.

Remove these replacement maps after leaders one at a time. At ability $a\ge2w$ with input $x<a$, confirmation leaves magnitude at least $a/2$. Dissent has probability at most $u/a$ with $u=(a-x)/2$ and leaves magnitude at least $u$. Thus each removed map costs at most $u(w-u)_+/a\le w^2/(4a)$ by the Lipschitz property. At $x\ge a$ the cost is zero. These bounds hold conditionally regardless of earlier maps.

For the initial block compare input $w$ to zero before the first leader $a$. At zero the outgoing magnitude is $a/2$. At $w$ the dissenting magnitude is at most $a/2$. Confirmation has probability $(a+w)L/(4a)$ and gives magnitude $(a+w)/L$ where $L=2+M^2w(a-w)\ge2$. The increase in continuation is at most
$$
\frac{a+w}{4a}\left(a+w-\frac{aL}2\right)
\le \frac w4+\frac{w^2}{4b_d}.
$$
Adding the costs proves the claimed upper bound.

## Lower bound on the value lost at stopping

Suppose the first $k+1$ votes agree. They stop the decision before the strongest voter. Write $x$ for their posterior magnitude and $p$ for the probability of this event, allowing either unanimous sign. The magnitude is deterministic by reflection. If all votes are instead observed, the conditional gain is at least $(1-x)^2/2$. Indeed at any signed posterior $v$ immediately before the strongest voter, the conditional expected magnitude after that vote is $(1+v^2)/2$. Jensen and the posterior martingale bound its expectation from below by $(1+x^2)/2$. Remaining observations cannot decrease expected magnitude. On the complementary event the conditional gain is nonnegative by optional sampling since the event is known at the original stop.

We have $x\le z$. Start at the upper magnitude bound $w$, so all weak votes can be omitted in computing an upper bound. Each leader other than the strongest maps any bound $v$ to at most $f_a(v)=\max(v,(v+a)/2)$. For $a\le b$, $f_b(f_a(v))\ge f_a(f_b(v))$ by taking the maxima of the four affine options. Insert all missing leaders except the strongest and put them in increasing order. Their final magnitude bound is $z$.

Each confirmation has probability at least $1/2$ and at least its output magnitude. Indeed the active probability divided by the output is $[2+M^2v(a-v)]^2/(4a)\ge1$ at input magnitude $v$. Copying is immediate. Each input is at least twice its output minus one. Thus for $\delta=1-x$,
$$p\ge q(\delta)=\prod_{r=0}^{k-1}\max(1/2,1-2^r\delta).$$
For $\delta\in[2^{-d},1]$ the product $\delta q(\delta)$ is log-concave on each interval between consecutive dyadic breakpoints. At $2^{-j}$ it equals $2^{-k}\gamma_j$, so throughout this range it is at least $2^{-k}\gamma_d$. For $(1-w)2^{-d}\le\delta<2^{-d}$ use monotonicity of $q$ to obtain $\delta q(\delta)\ge2^{-k}(1-w)\gamma_d$. Since $\delta\ge1-z\ge(1-w)2^{-d}$, the loss is at least $p\delta^2/2\ge D$. Thus the late score is at most $V+P-D$, proving the test.

## Uniform corollary

Take $h=(9/8)2^{-(2k+1)}$ with $b_{k+1}=a_k/M\le h$. Choose the first $j=0,\ldots,k$ with $b_{k-j}\ge2^{j+1}h$. Such a $j$ exists by $b_0=1$. Put $d=k-j$, $w=2^jh=(9/8)2^{-k-d-1}$. Minimality of $j$ gives $b_{d+1}\le w$, and $2w\le b_d$.

On the simplex $1\ge b_1\ge\cdots\ge b_d\ge2w$, $D-P$ is concave because $D$ is affine and $P$ is convex. It suffices to check the vertices with the $e$ smallest coordinates equal to $2w$ and the rest equal to one. At such a vertex
$$
D/w=(8/9)\gamma_d(1-w)[1-w+(2^e-1)(1-2w)] .
$$
Let $(g,u,r)$ be a lower bound on $\gamma_d$ and upper bounds on $w,(d+2)w$, respectively.

| Range | $g$ | $u$ | $r$ |
|---|---:|---:|---:|
| $d\le3$ | $21/64$ | $9/256$ | $9/128$ |
| $d\ge4$ | $4725/16384$ | $9/4096$ | $27/2048$ |

These follow from $k\ge4$, monotonicity of $(d+2)2^{-d}$, and $\gamma_d\ge\gamma_4(1-\sum_{i\ge5}2^{-i})=4725/16384$ for the second row. In either row direct rational substitution gives
$$
(8/9)g(1-u)^2>(1+r)/4,\qquad
(16/9)g(1-u)(1-2u)>(2+r)/4 .
$$
For $e=0$, $P/w=[1+(d+2)w]/4$, so the first inequality proves the test. For $e\ge1$,
$$
D/w\ge(8/9)g(1-u)(1-2u)2^e,\quad
P/w=\frac14+\frac{e+1}8+\frac{(d-e+1)w}4\le\frac14+\frac{e+1}8+\frac r4.
$$
The second inequality suffices at $e=1$. The lower bound doubles at every step while the upper bound increases by $1/8$. Thus strictness holds at all vertices, including the singleton case $d=0$.
