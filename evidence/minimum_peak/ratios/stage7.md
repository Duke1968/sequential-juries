# Strongest seventh at nine voters, by adaptive interval comparison

**Theorem.** For $n=9$ and $B/M\le3/4$, every order with the strongest voter seventh loses strictly to some early order. Here $B$ and $M$ are the two highest abilities, $M>B$.

Use the [seventh-position theorem](seventh.md) up to $\beta=B/M=2/3$. The present calculation covers the remaining interval, with an overlap. Let $s=B^2$ and let $U$ be the larger of the two final strengths divided by $B$. All six voters before $M$ have strengths normalized by $B$. Write them in voting order as $P_1,P_2,A_1,A_2,A_3,A_4$. The final pair may be sorted decreasingly by the [last-pair comparison](../../n7/suffix/README.md). An early order puts $M$ by position five. Scores are $(2\rho-1)/M$. The goal is strict exclusion, including ties.

## Comparison on one cell

Condition on the first two votes and orient their last sign positively. Use $m=3$ for agreement and $m=4$ for a split. Write $G$ for the largest early score. Use the notation of (1) in the previous theorem. Specifically $d_j$ is the original probability of confirmation by $A_j$ after all preceding confirmations, $p=\prod_{j=1}^m d_j$, $q_j=(1-d_j)\prod_{i<j}d_i$, and $y$ is the final magnitude on this confirming path, in units of $B$. The checker computes all these conditional quantities using interval updates. It also records an upper bound on the magnitude $x_j$ just after first dissent at $A_j$.

Write $V_j(x)$ for the unstopped score of the list after $A_j$, starting at magnitude $x$ in $B$ units. By precisely the argument of (1), the conditional old score minus $G$ is at most
\[
 p(\beta y-G)+\sum_{j=1}^m q_j(V_j(x_j)-G)-q_1 R_m,\qquad R_3=0,\quad R_4=1/64.
\]
For $R_4$, the same endpoint test at $0,1/2,3/4,7/8,15/16$ gives at least $1/64$ even for $\beta=3/4$. Recall that this deduction is the gain of $M$ omitted on four negative votes after a split. The delayed stopping time keeps the quota on those votes and on the original all-confirming block. All other paths are extended to the end.

Two upper bounds are used on each excess $V_j(x_j)-G$.

1. By the even-convex [ballot lemma](../../peak_bound/first_dissent.md), $V_j(x_j)\le H_j=V_j(A_j/2)$, the unstopped fresh score starting with voter $A_j$ from zero. Completing this fresh list arbitrarily gives an early order. The loss from stopping at quota is zero for $j\ge3$. For $j=1,2$ compute upper bounds $R_1',R_2'$ on the expected loss by enumerating the pre-$M$ tree. Since $H_1\ge H_2$, replace the second bound by its minimum with the first.
2. Independently bound $V_j(x_j)$ from above by $F_j$. Start at the interval upper endpoint of $x_j$. Use the upper endpoint strength of each remaining pre-$M$ voter and replace both final voters by the upper bound on $U$. Use zero scale for all transitions. This is valid since at any active vote the two child magnitudes lie in $[(h-x)/2,(h+x)/2]$, have scale-independent mean $(h^2+x^2)/(2h)$, and zero scale gives exactly the endpoints. Apply convexity in magnitude to the continuation. The calculation uses the upper endpoint of $\beta$ when transferring to $M$ units, by monotonicity of the terminal unstopped list at fixed scale zero. Thus $F_j-G_{\rm lo}$ may be negative, which is important in nearly unanimous cases.

The first test takes $p$ times a lower bound on $G-\beta y$ and subtracts the worst weighted loss from the first method, including the $R_m$ deduction. For the second test take the smaller upper bound at each $j$ and subtract $R_m$ at $j=1$. Starting with the upper bound on $\beta y-G$, mix backwards at each $d_j$, maximizing over both endpoints. Strict negativity proves the desired comparison.

