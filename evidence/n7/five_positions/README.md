# Positions of the strongest in the five-vote problem

Observe the five strongest until a side reaches four or all five have
voted, then choose the posterior favorite. Use abilities in units of
\(p=a_7\) and put \(t=p^2\). Ranks run from 2 to 6, weakest first.

* The strongest cannot be first by [the opening exchange](../five_pair/README.md).
* The strongest cannot be fifth by [the final-pair comparison](fifth.md).
* The strongest cannot be second. The argument below covers \(z\le\max(7/10,U)\).
  The [slope comparison](transport.md) covers the entire region \(z\ge U\).

These results apply also to canonical optima with exactly five informative
positions by [the deletion argument](../five/README.md). Thus the strongest
acts third or fourth at every ratio. The opening exchange leaves 16
orders with the strongest third and 24 with the strongest fourth.
The [six-order theorem](../five_last/README.md) then reduces each group to three.

The same position conclusion holds in the original seven-vote order
with at most five informative voters. With four, [rotation](../four_rotation/README.md)
gives third or fourth after deferral. Interleaving copies can only delay
the strongest. A delay past fourth would suppress its vote
on prior unanimity, where it strictly improves correctness. This violates
the [tally constraint](../six_all/slots.md).

## Second position

Write \(U=K(x/2,1),\ u=K(-x/2,1)\). If \(z\le u\), voter three always
copies. Deleting this voter and ignoring stopping bounds the old value
by the four-observation value of \((x,1,w,e)\). The
[rotation theorem](../four_rotation/README.md) strictly improves it.
Use that better quadruple followed by \(z\).

For \(u\le z\le\max(7/10,U)\), use the fixed comparator
\[
 (\min(x,z),\max(x,z),1,w,e).
\]
Let \(V,V'\) be the old and new posterior magnitudes after three votes,
and \(A,A'\) their unanimous values, which are their respective maxima.
Let \(P,P'\) denote the unanimous probabilities. The interval test below
establishes
\[
 A'>A,\quad P'\le P,\qquad
 L(k)=\mathbb E(V'-k)_+-\mathbb E(V-k)_+\ge0\quad(k\ge0),
 \qquad L(0)>0 .
\]

Ignoring stopping, the continuation through \(w,e\) is an even convex
function \(G\) of the signed input, strictly increasing for positive
magnitudes by the [posterior operators](../opening/README.md).
Therefore \(\mathbb E G(V')>\mathbb E G(V)\). Indeed, interpolate
\(G\) linearly on the union of the two finite supports and zero.
The interpolant is a constant plus a positive linear term and a
nonnegative combination of \((v-k)_+\).

The sole deduction is the last gain suppressed by unanimity through
four. In units of \(p\) it is
\[
 P\,P(A,w)g(e,K(A,w)),\quad
 P(v,b)=\frac{(b+v)[2+tv(b-v)]}{4b},\qquad
 g(b,v)=\frac{(b-v)_+^2}{4b},
\]
using the copying convention. The factor after \(P\) is nonincreasing
for \(A\ge1/2\), and \(A\ge U\ge1/2\). On the positive active
piece write \(k=K(A,w)\). The factor is proportional to
\((w+A)^2(e-k)^2/k\). Its logarithmic derivative is nonpositive since
\[
 \frac{(w+A)k'}{k}=1-tk(w-2A)\ge1\ge\frac{2(e-k)}{e+k}.
\]
The copying piece has factor \(g(e,A)\) and joins continuously.
Thus the new deduction is no larger, proving strict improvement.

## Certificate and limitations

The [second-position checker](second.cpp) uses \((x,z,t)\) with
\(x,t\in[0,1]\). Since \(u\ge1/4\) and \(U\le3/4\), the two parts use
\(z\in[1/4,3/4]\) with \(u\le z\le U\), and
\(z\in[1/4,7/10]\) with \(U\le z\). Intersect the \(z\) intervals with
these constraints before evaluating the third vote. In the first part
the old unanimous confirmation copies. All other ballots use active
formulas with their continuous endpoint values.

It suffices to check \(L\) at zero and each new support point. Between
these points its first expectation is affine and its second convex,
so the difference is concave. At or above the largest old support
point the comparison is automatic. Otherwise subtract the upper
endpoint expectation for the old pair of updates from the lower
endpoint expectation for the new pair, choosing the adverse
probability endpoint at each ballot. The verifier uses outward integer
rounding at step \(2^{-24}\) and bisects with weights \((3,6,2)\).
The two parts respectively accept 997,082 and 279,036 boxes at
maximum depths 27 and 31.

Run **sh n7/five_positions/run.sh** for both certificates and the
[independent rational checks](check.py) on 16 complete order scans.
Three limitations follow by exact calculations.

* At physical abilities \((2100,2497,2498,2499,2500)/10000\),
  both \(26345\) and \(23456\) beat \(34562\). The unique winner is \(24563\).
* At \((1,4,18,98,100)/101\), \(23456\) beats \(23465\). The direct
  last-pair swap alone does not prove the fifth-position result.
* At \(x=t=1/100,\ z=17/20,\ k=K(-K(x/2,z),1)\), the comparison above
  gives \(L(k)<-1/250\). Thus increasing convex order alone cannot
  settle the remaining range of \(z\).
