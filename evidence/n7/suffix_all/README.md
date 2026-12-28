# Two full-domain exclusions for the final three votes

Fix any ordered prefix of four voters. Write the unused physical
abilities as \(a_0<b_0<c_0\). Divide magnitudes and abilities by
\(c_0\), set \(a=a_0/c_0,\ b=b_0/c_0,\ t=c_0^2\), and abbreviate
\[
 A=a1b,\qquad B=b1a,\qquad E=1ba .
\]
Last-pair sorting leaves precisely these three representatives.

**Theorem.** For every \(0<a<b<1,\ 0<t<1\):

1. On a tie after four ballots with absolute bias \(r<a\), \(B\)
   beats \(A\) strictly. On any 3–1 history favoring the leader,
   \(B\) is at least as good as \(A\).
2. If \(15b\ge7a+8\), then \(E\) weakly dominates \(A\) on every
   history, strictly wherever \(a\) is informative on a live history.
   The fraction \(8/15\) in \((b-a)/(1-a)\ge8/15\) is sharp for
   this uniform \(E\) versus \(A\) comparison.

The proof is computer-assisted. The 3–1 claims are analytical.

**Implication for optimal orders.** An optimal \(A\) with \(a\)
informative somewhere requires **all** of the following:

* \(15b<7a+8\) and a positive-mass tied history with \(r<a\).
* A positive-mass history of at least one of the following kinds:
  a 3–1 tally favoring the trailer at magnitude below \(b\), or
  a 2–2 tally with \(a\le r<1\) satisfying
  \[
    P(-r,1)g(b,K(-r,1))>F_b(r)/4 .                         \tag{1}
  \]

Here
\[
 D(v,d)=2+tv(d-v),\quad K(v,d)=(v+d)/D(v,d),\quad
 P(v,d)=(v+d)D(v,d)/(4d),\quad g(d,v)=(d-v)_+^2/(4d).
\]
Use \(P,K\) on active inputs. At \(|v|\ge d\) copy the favorite,
including equality. Set \(F_d(r)=0\) for \(r\ge d\) and otherwise
\[
 F_d(r)=\frac{(d^2-r^2)(1-tr^2)^2}{(2-tr^2)^2-t^2r^2d^2}.
\]

Indeed, without an informative tie,
[descending dominance](../suffix/README.md) gives \(E\ge A\)
everywhere and strict comparison wherever \(a\) can learn. On a
copying tie with \(r<1\), relative to observing just the unit voter,
\(A\) gains the left side of (1) and \(B\) gains at least the right
side from the first two observations by the one-step moment formula.
At \(r\ge1\) all copy. On a trailer-favored 3–1 tally with bias at
least \(b\), either smaller voter copies first and a confirmation by
the unit voter forces the last copy. Hence \(A=B\) there. In the
absence of both listed kinds, part 1 gives a strict gain for the same
fixed \(B\) over the whole prefix.

## 1. Leader-favored 3–1 comparison

The gain over choosing the leader is the probability of three trailer
votes times their final posterior magnitude, in normalized units.
If \(a\) copies, \(A\) cannot change the verdict. Otherwise let
\(d<a\) be the magnitude toward the leader. Move the first ability
\(x\) from \(a\) to \(b\), decreasing the last \(w=a+b-x\).
The gain is
\[
 P(-d,x)\,\Psi(j,w),\quad
 j=K(-d,x),\quad \Psi(j,w)=P(j,1)[s+g(w,s)],\quad s=K(j,1).
\]
The first probability increases weakly. Also
\(dj/dx=2(1-td^2)/D(-d,x)^2\ge1/2\) since
\(D(-d,x)\le2(1-td^2)\). The function \(s+g(w,s)\) has slope
at least \(1/2\) and nonnegative tangent intercept. Differentiating
\(P(j,1)s=(1+j)^2/4\) therefore gives
\(\Psi_j\ge(1+j)/4\). Since \(s\ge1/2,\ D(j,1)\le9/4\),
\(\Psi_w\le3P(j,1)/16\le27(1+j)/256<(1+j)/8\).
Consequently \(B>A\) when \(a>d\).

## 2. Informative ties and the coefficient certificates

