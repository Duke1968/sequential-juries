# Excluding third place down to a strongest-voter ratio of \(13/8\)

**Theorem.** Let \(p=a_6\), \(C=a_7/p\). If \(C\ge13/8\), no optimal order places the strongest voter third. Consequently the [other position exclusions](../positions/README.md) force that voter to act fourth, including in every tie.

Use units of \(p\), \(t=p^2<1/C^2\). Suppose the order starts \(x,y,C\), with remaining abilities \(b>h>j>l\). Then \(\max(x,y,b)=1\). Some fixed order in the following list strictly improves it.

* \(S=(\operatorname{sort}_{\uparrow}(x,y,b),C,h,j,l)\).
* \(3456210\) in zero-based ranks.
* \(2456310\) in zero-based ranks.

The [previous comparison](../third_below/README.md) suffices for \(C\ge7/4\). We treat \(13/8\le C\le7/4\) by integer intervals. The new proof uses a chord bound at posteriors below \(1/2\), accounts for stopping at both votes five and six and counts gains on both signs of the fourth ballot in the comparison orders. The sharp universal cutoff remains open.

## 1. Normalization and moment estimates

At signed input \(v\) to a vote of ability \(d\) use
\[
 D(v,d)=2+tv(d-v),\qquad P(v,d)=(d+v)D(v,d)/(4d),\qquad
 K(v,d)=(d+v)/D(v,d).
\]
At magnitude \(v\ge d\), replace the two signs by \(P(v,d)=1,K(v,d)=v\) and \(P(-v,d)=K(-v,d)=0\). At equality the unused sign has zero mass. With \(g(d,v)=(d-v)_+^2/(4d)\), the [gain identity](../opening/README.md) gives
\[
 4C[(\rho-1/2)/p-C/4]=M+R .
\]
Here \(M\) is the expected squared magnitude before \(C\). The remaining term \(R\) sums gains \(g\) after \(C\) weighted by \(4C\) times live reach probability. The strongest voter always learns in these orders.

Set \(\beta=(3-t)/4\). The [one-step moment](../moment/README.md) \(H_B(z)\) at squared input \(z\) and squared ability \(B\le1\) is convex with slope at least \(\beta\), including copying. For \(z\le B\),
\[
 (B-z)(1-tz)/4\le H_B(z)-z\le(B-z)/4.
\]
Put \(m=\min(x,y)\), \(n=\max(x,y)\). The old moment is at most \(V=n^2/4+3m^2/16\) by sorting the pair and using the upper bound.

