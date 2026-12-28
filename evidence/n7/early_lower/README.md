# Excluding the first two positions down to \(5/4\)

**Theorem.** If \(a_7/a_6\ge5/4\), every order placing the strongest voter
first or second is strictly worse than ADO, the zero-based order
\(3456210\). This eliminates 1,440 orders. The proof is computer-assisted.
The [earlier theorem](../early_two/README.md) covers \(C\ge4/3\).
We prove the remaining closed interval \(5/4\le C\le4/3\).
The [extension to six fifths](sixths.md) covers \(6/5\le C\le5/4\).

Put \(p=a_6,\ C=a_7/p,\ t=p^2\). Normalize abilities and absolute
posterior biases by \(p\). Write the six weaker abilities in descending
order as \(1,q,r,s,d,e\). Use the [posterior notation and gain
identity](../early_two/README.md) \(D_t,K_t,P_t,g\) and score
\(W=4C[(\rho-1/2)/p-C/4]\). The unrestricted gain \(G_t(v,T)\) of
a remaining list \(T\) is the expected final half magnitude minus
\(v/2\), observing all votes from prior magnitude \(v\).

## 1. Extend the tree only after the decision

Fix a box with scale interval \([\tau,t_H]\). Give each weaker voter an
ability cap at least its true value, at most one, keeping \(C\) fixed.
Write \(T^*\) for any remaining list at its caps. After a majority first
forms, continue with **all remaining voters at their caps and scale
\(\tau\)**. Give this auxiliary tree the expected final half magnitude
as payoff. The change of scale is purely a comparison of normalized
transition operators.

