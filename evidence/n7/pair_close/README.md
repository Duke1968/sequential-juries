# Increasing opening pair down to \(C=13/8\)

**Theorem.** Normalize by \(p=a_6\). Let \(13/8\le C=a_7/p\le7/4,\ t=p^2<1/C^2\). A descending opening
\[
 Y,XY,z,C,c,d,e,\qquad 1/2<X<1,\quad\max(Y,z)=1,\quad
 z\ge K(Y/2,XY)
\]
cannot maximize reliability. Outside \(z=1,\ Y<7/16,\ \max(c,d,e)>C/2\), reversing the pair improves the score strictly, possibly after sorting the final pair or suffix. In the exceptional region use the independent [small-opening comparison, case Third](../small_close/README.md). The proof uses directed integer and rational comparisons.

Use [opening notation](../open_pair/active.md). In particular
\[
 D(v,w)=2+tv(w-v),\quad K(v,w)=(w+v)/D(v,w),\quad
 P(v,w)=(w+v)D(v,w)/(4w),\quad g(w,v)=(w-v)_+^2/(4w).
\]
At \(v\ge w\ge0\) the favorite is copied with unchanged magnitude, the missing sign has zero probability and magnitude, and \(g=0\). For an input magnitude \(v\), write \(r_v=K(v,z)\), \(s_v=K(-v,z)\), \(p_v=P(v,z)\), \(q_v=1-p_v\). The score is \(4C[(\rho-1/2)/p-C/4]\). Let \(A(v),E(v)\) be its continuation after the opening pair has agreed or split.

## 1. Reduction to a comparison of two histories

For \(XY,Y\) let \(P_0\) be the agreement probability and \(U,b\) the magnitudes on agreement and split. Use \(Q,V,f\) for \(Y,XY\). Define
\[
 \delta=Q-P_0,\qquad a=(QV-P_0U)/\delta,\qquad R=(1-Q)/\delta .
\]
Then \(\delta>0,\ f<a<V<U\le3/4,\ f<b\). For clarity the formulas for bars denoting division by \(Y\), with \(T=tY^2,\ F=8-TX(2+X),\ H=8-T(1+X^2)\), are
\[
\begin{aligned}
 \bar U&=2(2+X)/(8+TX(2-X)),&
 \bar V&=2(2X+1)/(8+T(2X-1)),\\
 \bar b&=2(2-X)/F,&
 \bar f&=2(2X-1)/(8-T(2X+1)),\\
 \bar a&=2(1+X+X^2)/[(1+X)H],\\
 R(\bar b^2-\bar f^2)&=
 \frac{2(2X-1)[24-T(2+7X+2X^2)](\bar b+\bar f)}
 {(1+X)HF}.
\end{aligned}
\]
These follow by substitution. The first two increase in \(X\) and decrease in \(T\), \(\bar b\) decreases in \(X\) and increases in \(T\), and \(\bar f,\bar a\) increase in both. Thus \(\bar f<7/24\le\bar a<.415,\ \bar b<.40,\ \bar V\ge1/2\). In particular \(z\ge1/2\). The strict order of \(U,V\) follows by clearing their denominators, and \(f<b\) follows from the last formula.

[Sort the final pair](../suffix/README.md), so \(d>e\). If \(c<d\) and \(c\le K(-r_f,C)\), first sort the suffix descending. Indeed every 2–2 history of the old order reached by dissent by \(C\) required an initial split and has magnitude at least \(K(-r_f,C)\). On confirmation it is at least \(C/2\). Thus \(c\) always copies on ties, including at equality, so sorting cannot hurt. Rename the chosen suffix \(c,d,e\). We have \(c\ge d\) or \(c>K(-r_f,C)\).

The [support estimates](support.md) give convexity of \(A(v)-.215v^2\) on \([a,U]\) and nondecrease of \(E(v)-.37v^2\) on \([0,.40Y]\). Since \(QV=P_0U+\delta a\), Jensen gives
\[
 P_0 A(U)-QA(V)\ge \delta[.215(V-a)(U-a)-A(a)].
\]
The split terms contribute \(\delta E(b)+(1-Q)[E(b)-E(f)]\). Thus strict improvement follows if
\[
 .215(V-a)(U-a)+.37R(b^2-f^2)+E(b)-A(a)>0. \tag{1}
\]

## 2. Comparing \(E(b)\) and \(A(a)\)

