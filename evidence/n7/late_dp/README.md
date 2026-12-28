# Excluding late positions by backward induction

**Theorem.** Every fixed order with the strongest voter sixth or seventh loses strictly to ADO through ballot four if $C=a_7/a_6\ge7/5$. The same holds for fifth if $C\ge3/2$. This proof uses an [integer verifier](verify.cpp). An independent [hand proof](../late_five/README.md) covers all three positions at $C\ge8/5$.

The [last-pair theorem](../suffix/README.md) moves the strongest voter from seventh to sixth without loss. It also permits sorting the pair after the strongest voter acts fifth. We bound the resulting fifth- and sixth-place orders by allowing the earlier voters to depend on observed ballots.

## 1. Score and transitions

Use units of $p=a_6$, put $t=p^2$, $x=a_5/p$, $y=a_4/p$, and write
$$
 W=4C[(\rho-1/2)/p-C/4],\qquad \beta=(3-t+t^2/4)/4 .
$$
The score of ADO through four is the expected squared magnitude after $y,x,1$. It is at least
$$
 L=(1+\beta x^2+\beta^2 y^2)/4
$$
by the [moment slope](../moment/README.md), since these three observations are always informative with squared abilities at most one. The remaining ballots have nonnegative expected gains.

At each history before the strongest voter let $U$ be the conditional score in the same normalization **less** the squared bias magnitude $v^2$. On a majority the public favorite wins with conditional correctness $1/2+pv/2$, so $U=-(C-v)^2$. On a live history immediately before $C$, conditional correctness through that ballot is $1/2+p(C+v^2/C)/4$. Thus $U$ now consists solely of scaled gains from the remaining voters.

Track $j$ ballots and the vote margin $h$ for the current public favorite. Confirmation sends $h$ to $1+h$, dissent to $1-h$ since the favorite changes. A voter $w\le v$ copies. For $w>v$ let
$$
 D_\pm=2\pm tv(w\mp v),\qquad k_\pm=(w\pm v)/D_\pm,\qquad q=(w-v)D_-/(4w).
$$
These are the [posterior updates](../regimes/separated.md) and dissent probability. For earlier voters the conditional expectation identity gives
$$
 U=I+(1-q)U_++qU_-,\quad
 I=\frac{(w^2-v^2)(1-tv^2)^2}{4(1-tv^2)-t^2v^2(w^2-v^2)}
 \le\frac{(w^2-v^2)(4-3tv^2)}{16}.
$$
Here $I$ is the increase in expected squared magnitude. Set $z=tv^2,B=tw^2$. Clearing denominators in the inequality leaves $z[4(1-B)+3z(B-z)]\ge0$. The first ballot leaves magnitude $w/2$, margin one and increment $w^2/4$. At the root $U=W$.

## 2. One vote after the strongest

Use §1 at $w=C$ and put $d=C\pm v$, $D=D_\pm$, $k=d/D$. The scaled probability of this sign is $4CP=dD=kD^2$. At a live 3–2 tally only a vote against the leader keeps voting open. For $h=1$ this is dissent, for $h=-1$ confirmation. Enlarge the final ability to one. Since its conditional gain is at most $(1-k)_+^2/4$,
$$
 U\le d(D-d)_+^2/(4D).
$$

* For dissent, bound $D$ above and $d$ below using $C\ge7/5$. The expression increases with $D$ and decreases in $d\ge D/3$. If the lower endpoint is below $D/3$, use the peak $D^2/27$.
* For confirmation the bound decreases with $C$ wherever positive. The derivative has the sign of $1-3k+tvk(1+k)$. Since $C/2\le k\le1$ there and $t\le33/64$, this is negative. The inactive region stays inactive since $d-D$ increases. Replace $C$ by the slightly smaller dyadic $\lfloor 2^{20}(7/5)\rfloor/2^{20}$, for which the same inequalities hold. Then decrease $d$ and increase $D$ over the cell. The resulting ratio exceeds $1/3$ since $d\ge1.39$ and $D\le2+(33/64)(7/5)$.

## 3. Two votes after the strongest

At 2–2 both signs remain live. At 3–1 keep only the sign with $\pm h<0$. Write $b$ for the larger remaining ability, $z=k/b$ and $T$ for an upper bound on $t$, with $T\le1/2$. There is no gain for $z\ge1$.