## A lower bound for the early score

Choose from the six pre-$M$ voters and the voter of strength $U$. Denote the six greatest normalized strengths among these seven by $1=h_0>h_1>\ldots>h_5$. Open with $h_3,h_2,h_1,h_0,M,h_4,h_5$. Any completion is allowed. First retain the payoff through $M$ and the gain of $h_4$ only when $M$ dissents. This last observation always occurs on that event.

It is valid to lower the first four strengths to their sorted lower endpoints for this partial payoff. To see this, fix the scale and express incoming bias $z\ge0$ in $M$ units before $M$. Let $c=\beta h_4\le3/4$, $t=M^2$, $W(v)=v+(c-v)_+^2/(2c)$, using $W(v)=v$ when $c=0$. Write $p$ and $v$ for the dissent probability and resulting magnitude at $M$. On $0\le z<1$ the partial payoff is
\[
 K(z)=(1+z)^2/4+pW(v),\quad
 p=(1-z)(2-tz(1+z))/4,\quad pv=(1-z)^2/4.
\]
This function is nondecreasing in $c$. Away from $v=c$,
\[
 K''(z)=\tfrac12+\tfrac12 W'(v)+p''(W(v)-vW'(v))+p W''(v)(v')^2\ge0 .
\]
Here $p''=3tz/2$ and the join is continuously differentiable. At zero,
\[
 K'(0+)=(1-W'(1/2))/2-(2+t)(W(1/2)-W'(1/2)/2)/4\ge0.
\]
For $c\le1/2$ this is zero. Otherwise use $(2+t)(c+1/2)\le4$. The derivative at $1-$ is at most one. Hence the even extension with value $|z|$ for $|z|\ge1$ is convex and the ballot lemma applies repeatedly.

For this reduced opening the mean square $m$ in $B$ units is bounded below by starting at zero and iterating
\[
 m\gets [h_i^2+3m-s m(h_i^2-m)]/4,\qquad i=3,2,1,0.
\]
This follows by dropping the subtracted denominator term in the second-moment identity of the earlier proof and applying Jensen. The map increases on the input range. The payoff through $M$ is at least $1/2+\beta^2 m/2$. To subtract $\beta y$, enlarge $y$ to $\max(y,\beta_{\rm hi}m)$ and use $\beta_{\rm hi}$ everywhere. Add the lower expected bonus from $h_4$ on dissent by $M$, propagating the first four ballots at the reduced strengths. For a separate lower bound $G_{\rm lo}$, use $\beta_{\rm lo}$ in the square term.

On boxes needing the second test, the checker adds gains omitted from the partial payoff. Use the **actual** sorted strength intervals, including upper endpoints. Enumerate the first four signs and the vote of $M$. If the latter yields quota add zero. Otherwise let $i$ be the count of $M$'s sign, now the favorite. Add the gain of $h_4$ if $M$ confirmed. Then charge the gain of $h_5$ after confirmation by $h_4$ if $i\le3$, or after reversal if $i\ge2$. These are exactly the cases where ballot seven is still live. Input upper bounds suffice for lower gains since $(h-x)_+^2/(2h)$ decreases with input. The calculation uses the universal lower bound $1/2$ on confirmation probability and the universal upper bound $h/2$ on the magnitude of a reversal.

## Two-vote tail

Use the two-vote bounds of the [sixth-position proof](sixth.md). After $M$ write $x$ for the magnitude in $B$ units, $i$ for the count of the new favorite and $k$ for the opposite count. A quota already reached leaves a loss bounded by
\[
 L(x)=U-x-\tfrac{3}{8}(U^2-x^2)/U,\qquad x<U,
\]
zero otherwise. Increase both abilities to $U$ and use zero scale to obtain this expression. When $\max(i,k)<4$ the loss vanishes. If the first tail voter has strength $h\le U$ and $x\ge h$, copying also gives zero loss. Otherwise,