Suppose \(Y=1\) or \(z=1,\ Y\ge7/16\). Through voter \(C\) the conditional score is the expected square of the magnitude after \(z\). The [one-step moment formula](../moment/README.md) has slope in squared input between \((3-t)/4\) and \((3+t\cdot .415^2)/4<.77\) here. Hence an upper bound on the pre-suffix part of \(A(a)-E(b)\), divided by \(Y^2\), is
\[
 (\bar a^2-\bar b^2)\times
 \begin{cases}(3-t)/4,&a\le b,\\ .77,&a>b.\end{cases}
\]

For the remaining terms the [verifier](verify.cpp) evaluates the gains on both histories. On input \(v=a\) or \(b\), take signs \(j,\sigma=\pm1\) relative to the current favorite on votes three and four. Put
\[
 u=K(jv,z),\quad k=K(\sigma u,C),\quad
 W=P(jv,z)(C+\sigma u)D(\sigma u,C).
\]
The complete sign rule is the following.

| Input | \(j\) | \(\sigma\) | Allowed fifth signs \(h\) keeping vote six live | Sixth sign \(i\) keeping vote seven live |
|---|---|---|---|---|
| \(a\) | \(+\) | \(+\) | stopped at four | |
| \(a\) | either | \(-\) | \(j\) | \(+\) |
| \(a\) | \(-\) | \(+\) | either | \(-\) |
| \(b\) | either | \(-\) | either | \(-\) |
| \(b\) | either | \(+\) | \(-\) | \(+\) |

At 3–1 the trailer requires every remaining vote, while at 2–2 the fifth voter becomes part of the favored majority. Use \(Wg(c,k)\) on every live row. For each retained \(h\), put \(x=K(hk,c)\), and add
\[
 WP(hk,c)[g(d,x)+P(ix,d)g(e,K(ix,d))].
\]
At copying, the probability convention enforces the same sign rule.

