# Moving the strongest voter from second to third

**Theorem.** Use the [five-vote objective](README.md) and normalize by the strongest ability $M$, with $t=M^2$. Suppose $0<x,z,w,e<1$ and $z\ge U=K_t(x/2,1)$. Then
$$
 (\min(x,z),\max(x,z),1,w,e)
 \quad\text{strictly beats}\quad (x,1,z,w,e).
$$
Here $K_t(v,b)=(b+v)/(2+tv(b-v))$ on active ballots and $P_t(v,b)=(b+v)(2+tv(b-v))/(4b)$. In particular $1/2\le z<1$.

## Reduce the comparison to three ballots

Let $G=T_wT_e f_0$, $f_0(v)=|v|/2$, be the expected advantage in normalized units given magnitude $v$ and two more observations without stopping. It is increasing and convex. The [two-vote slope lemma](../five_slope/README.md) supplies a uniform bound on $\phi(v)=G'(v)/v$,
$$
 0<\phi(y)\le\kappa\,\phi(s), \qquad
 \kappa=\frac{16}{12-4t+t^2},\qquad 0<s<y .
$$
It applies to one-sided slopes as well. This extra restriction matters since [convexity alone fails](README.md#certificate-and-limitations).

Reflect the first vote to plus. Let $A_i,p_i$ and $B_i,q_i$ denote the old and new posterior magnitudes and their probabilities after three votes, in path order
$$
 ++-,\quad +-+,\quad +--,\quad +++ .
$$
In each list the first two are third-ballot dissents, the last two confirmations. The support is increasing in this order by monotonicity of the updates. Both lists are active through three, allowing the continuous zero-mass convention at $z=U$. The [verifier](transport.cpp) checks $B_3\ge A_3$ and $q_3\le p_3$ using indices from zero. Since $A_3\ge1/2$, the [unanimity deduction](README.md#second-position) cannot increase. Thus strict improvement of the unstopped value suffices.

## A signed measure for the difference

For endpoints $l,r$, let $D[l,r]$ be the uniform probability measure between them, symmetric in the endpoints and a unit atom if they coincide. Write $\delta=1-z$ and $\dot p_i=(q_i-p_i)/\delta$. The new minus old expectation of $G$, divided by $\delta$, equals $\int G'\,d\mu$ with
$$
\begin{aligned}
 \mu={}&\sum_{i=0}^3 q_i\frac{B_i-A_i}{\delta}D[A_i,B_i]\\
       &-\sum_{i=0}^2 (A_{i+1}-A_i)
                  \left(\sum_{j=0}^{i}\dot p_j\right)D[A_i,A_{i+1}].
\end{aligned}
$$
Add and subtract $\sum_i q_iG(A_i)$, then sum the changes in probabilities by parts. At any atom used for a bound choose the right derivative, consistently.

**Cancellation.** Sweep the support from right to left. Match any available positive mass to an equal mass at smaller inputs with negative sign, starting at the right end of each negative interval. Such pairs have nonnegative contribution since $G'$ increases. Every unpaid negative lies to the right of every surviving positive, since an unpaid negative exhausts all positives then available. For their unsigned first moments $J_-,J_+$ it suffices to check
$$
 J_+>\kappa J_- .
$$
Indeed each positive location $s>0$ has $\phi(s)$ at least $1/\kappa$ times every later negative slope ratio. The strict moment inequality gives strict gain. An atom at zero can be ignored on the positive side. A residual negative atom at zero cannot coexist with a positive first moment.

## Certificate

The independent [joint-mass tests](endpoints.py) cover 384 strict comparisons both with and without stopping, including 96 equalities at $z=U$. The proof below uses the full closed parameter boxes.

Use closed boxes $(u,z,t)\in[0,1]\times[1/2,1]\times[0,1]$ in two charts. The divided differences of the first two abilities are
$$
\begin{array}{c|c|c}
 x & \dot x & \dot b_2\\ \hline
 uz &0&-1\\
 z+(1-z)u &-u&u-1
\end{array}
$$
and the third difference is one. Discard a box only if the monotone lower endpoint of $U$ exceeds its upper $z$. Use algebraic secants throughout to include the limit $z=1$. For one oriented vote with old $(v,b)$ and new $(v',b')$, write $D(v,b)=2+tv(b-v)$. Direct subtraction gives
$$
 \dot K=\frac{(1-Ktv')\dot b+(1-Kt(b-v-v'))\dot v}{D(v',b')},
$$
$$
 4b\dot P=[2+t(b^2-v^2-vv'-v'^2)]\dot v+
 v'\left[tb-\frac{2-tv'^2}{b'}\right]\dot b .
$$
Here $K=K_t(v,b)$. Multiply probabilities with $\dot{(pq)}=\dot p q+p'\dot q$. Compute the cumulative probability changes from either end, using $\sum_i\dot p_i=0$.

Use lower signed masses. Move both endpoints of positive averages to their lower bounds and both endpoints of negative averages to their upper bounds. Discard a positive contribution from a gap correction if its cumulative coefficient is known negative. All these operations lower the integral. The fixed-point unit is $1/S=2^{-26}$. Very short segments collapse to the adverse endpoint. Partition at all remaining endpoints and round each signed density down. Store masses in units of $1/S^2$. On partial cancellation of a positive segment round its unused lower endpoint down. For a partially unpaid negative segment round its unpaid upper endpoint up. The code compares twice the resulting moments using 128-bit products and an upper rounding of $\kappa$.

Run `sh n7/five_positions/run.sh`. The two charts respectively visit 416,175 and 545,199 boxes at maximum depths 35 and 34. This gives 480,688 accepted or geometrically excluded leaves. The proof is computer-assisted. The [slope lemma](../five_slope/README.md) is analytical. Independent review checked the secants, signs, sweep invariant, rounding and stack capacity.
