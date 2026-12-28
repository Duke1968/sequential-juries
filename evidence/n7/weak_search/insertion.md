# When a weak voter must open

Write $a_1<\cdots<a_7$ for the physical abilities, $e=a_3$, and $\eta=(a_1+a_2+a_3)/4$. Let $B(T)$ denote expected half absolute posterior bias after observing the four strongest voters in order $T$, ignoring stopping. The [small-tail theorem](../four_rotation/tails.md) addresses the case in which the last member of $T$ would be informative after three unanimous votes. Here we handle the opposite strict inequality.

**Theorem.** Let $T=(x,y,z,b)$ uniquely maximize $B$ and let $\delta$ be its gap over the best of the other 23 orders. The [rotation theorem](../four_rotation/README.md) gives $x<y<z$. Use
$$
 K(v,h)=\frac{h+v}{2+v(h-v)},\qquad
 P(v,h)=\frac{(h+v)[2+v(h-v)]}{4h}.
$$
Set $q=K(x/2,y)$, $U=K(q,z)$ and assume $b<U$. In the unstopped tree for $T$ starting at zero bias, let $\gamma$ be the minimum over all positive-probability votes of

* the absolute posterior bias immediately after the vote,
* the distance $|h-|v||$ from the incoming magnitude to that voter's ability.

Put $L=(1-z^2)^{-2}$. If
$$
 2L^4 e<\gamma,\qquad
 \eta<\min\left\{\delta,\frac{(z-q-e)_+^2}{32z}\right\}, \tag{1}
$$
then **exactly two orders are optimal**, namely $(a_3,T,a_1,a_2)$ and $(a_3,T,a_2,a_1)$. In zero-based ranks the possibilities are $2356401,2356410$ for $T=3564$ and $2456301,2456310$ for $T=4563$.

Together with the previous small-tail theorem this determines the full maximizing set for every fixed top quadruple with unique $B$ maximizer and no exact copying threshold in that maximizer's tree, once the three smallest abilities are sufficiently small. No relative separation among those three is required.

## An insertion lemma for four observations

For any $0<x<y<z<1$ and
$$
 0<b\le t=K(-K(-x/2,y),z),
$$
one has
$$
 B(b,x,y,z)>B(x,y,z,b). \tag{2}
$$
Compare the gains over just observing $x,y,z$. By the [one-step moment formula](../moment/README.md), for squared ability $A\le y^2$ the expected new squared bias $h_A(s)$ is convex in the incoming square and has slope at least $\beta=(3-y^2)/4$, including across copying. Inserting $b$ first increases the expected square before $z$ by at least
$$
 h_{y^2}(h_{x^2}(b^2/4))-h_{y^2}(x^2/4)\ \ge\ \beta^2 b^2/4
$$
by Jensen's inequality. Since $b<z$, voter $z$ is always informative in both comparisons. Thus the gain from inserting $b$ first is at least $\beta^2 b^2/(16z)$.

If $b$ is last, it can gain only after agreement by $x,y$ and dissent by $z$. Indeed the minimum magnitude following a split by $x,y$ is $t$. On the exceptional path let $D=2-q(z+q)$ and $r=K(-q,z)$. Then
$$
 P(-q,z)\frac{(b-r)_+^2}{4b}
 =\frac{b^2D^2}{16z}\frac rb(1-r/b)_+^2\le\frac{b^2D^2}{108z}.
$$
Since $q\ge y/2$ and $P(x/2,y)\le 3(1+y^2/8)/4$, the gain is at most
$$
 \frac{b^2}{z}\frac{(1+y^2/8)(2-3y^2/4)^2}{144}.
$$
Writing $s=y^2$, the lower coefficient for first position minus this upper coefficient for last position is
$$
 \frac{136-112s+48s^2-9s^3}{18432}>0.
$$
This proves (2). In particular the maximizing tuple in the theorem has $b>t$.

## Proof of the theorem

