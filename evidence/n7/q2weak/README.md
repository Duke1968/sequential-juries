# Strongest third with a weak opener, two high suffix voters and a high fourth vote

Write \(M=a_7,\ t=M^2\) and use \(M\) units. Suppose
\[
 0<x,e\le1/2<y,c,d<1,\qquad 13/16\le w<1.
\]
Then **\((x,y,w,1,c,d,e)\) beats \((x,y,1,w,c,d,e)\) strictly**.
The comparison holds conditionally on either opening history. It allows
both orders of \(c,d\), either ordering of the weak abilities \(x,e\)
and includes copying thresholds.

Scores are \(4(\rho-1/2)/M\). Use
\(D(v,h)=2+tv(h-v),\ K(v,h)=(h+v)/D(v,h)\) and
\(P(v,h)=(h+v)D(v,h)/(4h)\).
A dot denotes new minus old divided by \(1-w\).
After votes one and two, orient the posterior favorite positively,
with lead \(m\) and magnitude \(a\). The possibilities are
\[
 m=0,\quad 0\le a\le1/2;\qquad
 m=2,\quad 1/4\le a\le K(1/4,1)\le5/8 .
\]
This follows by monotonicity of \(K\) applied to \(K(\pm x/2,y)\).
Positions three and four are active in both orders since
\(K(a,1)\le(1+a)/2\le13/16\). Boundary cases use the continuous
active formulas, including a zero probability for dissent.

## Two bounds through five