For a proposed increasing opening \(A,B',1\), its moment is at least
\[
 (1+\beta (B')^2+\beta^2 A^2)/4 .
\]
In both rank orders \(B'\ge m\). Their moment increase is also at least \(\beta^2 A^2/4\). Indeed prepend \(A\) to the old pair as a mathematical comparison, allowing equal abilities. For one further observation the expected squared magnitude minus \(\beta\) times the incoming squared magnitude is even convex in the signed input. Averaging this remainder through the previous observation preserves even convexity by the [observation lemma](../opening/README.md), so the two-step increase from the new initial magnitude \(A/2\) is at least \(\beta^2 A^2/4\). Sort the three abilities by the [moment theorem](../moment/README.md), then increase the sorted abilities coordinatewise to \(\operatorname{sort}_{\uparrow}(A,B',1)\). This proves the claim since \(B'\ge m,\ 1\ge n\).

For \(S\), the same prepending argument gives an increase of at least \(\beta^2 b^2/4\). Use the following additional bounds from the [previous moment argument](../third_below/README.md).

* If \(b=1\), append the unit voter to the old pair and then sort. Jensen applied to \(H_1(z)-z\) and the increment inequality give an increase of at least \((1-V)(1-tV)/4\).
* For \(n=1,\ b\ge m\), insert \(b\) after \(m\) and before the unit voter. The increase is at least \(\beta(b^2-m^2/4)(1-tm^2/4)/4\) by the same slope and increment bounds.

## 2. Lower bounds after the strongest voter

For each fixed comparator write its prefix as \(A,B',1,C\) and its remaining abilities in order as \(d,e,f\) with \(d>e>f\). Pair the two signs of each vote by confirmation or dissent relative to the current favorite. Given agreement or a split on vote two and either sign at vote three, let \(u\) be the resulting magnitude. Use both signs at \(C\), with magnitude and weight
\[
 k=K(\pm u,C),\qquad W=(C\pm u)D(\pm u,C).
\]
If this vote decides the election, add nothing. Otherwise, when \(k<d\), count \(g(d,k)\). To lower-bound further gains set \(P=P(k,d),\,Q=1-P,\,r=K(k,d),\,s=K(-k,d)\). Use
\[
 L(v)=g(e,v)+P(-v,e)g(f,K(-v,e)).
\]
When \(v\ge e\) take \(L(v)=0\).

| Situation after vote four | Additional terms counted |
|---|---|
| 3–1, trailer favored | \(P[g(e,r)+P(r,e)g(f,K(r,e))]\) if \(r<e\) |
| 3–1, leader favored | \(Q g(e,s)\) |
| 2–2 | \(P L(r)+Q L(s)\) |

Only an initial agreement followed by confirmation and then dissent gives the first row. The leader-favored 3–1 histories arise on agreement followed by two dissents, or on a split followed by either third sign and confirmation by \(C\). Both remaining live cases give ties. Thus the counted gains are all live. Multiply by \(W\), sum over signs at \(C\), then average over votes three and two. Use the probability endpoint favoring the smaller lower bound in each average. Every omitted gain is nonnegative. Add this bound to the respective moment increase before maximizing over the three fixed comparators.

## 3. Upper bound for the original four-voter suffix

Sort the last pair by [pair dominance](../suffix/README.md). This leaves twelve permutations of \(b,h,j,l\). Bound each separately, keeping its order fixed across all histories.

Given opening agreement or a split, write \(u\le3/4\) for the magnitude after two ballots. For each sign of \(C\),
\[
 k=K(\pm u,C),\qquad W=(C\pm u)D(\pm u,C)=kD(\pm u,C)^2 .
\]
On dissent \(k\ge(C-u)/2\ge7/16\). Following a split the stronger bound \(u\le1/2\) gives \(k\ge1/2\). Confirmation always leaves \(k\ge C/2\). If even dissent after agreement leaves at least the largest remaining ability, the old tail has zero gain. In this case \(S\) strictly improves the moment.

**Unrestricted gains.** Permit every suffix voter to act even after four votes for one side. In this unrestricted value raise the four abilities to their box upper endpoints and set \(t=0\). These operations can only increase expected final half magnitude, by [observation monotonicity and the zero-scale comparison](../third/README.md). In particular the two child magnitudes at fixed prior lie between their zero-scale endpoints with unchanged mean. The chord bound for convex continuation values can therefore be iterated backwards.

Write \(G(v)\) for the resulting gain over \(v/2\), with \(D_0\) the largest upper ability. The function \(G\) is convex, nonnegative and zero for \(v\ge D_0\). Use \(q\le k\le Q\), with \(q<D_0\), and an upper bound \(D_+\) for \(D(\pm u,C)\). Convexity against the endpoint \(D_0\) gives
\[
 WG(k)\le D_+^2 G(q)
 \begin{cases}
 q,&2q\ge D_0,\\
 z(D_0-z)/(D_0-q),&2q<D_0,\quad z=\min(Q,D_0/2).
 \end{cases}
\]
Indeed \(k(D_0-k)\) is maximal at the point nearest \(D_0/2\) in the allowed interval below \(D_0\). For a tighter bound when \(2q<D_0\), choose \(H\ge Q\) with \(q<H<D_0\). If upper bounds \(G_q,G_H\) satisfy
\[
 q(G_q-G_H)\ge(H-q)G_q ,
\]
then \(WG(k)\le D_+^2 qG_q\). The chord between these upper values dominates \(G\) on \([q,H]\), and multiplying it by the argument gives a concave quadratic nonincreasing from \(q\).

**Gains suppressed by a majority.** On dissent by \(C\) the tally is 2–1. We deduct lower bounds on gains after the election has already been decided, evaluated with the **original** abilities and scale. Write \(P\) for the fourth ballot backing the current leader in vote count and \(Q\) for the opposite ballot. Relative to the public favorite, \(P\) is dissent after opening agreement and confirmation after a split. Write \(+\) and \(-\) for subsequent confirmation and dissent.

| Suffix beginning | Deducted gains |
|---|---|
| \(P+\) | Vote six and vote seven on either sign of six |
| \(P--\) | Vote seven |
| \(Q-+\), \(Q++\) | Vote seven |

Indeed \(P\) moves to 3–1, with the current favorite leading. \(P+\) settles the election, whereas \(P-\) leaves the trailer favored at 3–2. The \(Q\) branch gives a tie, and either fifth ballot then favors the leader. These events partition stops strictly before vote seven on this sign of \(C\). Propagate reach weights from a lower bound on \(W\), counting only gains on the listed paths. All such gains appear in the true unrestricted tree. Therefore subtracting their lower bound from the unrestricted upper bound is valid, including after taking the maximum with zero.

Add the sign bounds and maximize over the possible probability of agreement on vote two. Each suffix must pass the strict comparison to the maximum in §2. The algorithm computes the deduction only when the uncorrected upper bound is insufficient.

## 4. Directed arithmetic and reproduction

Run **sh n7/third_close/run.sh**. The [verifier](verify.cpp) accepts **23,348,657 closed boxes** at maximum depth 44. The analytical arguments use the verifier for the strict global comparison.

* The coordinates are \((x,y,b,h,j,l,C,t)\). Start with three copies of \([0,1]^6\times[13/8,7/4]\times[0,29/64]\), fixing one of \(x,y,b\) to one. Propagate \(b\ge h\ge j\ge l\) and \(t\le1/C^2\), discarding empty intersections. Interval bounds on sorted abilities follow by sorting the respective endpoints. All initial and subdivided endpoints are multiples of \(8/2^{26}\).
* Use integer arithmetic with overflow traps, scaling by \(2^{26}\) and rounding lower bounds down and upper bounds up. On active inputs \(K(v,d)\) increases with \(v,d\) and decreases with \(t\) for nonnegative \(v\). The magnitude \(K(-v,d)\) decreases in \(v\) and increases with \(d,t\). The probability \(P(v,d)\) increases with \(v,t\) and decreases with \(d\). The copying conventions preserve these directions. Move \(v\) first at the actual \(td^2<1\), then \(d\), then \(t\). The extended denominators remain positive since \(u\le7/8,\ C\le7/4,\ t\le29/64\).
* For the original order, upper-bound \(D(u,C)\) by its upper endpoints since \(u\le3/4\le C/2\), and \(D(-u,C)\) by its lower inputs. Round \(q\) down to a multiple of eight grid units and \(H\) up to one. At zero scale the first three child magnitudes within the suffix use exact halving, and gains round upward. In the penalty tree a sign of uncertain positive reach may be dropped. On confirmation across a copying threshold bound the child magnitude by the monotone update extended by identity.
* For lower weights after \(C\), with \(U\) the upper magnitude before \(C\), use
\[
 (C_{\min}-U)[2-t_{\max}U(C_{\max}+U)]
 \quad\text{or}\quad
 (C_{\min}+u_{\min})[2+t_{\min}u_{\min}(C_{\min}-U)]
\]
on dissent or confirmation, respectively. Count a lower gain only when the ability lower bound exceeds the magnitude upper bound.
* Bisect a widest coordinate weighted by \((8,10,14,14,7,4,10,18)\), rounding the midpoint down to a multiple of eight grid units and retaining both closed halves. Unresolved small boxes or search limits fail verification.

The [rational diagnostics](check.py) test 20,160 third-place orders on 28 strict profiles, including exact second-vote copying equalities. They cross-check 59 scores by direct joint likelihoods and the stopped-gain recursion. They also confirm the earlier obstruction at \(C=8/5\), where \(2456310\) beats \(3465120\) and the latter beats both \(S\) and \(3456210\). These diagnostics are separate from the proof.