Suppose \(0\le r<a\). For suffix \(ijk\) with its first two voters
active on both branches, the first gain is \(g(i,r)\).
For each \(v=\pm r\) put
\[
 s=i+v,\quad D=D(v,i),\quad R=jD-s,\quad
 E=2D^2-ts(jD+s).
\]
In this section \(E\) in a formula denotes the denominator factor.
Conditional on that first sign the magnitude is \(s/D\), and on
subsequent dissent the input to the final voter is \(DR/E\).
Voter seven acts only on this dissent. With \(k\ge DR/E\), the two
remaining gains multiplied by the first sign probability and by
\(64ab=64ijk\) sum to
\[
 \frac{sR(kE+DR)^2}{D^2 E}.
\]
This follows from \(4L+(V-L)^2/V=(V+L)^2/V\) with
\(L=R/D,\ V=kE/D^2\). For a lower bound omitting voter seven the
corresponding term is \(4ksR^2/D\), valid regardless of copying.
These formulas are continuous at a zero-mass branch.

Write \(N_{ijk}/U_{ijk}\) for the sum of the two fractions,
taking the product of their denominators. Use the following tests.

* **Swap.** For \(a\ge1/2\), both \(A,B\) use the full fractions,
  since dissent leaves magnitude at most \(1/2\).
  The numerator of the scaled advantage of \(B\) is
  \[
  16(b-a)(ab-r^2)U_B U_A+N_B U_A-N_A U_B.
  \]
* **Full.** For \(b\ge a+8(1-a)/15\) and \(b\le a+1/2\),
  both \(A,E\) use the full fractions. Indeed \(b>(1+a)/2\),
  so the second voter of \(E\) always learns. The smallest input to
  that voter is at least \(d=(1-a)/2\). Its dissent leaves at most
  \(K(-d,b)\le a\), because
  \(a[2-td(b+d)]-b+d\ge a^2(1+a)/4\) by \(b\le a+1/2\).
  The numerator for \(E\) against \(A\) is
  \[
  16b(1-a)(a-r^2)U_E U_A+N_E U_A-N_A U_E.
  \]
* **Short.** For \(b\ge a+1/2\) use the last test omitting only
  the final gain of \(E\). Here \(a<1/2\) and \(b>1/2\).

[coefficients.py](coefficients.py) proves all three numerators
positive. Substitute \(r=ay\), \(b=q+a(1-q)\) except for Short,
where \(b=q+2a(1-q)\). The table gives enclosing rectangles and
degree bounds in \((a,q,y,t)\), with \(0\le y,t\le1\).

| Test | \(a\) | \(q\) | Degrees | Coefficients |
|---|---|---|---|---:|
| Swap | \([1/2,1]\) | \([0,1]\) | \(40,10,36,18\) | 317,053 |
| Full | \([0,1]\) | \([8/15,1]\) | \(40,5,36,18\) | 172,938 |
| Short | \([0,1/2]\) | \([1/2,1]\) | \(30,4,27,11\) | 52,080 |

To verify the bounds, ignoring \(q\), the degrees of \(D,R,E\)
are at most \((2,2,1),(3,2,1),(4,4,2)\). The full one-sign numerator
and denominator therefore have degrees at most \((14,11,5)\) and
\((8,8,4)\), the shortened ones \((8,5,2)\) and \((2,2,1)\).
In \(q\), the numerator and denominator of the sum have degrees at
most \(2,0\) for \(A\), \(10,8\) for \(B\), \(4,2\) for \(E\)
and \(2,0\) for shortened \(E\).

The program recovers each integer polynomial by tensor interpolation
at consecutive integers starting at zero. Along each axis the
Newton coefficients are forward differences divided by factorials.
Only the cleared polynomials are evaluated outside the domain.
Divide Full and Swap by \(1-a\), and Swap also by \(q\), checking
exact divisibility. For each interval \([u/d,v/d]\) replace the
variable by \((u+vZ)/(d(1+Z))\) and multiply by
\([d(1+Z)]^{\text{degree bound}}\). All coefficients are nonnegative.
A positive coefficient using the \(a\) variable alone suffices in
the strict interior of its interval, even at \(q\) or \(y\) zero
in transformed coordinates. For Swap the constant is positive too.
This proves the informative-tie claims in these ranges. Part 2
on all other histories follows from [suffix dominance](../suffix/README.md).

## 3. The remaining swap cases