Consider the old and new path masses \(p,p'\) and magnitudes \(r,s\)
after four, for each pair \(i,j\) of confirmation or dissent signs
at votes three and four. The lead is \(g=1+j(1+im)\).
Compute the masses, magnitudes and their secants as in the
[high-fifth exchange](../third_high5/README.md#a-single-exchange-above-1316),
including \(g=4\) to account for the stopped path. Use both product
rules for secants and intersect with direct endpoint differences when
\(1-w\) is bounded away from zero.

### Bound from the fourth vote

Put \(X=a^2,\ V=tX,\ k_h=t(h^2-X)/(1-V),\ D_h=4-k_h V\).
The [moment formula](../moment/README.md#1-one-observation) gives
\(H_1=X+(1-X)(1-V)/D_1\).
The through-four dot score is
\[
 G=1-H_1/w-(1+w)L,\qquad L=\frac{4(1-V)}{D_1D_w}.
\]
For its minimum on a box use \(X_U,t_L\) and both endpoints of \(w\).

* \(G\) is concave in \(w\), since \((1+w)/D_w\) is increasing
  convex and \(H_1\) is independent of \(w\).
* \(G\) increases weakly in \(t\). Indeed \(H_1\) decreases weakly
  in \(t\), and at fixed \(X\) the logarithmic derivative of \(L\)
  is
  \[
  \frac{X}{1-V}\left[-1+(2-V)\sum_{h=1,w} k_h/D_h\right]\le0
  \]
  since \(k_h\le1\).
* \(G\) decreases in \(X\). Put \(f=k_1+k_w\).
  From \(1+w^2\ge4X\) we have \(f\ge 2V/(1-V)\). For \(t>0\),
  \[
  \frac{-L_X}{t}
   =\frac4{D_1D_w}\left[1-\sum_{h=1,w}\frac{k_h-V}{4-k_hV}\right]
   \le\frac{1-(f-2V)/4}{4-Vf}\le\frac14.
  \]
  The first bound uses \(D_1D_w\ge16-4Vf\) and convexity
  of \(k\mapsto(k-V)/(4-kV)\). At \(k=f/2\ge V\) its denominator is
  at most 4. The final inequality is precisely \(f(1-V)\ge2V\).
  Hence \(G_X\le-9/(16w)+(1+w)/4<0\) by the moment slope.
  At \(t=0\), \(L_X=0\).

To \(G\) add the weighted fifth gains \((c-r)_+^2/c\) in divided
differences over \(g\ne4\), using the secant between
\(\min(r,c)\) and \(\min(s,c)\).

### Bound from the fifth vote

Let \(J(a;h,k)\) denote the second moment after active votes \(h,k\)
from input \(a\). The [biased-prior inequality](../six_midcopy/active.md)
extends to \(a\le5/8,\ w\ge13/16\):
\[
 \frac{16[J(a;w,1)-J(a;1,w)]}{1-w^2}
 \ \ge\ F(a,t)=1-\frac{t}{4}\big[2-t+(10-4t)a^2\big].
\]
In the [integer expansion](pair.py) use exactly the cleared polynomial
of that calculation. After removing its single factor of \(w\), make
the substitutions
\[
 a^2=\frac{25u}{64(1+u)},\qquad
 w^2=\frac{169+256v}{256(1+v)},\qquad t=\frac{z}{1+z}.
\]
All 2,250 nonzero coefficients are positive. This proves the inequality
for nonnegative parameters and by continuity at the limiting endpoints.
Evaluate \(F\) at the upper endpoints of \(a,t\) since it decreases
weakly in each.

A hypothetical fifth gain \((c-r)^2/c\) at every history would give
a through-five score \(c+J(a;1,w)/c\) on the old order, and the
analogous expression with \(w,1\) on the new. Subtract the
weighted correction \(\phi(r)/c\), where \(\phi(r)=(r-c)^2\) for
\(g=4\) and \(\phi(r)=(r-c)_+^2\) otherwise. Only fourth confirmations
can require a correction, since a dissent leaves at most \(1/2\).
The second lower bound for the through-five dot score is
\[
 \frac{(1+w)F(a,t)/16-\sum_{i,j}\dot{(p\phi(r))}}{c}.
\]
For the positive part, include zero in its secant interval at a
possible crossing. Take the better of the two through-five lower
bounds.

## Propagating a possible fifth copy

On a live path put \(u=\min(r,c),v=\min(s,c)\). The fifth sign
probabilities use \(P(\pm u,c)\), with the new probabilities at \(v\).
On dissent use magnitude \(K(-u,c)\), including zero at zero mass.
On confirmation the magnitude is
\(K(u,c)+r-u\). This preserves the actual bias on copying. The higher
sixth voter may still be active when \(c<d\).
The confirmation secant is
\[
 \dot r+(\kappa-1)\dot u,\qquad
 \kappa=\frac{1-t\,\overline K(c-u-v)}{(D(u,c)+D(v,c))/2},
 \quad \overline K=\frac{K(u,c)+K(v,c)}2 .
\]
At a possible crossing, bound it by \(\dot r\) times the hull of
\(1,\kappa\) because \(\dot u\) lies between zero and \(\dot r\).
A history on which both magnitudes already exceed both remaining
high abilities contributes zero. Omit any fifth sign deciding the
majority.

For the last two gains use the
[conditional tangent bound](../third_high5/README.md#eliminating-the-last-ability)
at the old magnitude. Its convexity and monotonicity hold for
[confirmation](../sorted_three/positive.md) and
[dissent](../sorted_three/slopes.md) with \(e\le d\) even for \(d>1/2\).
There the last term is \(C(e/d)b^2-Fb\), with
\(q=K(\sigma V,d)/d,\ b=(1-dq/e)_+\) at incoming magnitude \(V<d\).
Now use \(e/d\le1/(2d)\), \(b\le B=(1-2dq)_+\).
When the lower endpoint \(C_L\le0\), take
\(\min(0,C_L B^2/(2d)-F_U B)\) by concavity. For \(C_L>0,F_U>0\)
use \(\max(-F_U B,-F_U^2/(4C_L q+F_U))\), and for
\(C_L>0,F_U\le0\) use zero. Include zero for possible sixth copying.

## Reproduction

Run `sh n7/q2weak/run.sh` in a SymPy environment.
The [verifier](verify.cpp) uses the opening ranges above,
\(w\in[13/16,1],\ c,d\in[1/2,1],\ t\in[0,1]\).
For agreement intersect \(a\le K(1/4,1)\) at the lower \(t\)
endpoint. Use outward rounding on the \(2^{-24}\) grid with signed
overflow traps. Split a longest weighted side of \((a,w,c,d,t)\)
using weights \((5,4,5,3,2)\), including the midpoint in both
children. Accept only a strictly positive lower bound. Resource limits
abort on unresolved boxes.

| Lead | Visits | Strict leaves | Maximum depth |
| --- | ---: | ---: | ---: |
| 0 | 1,679,663 | 839,832 | 28 |
| 2 | 7,943,199 | 3,971,600 | 34 |

The [independent audit](check.py) uses joint likelihoods and exact
signal integrals to test conditional margins at 480 profiles, including
130 constructed copying thresholds and 264 increasing high suffix
pairs. These samples are diagnostics. The proof depends on the
polynomial expansion and the interval traversals.