**All seventh abilities in a single comparison.** Accumulate a lower bound \(N\) on (1) through six. Each potential seventh gain enters the remaining loss \(A-E\) with a positive or negative sign. Bound positive terms by the upper weight and lower magnitude, and negative terms by the lower weight and upper magnitude. Write the resulting signed weights and magnitudes as \(w_i,v_i\). With scale \(S=2^{22}\), henceforth denoting all these rounded numbers and \(N\) by their integer numerators, the test on \(0<u\le S d_{\max}\), where \(u=Se\), becomes
\[
 N>0,\qquad H(u)=\sum_i w_i(u-v_i)_+^2-4SN u<0 .
\]
This tests every real \(e\), with \(e=0\) handled by \(N>0\). Sort the breakpoints \(v_i\), adding the upper endpoint. On each interval of length \(\Delta\), let \(J\) be the sum of weights already active. The updated value and slope are \(H+\Delta(H'+J\Delta)\) and \(H'+2J\Delta\). In addition to strict negativity at each positive endpoint, a change from positive to negative slope requires \(H'^2<4JH\) at the left endpoint by the quadratic vertex formula. At zero the initial slope is negative. The code performs this test using signed 128-bit integers with overflow traps.

## 3. Small opening with a frozen suffix on confirmation

Now let \(z=1,\ Y\le7/16,\ c,d\le C/2\). For larger suffixes use case Third of the [small-opening theorem](../small_close/README.md). On \(0\le v\le\max(a,b)<.182\) every input \(u\) to \(C\) is at most .592. A confirmation by \(C\) makes the suffix copy. Use \(k=K(-u,C)\), \(W=4CP(-u,C)\) and the [last-pair gains](../open_pair/agreement.md#1-values-after-vote-four)
\[
 M_\pm(v)=g(d,v)+P(\pm v,d)g(e,K(\pm v,d)).
\]
Write \(S(k)\) for the gain along successive confirmations by \(c,d,e\) at magnitude \(k\), skipping copies. Put
\[
 J(u)=W S(k),\quad L(u)=K(-k,c),\quad B(u)=W P(-k,c),\quad N(u)=B(u)M_+(L(u)).
\]
Let \(T(v)\) average \(u^2+J(u)\) over the two signs of vote three. By the table and \(M_-\ge M_+\),
\[
 E(v)\ge T(v)+p_vN(r_v)+q_vN(s_v),\qquad
 A(a)\le T(a)+q_aN(s_a).
\]
In particular \(A(a)\le E(a)\), so when \(a\le b\) the split estimate suffices.

For \(a>b\), \(k\ge.516\). Apply the [common curvature calculation](../open_pair/active.md#3-curvature-of-the-common-contribution) with these changed constants. The recursive estimates there give \(k S''\le (1+\ell+\ell^2)/2\) for \(\ell=(1+t)^2/4\) by \(vP(v,w)/K(v,w)\le1\), \(K_v(v,w)\le(1+t)/2\), and the nonpositive first derivatives of the remaining gains. As proved in [support §4](support.md#4-agreement), \(S'\le0\), \(S\le.47(1-k)^2\), and its possible jumps in slope are downward. Since \((C+2u)k\ge C^2/2\ge1.32\) and \(0\le t(C+2u)k\le1\), we obtain
\[
 J''=6tuS+(2-6tuk)S'+k[1-t(C+2u)k]^2S''
 \le .42t+(1-1.32t)^2(1+\ell+\ell^2)/2\le.66 .
\]
Use \(1+\ell+\ell^2\le21/16+1.1t\) and \((1-1.32t)^2\le1-1.97t\). Here \(J'_+(0)=0\) since all abilities are at most \(C/2\), and equality gives at most quadratic gain. Thus \(.33u^2-J(u)\) has a convex even extension, averaging to an increasing function of magnitude. The moment slope bound yields
\[
 T(a)-T(b)\le1.33\cdot.77(a^2-b^2).
\]

The [residual comparison](../open_pair/active.md#4-the-residual-after-disagreement) applies with
\[
 -W'/W\le1.7,\quad |r'_v|,|s'_v|\le.5,\quad
 0\le L'\le.5\ \text{on the active piece},\quad B\le4L .
\]
For the first bound use \(C=13/8,t=C^{-2},u=.592\) in \(1/(C-u)+t(C+2u)/D(-u,C)\), first maximizing \(t\) at the true \(C\). The next bounds use \(3v^2<1,\ 3u^2<C^2,\ K_v(-k,c)\le1\). Hence \(q_aB(s_a)\le\min(q_bB(s_b),p_bB(r_b))\), since \(1.7\cdot.5<1\) and \(P(-k,c)\) increases in \(u\). The square-root Lipschitz multiplier for \(M_+\) is at most \(\sqrt{1+(2+.38/4)^2(.69)^2/4}<1.24\) by the same two-square calculation. Completing the square as in that comparison gives
\[
 q_aN(s_a)-q_bN(s_b)-p_bN(r_b)
 \le2q_a(1.24\cdot.5\cdot.5)^2(a^2-b^2).
\]
Together, \(A(a)-E(b)\le1.13(a^2-b^2)\) for \(a>b\).

Substituting into (1) and dividing by \(Y^2\) leaves the scalar comparison with coefficient .37 for \(a\le b\) and 1.13 otherwise. The [scalar verifier](scalars.py) checks it on 64 equal \(X\) intervals times four equal \(T\) intervals with \(0\le T\le(64/169)(7/16)^2\), using the endpoint monotonicities of §1.

## 4. Verification

Run **sh n7/pair_close/run.sh** from the repository root. All finite decimals represent rationals. The mixed comparison uses closed boxes with coordinates \(X,Y\ \text{or}\ z,t,C,c,d\). Use \(X\in[1/2,1],\ t\in[0,64/169],\ C\in[13/8,7/4],\ c\in[3/8,1],\ d\in[0,1]\). For \(Y=1\) vary \(z\in[1/2,1]\). For \(z=1\) vary \(Y\in[7/16,1]\). Smaller \(c\) must have \(d\le c\) after sorting, and may be raised to \(3/8\) without affecting the mixed comparison since both signs leave magnitudes above \(3/8\). Intersect with \(z\ge V,\ tC^2\le1\). Discard boxes forcing \(c<d,\ c\le K(-r_f,C)\), already sorted away.

* Evaluate the opening formulas with outward rounding. Use the upper bound of \(\bar a^2-\bar b^2\), with the smaller moment coefficient only when this upper bound is nonpositive. Use the [monotone posterior endpoints](../dmove/README.md), moving the prior first at the actual scale. Copying continues the same monotonicities.
* Use signed integer intervals with overflow traps. Bisect a widest weighted coordinate with weights \(4,3,3,4,4,2\), retaining both closed halves. Failure to resolve within the search limits halts the verifier. The \(Y=1\) test accepts 551,410 boxes at depth 28, the \(z=1\) test 46,883,547 at depth 37.
* The [support estimates](support.md) use 427 curvature and 34 slope boxes. The [independent diagnostics](check.py) check 240 strict swaps by direct likelihoods and the gain recursion, including 39 \(z=V\) and 80 \(c=K(-r_f,C)\) equalities.