At a previous tie the new favorite leads 3–2. By the [two-vote bound](../late/README.md#what-can-be-gained-after-the-strongest-voter) the gain is at most $b(1-z)(3-z)^2/32$. At a previous 3–1 the new favorite trails 2–3. Increase the last ability to $b$. Its gain occurs only following another vote for that favorite. The exact two-vote gain then equals
$$
 \frac{b(1-z)^2}4+
 \frac{b(1+z)(1-z)^2(1+tb^2z)^2}{16[2+tb^2z(1-z)]}.
$$
Multiply by $kD^2$. Each live sign contributes at most $b^2D^2/32$ times the appropriate function
$$
 F_0(z)=z(1-z)(3-z)^2,\qquad
 F_2(z)=z(1-z)^2 A(z),\qquad A(z)=8+(1+z)(1+Tz)^2.
$$
Given a lower bound $l$ on $z$, use zero for $l\ge1$. Otherwise use the following bounds.

* Use $F_0(l)$ for $l>.41$ and $13/8$ elsewhere. Its derivative is $(3-z)(3-9z+4z^2)$. The interior maximizer lies in $(.40692,.40694)$, and $.40694(1-.40692)(3-.40692)^2<13/8$.
* Use $F_2(l)$ for $l\ge2/5$ and $4A(2/5)/27$ otherwise. Above $2/5$ the logarithmic derivative of $z(1-z)^2$ is at most $-5/6$, while $A'/A\le(1+T)(1+5T)/8<5/6$.

For confirmation use $D\le9/4$ since $tC^2<1$, and for dissent use the upper endpoint at $C=3/2$. Both magnitudes increase in $C$ and may be bounded below at $3/2$. Move the prior endpoint at the true $C,t$, then reduce $C$, then take the scale endpoint. This keeps the prior monotonicity step within $tC^2\le1$. Use an upper cap on $b$ in both the prefactor and the denominator of $l$.

## 4. Coverage of the finite proof

Run **sh n7/late_dp/run.sh** from the project root. All divisions round outwards in units of $2^{-20}$ with signed overflow traps.

1. Enclose $(t,x,y)$ by a box with upper endpoints $(T,H,Q)$. Start at $[0,4/9]\times[0,1]^2$ rounded outwards for fifth, or $[0,33/64]\times[0,1]^2$ for sixth. Tighten the endpoints using $y\le x$. Use the lower endpoints of $x,y$ and the upper endpoint of $t$ in $L$.
2. Allow unlimited uses of abilities at most $Q$, plus two exceptional voters capped at $H$ and one. The mask starts at 3. Bit 1 represents $H$, bit 2 represents one. Greedily use the smallest adequate cap. This preserves feasibility since a larger unused cap can replace a smaller one. A copy consumes no cap in the relaxation.
3. At depth $r$ divide the unit interval into $n=32\cdot 2^{\min(4,\max(0,\lfloor r/3\rfloor-1))}$ cells. A positive ability uses a cell $(w,W]$. Charge a cap only if the **lower** endpoint is at least the smaller cap being exceeded. Thus cells crossing a cap are relaxed downwards for charging. Every actual sequence and the caps needed to bound its unplayed suffix remain covered. Bias cells are closed. For the first ballot ability cell $k$ (zero based), the new magnitude belongs to bias cell $\lfloor k/2\rfloor$.
4. State $(j,h,m,i)$ bounds all continuations on bias cell $i$ with mask $m$. Reachable margins have parity $j$, at least one vote for the favorite after a ballot, at most three opposing votes and at most four for the favorite. If $j+h=8$, use the right bias endpoint for the early loss. Otherwise use §2 or §3 at the last prefix step. Earlier, maximize over copying and all ability cells possibly exceeding the bias. The [monotone updates](../third/README.md) bound confirmation magnitude by moving the prior and ability together and scale oppositely. Dissent magnitude increases with ability and scale and decreases with prior. Dissent probability increases with ability and decreases with prior and scale. Extend these formulas at copying by $(k_+,k_-,q)=(v,0,0)$. Bound each child by the largest entry over all cells from the rounded lower to upper child indices. At a shared endpoint either covering cell suffices. Mix at the probability endpoint favoring the larger child and add the upper increment from §1.
5. Accept a box only if the root upper bound is strictly below the lower $L$. Otherwise bisect the largest width, counting the scale width twice. Recurse on both closed halves. Unresolved boxes trigger an error.

| Strongest position | Boxes visited | Accepted boxes | Minimum certified gap in $W$ |
|---|---:|---:|---:|
| Fifth | 353 | 177 | $95/2^{20}$ |
| Sixth | 639 | 320 | $9/2^{20}$ |

[Separate rational diagnostics](../positions/check.py) test 179,280 late-order comparisons on 83 profiles and recompute 207 leading late rivals by direct integration of signal tails. They compare the regional selector and the rank search with exhaustive scans at two precisions. These tests do not enter the certificate.