The uniform unrestricted tree at the caps and scale \(\tau\) weakly
dominates this auxiliary tree. Indeed after the decision the two
continuations coincide at any fixed input. Before the decision apply
backward induction. Bound each child by its uniform unrestricted
continuation. This continuation is even convex in the signed bias.
Raising the current ability and lowering its scale to \(\tau\) can
only increase its expectation by the
[observation and scale comparison](../early_two/README.md#1-an-upper-bound-that-retains-the-unanimous-decision).
The argument includes votes that would copy.

At the actual stopping time the majority side is the posterior favorite.
Thus for the original order, writing \(U^*\) for the uniform unrestricted
score, we have
\[
 W\le U^*-\sum_H 4C\,\Pr(H)\,G_\tau(v_H,T_H^*).                 \tag{1}
\]
Here \(H\) ranges over **first** decisions at votes four, five and six,
using actual probabilities and actual magnitudes \(v_H\).
The correction uses the same caps as the upper tree, even on voters
whose true abilities might be much lower.

For example, at abilities
\((8999,9000,9500,9998,9999,10000,12500)/16000\), the unrestricted
correctness of \(0625431\) exceeds ADO's stopped correctness by more
than \(87/100000\). Restoring just the unanimous stop at four reverses
that inequality. The [exact diagnostics](check.py) check both signs.

## 2. Bounding the two terms

Use \(C_L,C_H\) for ratio endpoints. Let \(v\) be half the opener's
cap, rounded up, or zero when \(C\) acts first. This upward rounding
corresponds to a further increase of the opener. At scale \(\tau\) put
\(k=K_\tau(-v,C_L)\), \(h=K_\tau(v,C_L)\), with \(T^*\) the capped list
after \(C\). Then
\[
 U^*\le v^2+W_-G_\tau(k,T^*)+W_+G_\tau(h,T^*),\qquad
 W_+=(C_L+v)D_\tau(v,C_L).
\]
For dissent use
\[
 W_-=D_\tau(-v,C_L)
       \min\{C_H-v,(C_L-v)H(k)\},\qquad
 H(k)=\begin{cases}
 1/[4k(1-k)]& k<1/2,\\
 1& k\ge1/2 .
 \end{cases}
\]
The second dissent bound is the [earlier chord inequality](../early_two/README.md#2-enclosing-the-rival).
The first uses \(K_\tau(-v,C)\ge k\), decreasing \(G_\tau\) and
decreasing \(D_\tau(-v,C)\). For confirmation use the chord from
\((h,G_\tau(h,T^*))\) to \((1,0)\) when \(h<1\). The derivative
of \((C+v)D_\tau(v,C)[1-K_\tau(v,C)]\) in \(C\) is
\(2(1-C-v+\tau Cv)<0\). At and above one the gain vanishes.
For \(k\ge1/2\) the second dissent bound suffices. If \(k\) reaches
the largest capped tail ability, the upper score is at most \(1/4\).
The ADO moment is strictly larger, since the magnitude before its
unit voter is positive and the unit-voter moment increases strictly
from \(1/4\).

For the subtracted sum use **omitted** in [verify.cpp](verify.cpp).
Reflect the first vote to plus and count supporters of the current
favorite first. Track a magnitude interval \([l,h]\) and lower weight
\(4C\Pr(H)\). When \(C\) starts, initialize the count at \((1,0)\),
interval \([C_L/2,C_H/2]\) and weight \(4C_L\). Otherwise let \(x\)
be half the lower opener ability rounded down. Initialize two branches.

| Counts | Magnitude interval | Weight lower bound |
|---|---|---|
| \((2,0)\) | \([K_{t_H}(x,C_L),K_\tau(v,C_H)]\) | \((C_L+x)[2+\tau x(C_L-v)]\) |
| \((1,1)\) | \([K_\tau(-v,C_L),K_{t_H}(-x,C_H)]\) | \((C_L-v)[2-t_H v(C_H+v)]\) |

At the next weak voter with ability between \(a\) and its cap \(b\),
multiply by \(P_\tau(l,b)\) on confirmation, updating to
\([K_{t_H}(l,a),K_\tau(h,b)]\) using the identity on copying.
On dissent retain the branch only if \(h<a\), multiply by
\(1-P_{t_H}(h,a)\), and use
\([K_\tau(-h,a),K_{t_H}(-l,b)]\). Discarding an uncertain dissent
only lowers the correction. Increment the first count on confirmation.
On dissent interchange the counts before incrementing the first.
At four supporters terminate that path and multiply the accumulated
lower weight by \(G_\tau(h,T_H^*)\). A path undecided after vote six
has no omitted gains.

All endpoint rules follow from the
[earlier monotonicity estimates](../early_two/README.md#4-certificate).
At \(C\) move the prior first at the actual parameters, then move the
ability and scale. This avoids prior comparisons outside \(tC^2\le1\).
The enlarged denominators remain positive since \(t\le16/25\),
the incoming magnitude before \(C\) is at most \(7/8\) even in ADO,
and \(C\le4/3\).

## 3. Finite coverage

Use the [ADO lower bound](../early_two/README.md#3-lower-bound-for-ado)
unchanged, including its live counts through seven. For each fixed
opening case, sort the available tail by decreasing rank. At stage
\(j=0,\ldots,n-1\) retain the first \(j\) distinct ranks and pool the
remaining \(n-j\) slots. Give each retained rank its own endpoints.
For the pool use the largest upper and smallest lower endpoint in
that group. Enumerate all permutations of the resulting labels.
Thus every fixed tail occurs at every stage, with a common cap for
each pooled slot in both terms of (1). Passing any one stage proves
the box. A pass requires strict separation from the ADO lower bound,
or the strict \(1/4\) argument above.

The coordinates \((q,r,s,C,t,d,e)\) begin in
\([0,1]^3\times[5/4,4/3]\times[0,16/25]\times[0,1]^2\).
Propagate the decreasing ranks and \(t\le1/C_L^2\).
Bisect unresolved boxes along a widest weighted side with weights
\((8,6,5,7,6,3,2)\), keeping both closed halves. The verifier reuses
[directed integer arithmetic](../early_two/verify.cpp) in units of
\(2^{-26}\), rounding outward with overflow traps. It rounds
\(k,h\) down in the gain upper bound and uses the nonincreasing
\(H\) at rounded \(k\). Arithmetic, depth or traversal failures
prevent success.

| First ballots | Accepted boxes | Maximum depth |
|---|---:|---:|
| \(C\) first | 11,383 | 29 |
| \(1,C\) | 127,849 | 34 |
| \(q,C\) | 185,653 | 34 |
| \(r,C\) | 256,323 | 34 |
| \(s,C\) | 165,562 | 34 |
| \(d,C\) | 88,814 | 34 |
| \(e,C\) | 33,230 | 34 |

Run **sh n7/early_lower/run.sh**. The proof accepts 868,814 boxes.
The separate diagnostics compare all 1,440 rivals on each of 31
rational profiles and check 49 mixed continuations, including
copying thresholds.
