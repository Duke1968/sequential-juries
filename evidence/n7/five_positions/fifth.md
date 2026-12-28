# The strongest voter cannot act fifth in the five-vote problem

**Theorem.** For ordered abilities \((x,y,z,w,1)\) in units of the strongest
ability \(p\), where \(0<x,y,z,w<1\), observe up to five votes, stopping
at four for one side. Choose the posterior favorite. Some fixed order
with the strongest voter fourth is strictly better. The proof uses
258,378 integer interval boxes and has no ratio restriction.

Specifically, if \(x\ge2y\), defer voter two to the end. This preserves
all gains before the old stopping point and adds a strictly positive
gain from the strongest voter on old unanimity through four. Otherwise
one of the following two orders is strictly better:
\[
 (y,z,w,1,x),\qquad (x,y,z,1,w).
\]
The [first-pair theorem](../five_pair/README.md) independently rules
out strongest first. By the [five-voter reduction](../five/README.md)
these exclusions apply to canonical optima with five informative positions.

## 1. Moving the opener to the end

Set \(t=p^2\), \(D(v,b)=2+tv(b-v)\), \(K(v,b)=(b+v)/D(v,b)\),
\(P(v,b)=(b+v)D(v,b)/(4b)\). These give the magnitude and probability of
the ballot toward which the normalized prior is \(v\) on active inputs.
On copying the magnitude stays unchanged. Write \(M_b(s)\) for the
expected squared magnitude after ability \(b\) at squared prior \(s\).

Use the normalized score \(W=4(\rho-1/2)/p-1\), relative to the
strongest voter alone. With strongest last it equals
\[
 \mathbb E u_4^2-\Pr(\text{unanimity through four})(1-U_4)^2, \tag{1}
\]
where \(u_i\) denotes the magnitude after \(i\) votes, \(U_i\) its
unanimous value. Indeed only unanimity suppresses the strongest gain.
Let \(v=x/2,\ A=K(v,y),\ b=K(-v,y),\ q=P(v,y)\). We assume \(v<y\).

The comparator through its first four votes has value
\(\mathbb E u_4^2\) with the opener deleted, that is, the expected
squared magnitude after \(y,z,w\) from zero. The shift of starting
prior from zero to \(v\) increases this expectation by at most \(2v\).
Indeed the [posterior operators](../opening/README.md) preserve even
convexity, and the continuation equals the squared prior beyond the
largest remaining ability. Thus its Lipschitz constant is at most two.
Unanimity in (1) has probability at least \(q/4\), so use this comparator
when \(2v<q(1-U_4)^2/4\).

A sharper comparison applies when
\[
 v\le1/25,\qquad A\le1/4,\qquad A\le z,\qquad K(A,z)\le w. \tag{2}
\]
Write \(\Phi(u)=M_w(u^2)\) and \(J(a)\) for the expectation of \(\Phi\)
after voter \(z\) at magnitude \(0\le a\le A\). All arguments are active
up to possible endpoint equality. We show \(J''\le5\).