* At $i=4$ confirmation is required to lose the last observation. Raise the second ability to $h$, giving bound
\[
 \pi_h(x)(h-f_h(x))^2/(2h)
 =\frac{(h-x)^2(h+x)(1+shx)^2}{8h^2(2+sx(h-x))}.
\]
It increases in $h$ since $(1-x/h)^2,h+x$ increase and the remaining ratio has derivative of sign $sx(3+sx(h-2x))\ge0$. Increase $h$ to $U$ and $s$ to its upper endpoint.
* At $k=4$ dissent is required. Its probability is at most $(h-x)/(2h)$ and its magnitude at least $(h-x)/2$. This gives $(h-x)(h+x)^2/(16h^2)$, increasing in $h$.

For each grid interval use the larger probability and smaller confirming magnitude in the first case, and upper bounds on both numerator factors in the second. Form running maxima over larger inputs.

For a pre-$M$ magnitude $w$, the confirming magnitude, dissenting magnitude and confirmation probability are
\[
 C=\frac{1+\beta w}{2\beta+s w(1-\beta w)},\quad
 D=\frac{1-\beta w}{2\beta-s w(1+\beta w)},\quad
 P=\frac{(1+\beta w)(2+s w(1/\beta-w))}{4}.
\]
Enclose them by monotonicity. The magnitudes decrease in $\beta$, $C$ increases in $w$ and decreases in $s$, and $D$ has the opposite signs. $P$ increases in all three parameters on $s\le\beta^2$. Vary the input first at the physical parameters, then $\beta$, then $s$, so a rectangular enclosure crossing $s=\beta^2$ is harmless. For confirmation multiply the upper probability by the corresponding tail bound. For dissent, with $T$ denoting its tail bound, take the smaller of
\[
 \frac{1-\beta w}{2}T(D),\quad
 \beta\left(1-\frac{s w(1/\beta+w)}2\right)^2
 \sup_{x\ge D}xT(x).
\]
These follow from the exact identity for $1-P$ using the factor $D$ in place of the supremum. Multiply the sum by $\beta$ to get score units. The checker uses a 512-cell magnitude grid and overlapping power-of-two ranges for maxima over input intervals.

## Certificate

Run [stage7.cpp](stage7.cpp) with C++20, optimization and signed overflow traps, for example

~~~sh
c++ -std=c++20 -O3 -ftrapv stage7.cpp -o stage7
./stage7
~~~

The main run uses $2^{19}$ ticks and signed 64-bit arithmetic. The standalone [identity check](audit7.py) requires SymPy. A second run doubling both the tick denominator and the tail resolution with undefined-behavior sanitization is a cross-check of the same algorithm.

The [primary traversal](stage7.log) accepted 410 charts and visited 37,176,764 boxes in their successful traversals. For the [higher-resolution check](stage7_dense.log) change the two exponents defining $S,L$ from $19,9$ to $20,10$ and add `-fsanitize=undefined -fno-sanitize-recover=all`. That traversal visited 38,093,408 boxes. The [symbolic checks](audit7.log) supplement both runs.

The closed initial charts cover $\beta\in[666/1000,750/1000]$, $s\in[0,600/1000]$ and $U\in[0,1]$. Skip charts strictly above $s=\beta^2$. For each remaining chart bisect boxes for the six pre-$M$ voters, initially $[0,1]^6$. At least one of these six and $U$ equals one. If only one coordinate can equal one, fix it there. A split first pair need not be considered when copying by the second is certain. Zero endpoints are enclosures of strictly positive inputs. The copy cases guard divisions at zero. The candidate using reduced strengths also extends continuously in value to zero strengths.

All subdivisions retain their common endpoints. If a box cannot be resolved within a visit or depth limit, restart on both children of a subdivided outer chart. An unresolved final chart terminates with failure. Accepted chart counts and visit totals refer only to successful subtrees. Both possible first-pair tallies are certified separately.

