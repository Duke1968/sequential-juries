# Which five voters can be informative?

**Theorem.** In every [canonical optimum](../opening/README.md) with exactly five informative positions the first five are the five strongest abilities, in some order. Thus no bottom-two voter occurs in the opening four of such a representative. Both final voters copy. The result also holds for any odd electorate with majority size $m\ge2$ and exactly $m+1$ informative positions followed only by copies, with “five” replaced by $m+1$.

**Stronger comparison.** Fix an ordered list of $m+1$ voters, keep all but one ability $h$ fixed, and consider only gains through vote $m+1$, stopping at majority $m$. Let $V(h)$ denote this expected advantage above chance and $D$ the unstopped advantage after observing the $m$ other voters in the same relative order. Then
$$
 \frac{V(h)-D}{h}\quad\text{is nondecreasing in }0<h<1 .
$$
In particular if $V(h)\ge D$ and the position of $h$ is informative, any increase in $h$ strictly improves $V$.

### Gain from one observation

Use the [posterior operators](../opening/README.md). Let $F(h)$ be the expected advantage after all $m+1$ observations **without stopping**, minus $D$. Conditional on a prior bias of magnitude $v$ before the varying position, orient the bias positively. The remaining unstopped payoff $f$ as a function of signed bias is even, convex and strictly increasing for nonnegative bias. The conditional increment is zero when $h\le v$. Otherwise the two signed posteriors $r,-s$ have probabilities $P,Q$ and mean $v$, with
$$
 r=\frac{h+v}{2+v(h-v)},\quad s=\frac{h-v}{2-v(h+v)},\quad
 P(r-v)=Q(s+v)=\frac{(h^2-v^2)(1-v^2)}{4h}.
$$
Hence the increment divided by $h$ is
$$
 \frac{1-v^2}{4}\left(1-\frac{v^2}{h^2}\right)
 \left[\frac{f(r)-f(v)}{r-v}-\frac{f(v)-f(-s)}{v+s}\right].
$$
Both $r$ and $s$ increase with $h$. By convexity the bracket is nonnegative and nondecreasing. Averaging over unchanged earlier histories proves $F(h)/h$ nondecreasing. Also $F(h)>0$ whenever the varying position is informative, since the chord spans both signs and $f$ cannot be affine there.

### The only stopping loss

Write $e$ for the ability at $m+1$. If $h$ is among the first $m$, let $W$ be the probability of unanimity after $m$ votes, $U$ its posterior magnitude, and $G(h)$ the cost of suppression. The last observation alone can be suppressed. Therefore
$$
 V(h)-D=F(h)-G(h),\qquad G(h)=W\frac{(e-U)_+^2}{4e}.
$$
Along the unanimous path let $W_i$ be the probability of unanimity and $U_i$ the magnitude after $i$ votes. We claim $W_mU_m/h$ is nonincreasing. If the variable position comes first then $W_1U_1/h=1/2$. Otherwise with $v=U_{i-1}$ at that position,
$$
 \frac{W_iU_i}{hW_{i-1}}
 =\begin{cases}
 v/h,&h\le v,\\
 (1+v/h)^2/4,&h>v.
 \end{cases}
$$
This is continuous and decreasing. The subsequent update for fixed ability $b$ multiplies the mass times magnitude by
$$
 \frac{W_jU_j}{W_{j-1}U_{j-1}}
 =\begin{cases}
 (b+u)^2/(4bu),&u<b,\\
 1,&u\ge b,
 \end{cases}
 \qquad u=U_{j-1}.
$$
This factor is nonincreasing in $u$. Every such $u$ is nondecreasing in $h$ because the confirmation magnitude increases in incoming bias and is nondecreasing in ability, joining continuously to copying. This proves the claim.

Now $G(h)/h=(W_m U_m/h)(e-U)_+^2/(4eU)$ is nonincreasing. If initially positive it strictly decreases for every increase in $h$. For a first voter the final magnitude $U$ strictly increases, and for any later voter the displayed ratio at its own position strictly decreases. Thus $(V-D)/h$ is nondecreasing. If $V(h)>D$, scaling already gives strict improvement. At equality with an informative position $F(h)>0$, so the strict decrease of $G(h)/h$ gives the same conclusion.

For the variable position $m+1$ there is no need for the loss calculation. The difference $V(h)-D$ is the sum over live histories of their probabilities times $(h-v)_+^2/(4h)$. Each summand divided by $h$ is nondecreasing, and a positive summand strictly increases with $h$.

### Application to optimal orders

In the canonical form under consideration the actual advantage equals $V(h)$, since all later votes convey no information. By playing the other $m$ voters first one can attain at least $D$, so $V(h)\ge D$ in every optimum. If any omitted voter were stronger than $h$, interchanging them would strictly improve the advantage through $m+1$. Later gains are nonnegative. This proves the theorem.

**Consequence for seven voters.** With ranks starting at zero, any proposed canonical optimum whose opening four include rank $0$ or $1$ must have at least six informative positions. A direct bound on all orders through five votes is obtained by comparing the 120 permutations of the strongest five. Indeed if $V(h)<D$, deleting $h$ and appending a stronger replacement gives at least $D$. Otherwise using the stronger replacement at the same position gives at least $V(h)$. Repeat until all five are the strongest. This last bound is on the truncated objective only, since later votes can add further gains.

[Checks](verify.py) are separate from the proof.

### A limit to extending the four-observation theorem

Even at $k=5$, sorting an arbitrary opening pair need not improve the objective. Take the first five abilities in the order
$$
 (8,9,304,153,154)/480
$$
followed by $(2,1)/10^{10}$. Both this order and its first-pair reversal have exactly five informative positions. The fifth vote would copy after four unanimous votes in either order. Yet
$$
 2.48\cdot10^{-9}<\rho(3264510)-\rho(2364510)<2.49\cdot10^{-9}.
$$
The [exact check](verify.py) verifies the strict gap by both the five-observation recursion and independent state likelihoods. This example concerns a local exchange, leaving global optimality open.

The obstruction appears near a copying threshold. After two split votes and confirmation by the third, the incoming magnitude lies below the fourth ability by less than $4\cdot10^{-7}$ in the increasing opening and by more than $6\cdot10^{-4}$ in the reversal. Thus the [four-observation opening comparison](../opening/four.md) can reverse once a fifth vote is added.

A second example isolates the effect of stopping. Let
$$
 x=1/125,\qquad y=9/1000,\qquad z=3/4,\qquad
 w=752460935507/2001764702602,\qquad e=3/5.
$$
Here $w=K(K(-x/2,y),z)$ is exactly the copying threshold on the indicated split path, where $K(v,b)=(b+v)/(2+v(b-v))$. Without stopping, reversing the first pair of $(x,y,z,w,e)$ improves the expected correctness of the posterior favorite by strictly between $2.54\cdot10^{-7}$ and $2.55\cdot10^{-7}$. Stopping at four votes for either side reverses that comparison. Both calculations are cross-checked by direct joint likelihoods in [the verifier](verify.py).