**Possible tuples.** The inequality $b<U<z$ places the strongest voter third. Add a fifth voter strictly weaker than the four, so small as to copy at all positive-mass four-vote histories in every permutation of the four. Such a choice exists since there are finitely many histories and a positive-mass vote always leaves positive magnitude. For the order $T$ followed by this voter the five-voter majority value is $1/2+B(T)$. An early decision after three votes suppresses only a copying fourth vote, since $b<U$. By the [five-voter theorem](../../abbreviated/README.md), one of the two five-voter candidates is at least as good. Each candidate's value is at most $1/2$ plus the benchmark of its first four observations. By uniqueness of $T$ this forces $T=3564$ or $4563$ in seven-voter ranks. This appeal to the five-voter result only identifies the two possible names of $T$. The order and tie conclusions can instead use all 24 four-observation evaluations directly.

**Stability.** For $|v|<h\le z$ one has
$$
 0<K_v(v,h)=\frac{2-h^2+2hv+v^2}{[2+v(h-v)]^2}\le L.
$$
This follows by bounding the numerator between $2-2h^2$ and four and the denominator below by $4(1-z^2)^2$. Copying has slope one. Starting the tree at any signed bias of magnitude at most $e$ preserves all informative and copying decisions, including the sign of any copy. Indeed, inductively the perturbation after $j$ steps is at most $L^j e<\gamma$. Thus each bias after a strong voter has magnitude exceeding $e$ when the initial perturbation is at most $e/2$, since $\gamma-L^4 e/2>3L^4e/2\ge e$. Consequently any weak votes interspersed after the first strong vote copy and convey no information in this case.

**A feasible lower bound.** Let $F(v)$ be the expected half absolute final bias from observing $T$ at signed prior bias $v$. It is even and strictly increasing in $|v|$ by the [observation lemma](../opening/README.md). Placing $a_3$ first and then $T$ gives exactly
$$
 1/2+F(e/2)>1/2+B(T).
$$
Indeed all later weak votes copy. If the first four votes settle the verdict, the strong triple was unanimous and $b$ would copy by stability.

**Excluding other strong subsequences and multiple weak votes.** By the [deletion bound](../four_rotation/tails.md), the unrestricted value above chance for any order whose four strong voters occur in order $S$ is at most $B(S)+\eta$. This excludes $S\ne T$ by (1). If at least two weak voters precede $z$, the first four votes are unanimous with probability at least $1/8$, settling the result before $z$. The magnitude just before $z$ in the unrestricted process is at most $q+e$ on every history. A block of weak voters changes the upper bound $v$ to at most $\max(v,e)$, and each of $x,y$ acts by a nondecreasing 1-Lipschitz upper map on nonnegative magnitudes, as proved in the deletion bound. The resulting loss from suppressing $z$ alone is at least $(z-q-e)_+^2/(32z)>\eta$.

**Equality.** At most one weak voter precedes $z$. The prior before $x$ is now either zero or of magnitude half the opening weak ability. All weak observations after $x$ copy by stability, so the unrestricted value is at most $1/2+F(e/2)$ with equality only if $a_3$ is first. The order must therefore begin $(a_3,x,y,z)$. If either remaining weak voter precedes $b$, consider first-four votes $++-+$. This event has positive probability. The magnitude entering the next vote would be $t$ from the strong votes alone at zero prior, hence is still below $b$ by (2) and stability. The weak voter copies the favorite, giving it four votes and losing a strictly positive gain from observing $b$. Thus $b$ must be fifth. Both orders of the last two voters tie.

## Examples

In each row take any $0<a_1<a_2<a_3\le 3\cdot10^{-10}$. The last three columns are strict lower bounds in units of $10^{-10}$.

| $T$ | $(a_4,a_5,a_6,a_7)$ | $\delta$ | $(z-q-e)_+^2/(32z)$ | $\gamma/L^4$ |
|---|---|---:|---:|---:|
| $3564$ | $(72,75,76,100)/1232$ | 7351 | 4916642 | 22507190 |
| $4563$ | $(82,86,94,104)/1267$ | 59111 | 2996677 | 31114727 |

[Exact checks](verify.py) establish these numerical bounds by direct evaluation of all 24 strong orders, test (2) on 495 rational inputs and verify the full maximizing sets among 5,040 permutations at $(a_1,a_2,a_3)=(1,2,3)/10^{10}$.