Take \(a<1/2\). The gain of suffix \(i1k\) over observing just
the unit voter equals \(F_i(r)/4\) plus its expected final gain.
The latter is at most \(k^2/27\) by the
[conditional bound](../suffix/README.md#a-sufficient-comparison-from-the-first-four-votes).
When \(b\le1/3\) both final ballots copy, since dissent by the unit
voter leaves at least \((1-b)/2\). If \(a\le1/8,\ b\ge1/3\),
then
\[
 \frac{F_b-F_a}4
 \ge (b^2-a^2)\frac{(1-1/64)^2}{16} > b^2/27 .
\]
Indeed \(F_i=(i^2-r^2)\) times an increasing factor.
In both cases this proves \(B>A\).

For the rest let \(\delta=b-a\), and for each \(v=\pm r\) put
\(x=K(v,a),\ y=K(v,b),\ z=K(-x,1),\ z'=K(-y,1)\).
Let \(Q_A=P(v,a)P(-x,1)\), \(Q_B=P(v,b)P(-y,1)\).
Use the secants
\[
\begin{aligned}
 k&=(y-x)/\delta=2(1-tr^2)/[D(v,a)D(v,b)],\\
 Z&=(z-z')/\delta=k[2-t(1+x+y-xy)]/[D(-x,1)D(-y,1)],\\
 J&=(Q_A-Q_B)/\delta\\
 &=v[2-t(ab+r^2)]P(-x,1)/(4ab)
    +P(v,b)k[2+t(1-x^2-xy-y^2)]/4 .
\end{aligned}
\]
Set \(A_0=(b-z)_+,\ B_0=(a-z')_+,\ L=(1-Z)_+\).
Since \(A_0-B_0\le\delta L\), the old minus new seventh gain
on this path divided by \(\delta\) is at most
\[
 \frac{JA_0^2+Q_B[L(A_0+B_0)-B_0^2/a]}{4b}
 \le\frac{JA_0^2+Q_B L(A_0+aL/4)}{4b}.
\]
When \(z\ge b\) use zero instead. The [interval checker](clipped.cpp)
proves the sum of both upper bounds strictly below
\[
 \frac{F_b-F_a}{4\delta}=
 \frac{(a+b)(1-tr^2)^3}
 {[(2-tr^2)^2-t^2r^2a^2][(2-tr^2)^2-t^2r^2b^2]} .
\]
Use \(a\in[1/8,1/2],\, b\in[1/3,1],\, r\in[0,1/2],\, t\in[0,1]\)
intersected with \(r\le a\le b\). The checker uses the shared
[directed integers](../suffix_ordered/verify.cpp) at scale \(2^{24}\),
rounding the left endpoint \(1/3\) down. Confirmation probability
increases with magnitude and scale and decreases with ability.
Confirmation magnitude increases with prior and ability and decreases
with scale. Dissent magnitude decreases with prior and increases with
ability and scale. Clip an uncertain upper confirmation probability
to one and a lower dissent magnitude to zero where the prior may
exceed the ability. Split the widest coordinate after weighting by
\(4,3,5,1\), retaining both closed halves. The check accepts 4,991
boxes at depth at most 16.

## 4. Sharpness and examples

At the limiting tie \(r=t=0\) with \(a>1/2\) and \(b=a+q(1-a)\),
the scaled difference \(32ab[V(E)-V(A)]\) is
\[
 2a[(2b-1)^2-a^2b]+(b-1/2)(2a-b+1/2)^2
       -a(1-a/2)(2b-1+a/2)^2.
\]
Its ratio to \(1-a\) tends to \((15q-8)/4\) as \(a\) tends to one.
Thus any \(0<q<8/15\) permits \(A>E\).

This limit also occurs for a fixed-prefix comparison within the
strict domain. Use the physical prefix
\[
 1/5,\quad 2/5,\quad 4/5,\quad s+c_0^2,\qquad
 s=K_1(K_1(-1/10,2/5),4/5)
\]
and physical suffix abilities \(c_0(a,b,1)\) for sufficiently small
\(c_0>0\). Here \(K_1\) uses physical units. Of the four magnitudes
before vote four only the split followed by confirmation has
magnitude \(s\). The other confirmation is larger and the two dissent
magnitudes are smaller. Thus only \(+--+\) and its reflection can
have magnitudes tending to zero after vote four. They are live ties
with normalized magnitude \(c_0/[2-s(2s+c_0^2)]\); all other paths
force copying throughout the suffix. Their positive mass preserves
the strict comparison for small \(c_0\). This establishes sharpness
for the pairwise dominance statement. It does not assert global
optimality of the constructed orders.

Run `sh n7/suffix_all/run.sh`. The separate
[diagnostics](check.py) cover 324 rational informative ties, including
129 cases of \(15b=7a+8\), and two prefixes with all six completions.
At \(a=.999,q=.53,c_0=.0001\) the example gives \(B>A>E\).
For prefix \((2372,3090,2100,2068)\) with remaining set
\((497,740,1179)\), all divided by 10,000, \(A\) beats every other
completion by more than \(1/200000\). This second comparison shows
why the two exclusions alone do not decide the full problem.