The [one-observation moment](../moment/README.md#1-one-observation)
has \(0\le M'_w\le1,\ 0\le M''_w\le40/27\) from the active side.
In normalized units its second derivative is the physical derivative
times \(t\), with numerator bounded by 40 and denominator at least 27.
For \(u\le5/8\) this yields \(0\le\Phi'(u)\le2u,\ 0\le\Phi''(u)\le9/2\).
Put \(r=K(a,z),\ s=K(-a,z)\) and \(F(u)=u\Phi'(u)-\Phi(u)\).
Differentiating \(J\), using \((P(a,z)K(a,z))''=1/(2z)\), gives
\[
 J''=\frac{\Phi'(r)+\Phi'(s)}{2z}
 +\sum_{j=\pm1}P(ja,z)K_v(ja,z)^2\Phi''(K(ja,z))
 +\frac{3ta}{2z}[F(r)-F(s)].
\]
Here \(s\le z/2,\ s\le r\le\min(z,5/8)\), and
\(0\le K_v\le3/5\) at both signs. For the negative sign use
\(1/D\le16/27\), for the positive sign use
\([2+t(a^2+2az-z^2)]/D^2\le(2+2a^2)/4\).
Thus \(J''\le3/2+(3/5)^2(9/2)+3(5/8)^2<5\), using
\(F(r)-F(s)\le2r^2\).

Consequently \(5a^2/2-J(a)\) is convex and nondecreasing on \([0,A]\)
by evenness. Since \(\mathbb E u_2\ge y/2\), Jensen bounds the increase
from prepending \(x\) by
\[
 \frac52(\mathbb E u_2^2-y^2/4)\le\frac{15v^2}8\le\frac3{1000}.
\]
Here \(M_y(v^2)\le v^2+(y^2-v^2)/4\) by the moment formula. But
\(U_4\le13/16\), so the subtracted term in (1) is at least
\(9/2048>3/1000\). This proves the second deletion test.

## 2. Swapping the last pair

Use units of \(p\) for differences in correctness in this section.
Let \(u\le7/8\) be the magnitude after three. Denote the gain of
\((1,w)\) over \((w,1)\) by \(Q\) on unanimity and \(D_*\) otherwise.
At unanimity only two trailer ballots give the trailer the verdict.
Thus \(Q\) is the [consecutive-vote difference](../suffix/README.md)
at signed bias \(-u\). Otherwise both ballots occur.

If \(u\ge w\), then \(Q\ge(1-u)^2/4\) and \(D_*\ge0\), since
\(w\) copies when first. For \(u<w\), put
\[
 D_b=D(u,b)D(-u,b),\quad
 F_b=(b^2-u^2)(1-tu^2)^2/D_b,\quad
 a=K(u,1),\quad b_-=K(-u,1).
\]
By [the two-vote formulas](../twofold/README.md#two-observations-after-a-tied-tally)
\[
 D_*=\sum_{j=\pm1}P(ju,1)\frac{(w-K(ju,1))_+^2}{4w}-F_w/4.
 \tag{3}
\]
In particular \(D_*\ge-w^2/16\), as
\(D_w-4(1-tu^2)^2=tu^2(4-3tu^2-tw^2)\ge0\).

This settles \(w\le1/8\). Indeed when \(u<w\),
\(Q\ge(7/8)^2/4-(1+1/16)^2/8>1/256\)
by retaining the strongest dissent alone and using
\(P(-u,w)\le1/2,\ K(-u,w)\le w/2\).
Thus \(Q\ge1/256\) on every unanimous triple, of probability at least
\(1/4\), against at worst \(-1/1024\) elsewhere.

For \(w\ge1/8\) divide both gains by \(1-w>0\). The following
bounds avoid cancellation. At \(w\le b_-\) the second ballot copies
after the strongest dissent, so
\[
 Q=\big[(1-u)^2-P(-u,w)(1+K(-u,w))^2\big]/4.
\]
At \(w\ge b_-\) use the [active identity](../single/weighted.md#3-polynomial-tests)
\[
 \frac Q{1-w}=
 \frac{(1-tu^2)^2[(1+w^2)(2-tu^2)+2w(1-tu^2)
 +(1+w)u(2-t(u^2+w))-2u^2]}{16w D(-u,1)D(-u,w)} .
\]

For \(w\le a\) retain the dissent term in (3) and use
\(F_w\le(w^2-u^2)/4\). Here \(a\le15/16\). For \(w\ge a\) both
outcomes are active up to equality. Write \(s=u^2\),
\(\alpha=(1-ts)^2/D_1\). Expanding (3) gives
\[
 \frac{4wD_*}{1-w}
 =\alpha\left[1+w+w^2-s+
 \frac{w(w^2-s)t^2s(1+w)}{D_w}\right]-w+s.
\]
An additional lower bound on \(D_* /(1-w)\) is
\(-(1-s)/(4(4-s))\). Drop the nonnegative fraction, then take \(w=1\)
since \([\alpha(1+w+w^2-s)-w+s]/w\) decreases in \(w\)
by \(0\le\alpha\le1/4\). Finally \(\alpha\) decreases in \(t\)
by differentiation, so use \(t=1\).

## 3. Certificate

The [integer verifier](fifth.cpp) uses \((X,y,z,w,t)\), \(X=v/y\),
on the unit cube with \(w\ge1/8\). Enforce \(Xy\le1/2\).
Take \(q=(1+X)[2+ty^2X(1-X)]/4\). The deletion tests use
\(U_3\le\max(A,(A+z)/2)\) and \(U_4\le\max(U_3,(U_3+w)/2)\).
Otherwise mix the bounds of §2 after both opening outcomes
\(A,b\). Only confirmation from \(A\) gives unanimity.
For an ambiguous third-vote threshold include copying in the
confirmation range, use the full dissent range \([0,z/2]\)
and allow confirmation probability up to one. At every mixture
choose the probability endpoint giving the smaller lower value.

Posterior and probability bounds use the [active endpoint
rules](../dmove/README.md). Include every possible branch at the
pair thresholds. The arithmetic rounds outward on the \(2^{-24}\)
grid with signed overflow traps. Bisect the widest weighted coordinate
using \((3,4,4,5,2)\) and retain both closed halves. Unresolved boxes
fail the check. The verifier accepts 258,378 boxes at maximum depth 30.
