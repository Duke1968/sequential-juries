# Active middle exchange with the unit voter second

**Theorem.** In units of \(p=a_6\), suppose \(13/8\le C=a_7/p\le2\),
\(0<x<1,\ K_t(x/2,1)\le z<1,\ t=p^2\). Every order
\(x,1,z,C,c,d,e\) is strictly suboptimal. A fixed suffix rearrangement
followed by the interchange of \(1,z\) suffices.

Use the [previous exchange](../middle_below/unit.md) for \(C\ge7/4\).
Here \(13/8\le C\le7/4,\ t\le64/169<.379\). We use the same
four-row comparison, now combining **all three tied histories**.
A further estimate uses the same sixth ability \(d\) in two rows.

## 1. Opening

Let \(v=x/2,\ w=z,\ \delta=1-w\). Use
\[
 D(u,h)=2+tu(h-u),\quad K(u,h)=(h+u)/D(u,h),\quad
 P(u,h)=(h+u)D(u,h)/(4h),\quad g(h,u)=(h-u)_+^2/(4h).
\]
Here \(u\) is signed toward a ballot for \(K,P\), and nonnegative
for \(g\). At copying use the actual deterministic observation.
Use active formulas at equality, assigning zero mass to dissent.

In each [matched history](../middle_below/unit.md#1-setup) let
\(a,b\) be the old and new magnitudes before \(C\), \(P,Q\) the
corresponding masses conditional on the first vote, and set
\(\sigma=(b-a)/\delta,\ \pi=(P-Q)/\delta\). The masses are distinct
from the function \(P(u,h)\). Each row describes the first three votes.

| Row | \(C\) dissents | \(C\) confirms |
|---|---|---|
| \(A=+++\) | 3–1, trailer favored | stopped |
| \(D=++-\) | 3–1, leader favored | tie |
| \(B=+--\) | tie | 3–1, leader favored |
| \(E=+-+\) | tie | 3–1, leader favored |

As in the earlier proof, [signs.py](signs.py) gives
\[
 (M_{\rm new}-M_{\rm old})/\delta\ge(1-23t/20)(1+w)/16,\qquad
 0\le\pi\le(1+w)/(8w)\quad\text{on }A,B
\]
where \(M\) is the squared moment entering \(C\). The substitutions
in the [polynomial calculation](../middle_below/README.md) now use
\(t=64Z/[169(1+Z)]\), covering the endpoint by continuity. Since the
second vote confirms more often in the new order and \(A\) loses
mass, \(\pi_D\le0\).

All \(\sigma\ge0\). For dissent on vote three, the smaller second
ability lowers the input and the larger third ability increases the
output. For confirmation move the second and third abilities in
opposite directions at equal speeds as in the earlier proof. The
inner ability derivative is at most \(1/2\) on second confirmation,
and \(2/(2-.379\cdot3/4)^2\) on second dissent. The ratio of outer
input and ability derivatives is at most
\((1+tr^2)/(1-tr^2)\), with inner magnitude
\(r\le3/4\) and \(r\le1/2\) respectively. Each product is below one.

Write \(k(u)=K(-u,C),\ W(u)=(C-u)D(-u,C)\); use \(k_+,W_+\)
for the analogous confirmation quantities. Set \(k_0=k(a_B)\).
Here \(a_B\le3/4,\ a_A\le7/8\), hence
\(k_0\ge7/16,\ k(a_A)\ge3/8\). As before
\(a_A\ge a_B\ge a_E,a_D\), and \(k_0\) is the smallest old tie
magnitude. Sort the last pair to ensure \(d>e\). If \(c<d\)
and \(c\le k_0\), sort the suffix descending by
[suffix dominance](../suffix/README.md). This does not hurt the
rival, since \(c\) then copies at every tie. Thus \(c>d\) or
\(c>k_0\). Keep this suffix fixed in the two orders.

All losses below are old minus new gains in the scaled score
\(4C[(\rho-1/2)/p-C/4]\), divided by \(\delta\).

## 2. Tie continuation

Use the [previous slope argument](../middle_below/unit.md#2-slope-and-curvature-at-a-tie)
for the 3–2 continuation \(M_*(r)\) with the leader favored and the
tie gain \(G=T_c M_*-k/2\) above choosing the current favorite.
For \(0\le r<d\), on smooth pieces,
\[
 3r/(8d)\le M_*'(r)\le3r/(8d)+1/8,\qquad M_*''(r)\ge1/(4d).
\]
The only change to this step is in the
[lower slope proof](../splitseven/stronger.md#1-slope-at-a-32-tally).
With \(L=td^2,\ y=r/d\) and
\(U=2(1-Ly)^2/[2-Ly(1+y)]\),
\[
 U'/U=-2L/(1-Ly)+L(1+2y)/[2-Ly(1+y)]\ge-1 .
\]
For \(y\le1/2\) the first term alone suffices. Otherwise the
second term is at least \(L\) and \(2L/(1-L)-L<1\). The earlier
polynomial test with coefficient one therefore applies.

We need a stronger lower slope for \(M_*\). Put
\(\lambda=[1-2t/(1-t)]_+\), so \(U'/U\ge\lambda-1\).
For the lower slope the linked calculation minimizes over the final
ability at either zero extra gain or at \(e=d\). At the latter
endpoint differentiate \((1-y)(1+y)^2 U/32\). Using \(0<U\le1\)
gives
\[
 M_*'(r)-3y/8\ge
 \tfrac1{32}\min\{4y,(1-y)[1+3y-(1-\lambda)(1+y)^2]\}
 \ge\lambda y(1-y)/8 .
\]
Indeed \(1+3y-(1+y)^2=y(1-y)\) and \(1+3y\ge4y\).
The same inequality holds for the zero-gain endpoint.
In particular \(M_*'(u)\ge[3+\lambda(1-u)]u/8\) for \(0\le u\le1\)
by monotonicity of the lower expression in \(y\), including copying.

The [earlier support proof](../middle_below/unit.md#2-slope-and-curvature-at-a-tie)
gives \(G\) convex, nonnegative, nonincreasing and zero from
\(H=\max(c,d)\) onwards, with smooth curvature at least \(3/16\)
on \((0,H)\). For \(7/16\le k\le1\) we claim
\[
 -G'_+(k)\le\mu(k)=1/2-
 \frac{[3+\lambda(1-(c+k)/2)](3-t)k}{32}
 +\frac{(1-k/c)_+}{32}.
\]
This is immediate for \(k\ge c\) from \(M_*'(k)\ge3k/8\).
Otherwise let \(r,s\) be the two magnitudes after observing \(c\),
\(p=P(k,c),\,q=1-p,\ A=3+\lambda(1-r)\).
In particular \(r\le(c+k)/2,\ q|s'|\le(1-k/c)/4\).
For the one-step squared moment \(h\),
\[
 p'(r^2-s^2)/2+prr'+qss'=kh'(k^2)\ge k(3-t)/4.
\]
If \(r\le d\), the slope on \([s,r]\) is at least
\(A_*u/8\) for \(A_*=[3+\lambda(1-r/d)]/d\ge A\).
At \(s\) it is at most \(A_*s/8+1/8\). Thus
\((T_c M_*)'\ge A kh'(k^2)/8-q|s'|/8\), as required.
If \(r>d\), use slope at least \(Au/8\) on \([s,r]\) and
\(M_*'(r)=1/2\ge M_*'(s)\). Since
\(c^2-3k^2\le1-3(7/16)^2\), \(p'\le .55/c\) and
\(L=pr'+qs'=k/c-p'(r-s)\ge .45k/c\).
Then
\[
 (T_c M_*)'\ge \frac{A}{8}[kh'(k^2)-q|s'|(r-s)]+\frac L8 .
\]
Here \(L\ge q|s'|[A(r-s)-1]\) since \(r-s\le k\) and
\((1-k)(4k-1)/4\le9/64<.45(7/16)\).
This proves the claim also in this case.

## 3. Combined bound for all ties

If \(c\le k_0\) then \(d<c\) after the suffix reduction. The three
old tie gains and the leader-favored 3–1 gains vanish. Otherwise
\(H\ge c>k_0\). For \(X=B,E\) write
\[
 i_X=k(a_X),\quad j_X=k(b_X),\quad
 L_X=P_XW(a_X),\quad N_X=Q_X W(b_X).
\]
For \(X=D\) use the same definitions with \(k_+,W_+\). Put
\[
 Z(\xi)=\sum_{X=B,E,D}
 \frac{L_X(\xi-i_X)_+-N_X(\xi-j_X)_+}{\delta}.
\]
The loss on all three ties is bounded above by
\(\int_{(k_0,H]} Z\,d\nu\), with \(\nu\) the slope-increment
measure of \(G\). Indeed the corresponding hinge integral represents
\(G\) exactly at the three old inputs and bounds it below at all new
ones, by convexity and vanishing on \([H,\infty)\). The measure has
mass at most \(\mu(k_0)\) and dominates \(3/16\) times length on
\([k_0,H]\) by §2.

The inputs satisfy
\[
 j_B\le i_B=k_0\le i_E\le C/2\le i_D\le j_D,\qquad j_E\le i_E.
\]
Only \(j_E,j_D\) can cause interior downward slope jumps in
\([k_0,1]\), with \(Z(k_0)\le0\). Hence bound \(Z_*\), the nonnegative
part of the maximum, using the following evaluations.

- At \(j_E\ge k_0\) use only row \(B\), with both hinges active.
- At \(j_D\le1\) use both active expressions on \(B,E\) and the
  contribution \(L_D(j_D-i_D)/\delta\) on \(D\). At \(1\) all
  expressions are then active.
- If \(j_D>1\) evaluate at \(1\), bounding the \(D\) term by
  \(L_D\min(j_D-i_D,(1-i_D)_+)/\delta\). The same bound also holds
  for the contribution at \(j_D\) when \(j_D\le1\).

To avoid singular subtraction at \(w=1\), use the
[earlier secant rules](../midseven/README.md#5-exact-certificate)
on \(B,E\). The full \(D\) expression at \(1\) is
\[
 \pi_D W_+(a)(1-i_D)+Q_D\sigma_D
 [2C+a+b-2-t(C^2-a^2-ab-b^2)].
\]
Here \(a,b\) are the inputs on this row and the change in \(k_+\)
uses the positive-prior secant.

For a correction near \(k_0\), put
\[
 \alpha=\sum_{X=B,E}[(L_X-N_X)/\delta]_+,\qquad
 \eta=N_B(i_B-j_B)/\delta.
\]
On \([k_0,i_D]\) the \(D\) term vanishes. Row \(B\) has intercept
\(-\eta\) at \(k_0\), and the \(E\) loss is bounded by
\([(L_E-N_E)/\delta]_+(\xi-k_0)\). Hence
\(Z\le\alpha(\xi-k_0)-\eta\) there.
Take upper bounds \(u,\bar\alpha\) on \(Z_*,\alpha\) and lower bounds
\(o,\ell\ge0\) on \(\eta,\min(1,i_D)-k_0\). Put
\(L(v)=\min(\ell,(v+o)/\bar\alpha)\), omitting the second argument at
zero denominator. The joint upper bound is
\[
 \left[\mu(k_0)u-\frac3{16}L(u)(u+o-\bar\alpha L(u)/2)\right]_+ .
\]
Indeed let \(v\) be the maximum on \([k_0,H]\), which may be smaller
than \(u\). If \(v\le0\) no positive loss is possible. Otherwise any
maximizing point lies at least \(L(v)\) above \(k_0\) by the linear
bound. Hence on the first \(L(v)\) units of the integration interval
\(v-Z\ge v+o-\bar\alpha(\xi-k_0)\ge0\). This gives the displayed
bound with \(v\) replacing \(u\). It increases with \(v\) since its
inner derivative is \(\mu(k_0)-3L(v)/16>0\), using
\(\mu(k_0)\ge1/8,\ L(v)\le1-k_0\le9/16\).

## 4. The four nontied live branches

**Confirmation on \(B,E\).** Use the alternatives in
[the earlier exchange](../middle_below/unit.md#4-gains-on-the-other-histories)
with negative slope at most \(9/64+(1-k_+)/2\). Indeed \(k_+\ge13/16\)
still implies \(3k_+^2\ge c^2\), so the derivative of the dissent
probability in magnitude is at least \(-1/(2c)\).
The support calculation for the 3–1 gain \(G_L\) with the leader
favored remains valid since \(1/2-3t/4>0\).
This gain is convex, nonnegative and vanishes on \([c,\infty)\).

**Dissent on \(A\).** Let \(i=k(a_A),j=k(b_A)\). If \(i\ge c\)
all old suffix gains vanish by the sorting step. Otherwise
\(3/8\le j\le i<c\). Put \(R=K(i,c)\).
As before, use [bound (2)](../midseven/README.md#3-unanimity)
with \(1+(1+R)(1+t)^2/8\) in place of \(1+(1+t)^2/4\).
Write \(L_A\) for that upper bound and \(L_A^0\) for its first term
alone truncated below at zero. When \(d\le R\) the old gain after
voter five is zero, so \(L_A^0\) suffices.

Here are the numerical details extending the bound to \(r\ge3/8\).
For \(r<d\) set \(h=K(r,d)\). The ratio of the second term to the
first in
\[
 M_+(r)=g(d,r)+P(r,d)g(e,h)
\]
is at most \((1+r/d)(1+t)^2/8<.476\). This follows from
\(d-h=(d-r)(1+tdr)/D(r,d)\) as before. The upper bound on the sum
follows by increasing \(d\) to one in \(g(d,r)(1+r/d)\).
Also
\[
 K_v(r,d)\ge [2-.379(7/64)]/(2+.379/4)^2>.446 ,
 \qquad P_v(r,d)/P(r,d)\le1/(2r).
\]
The first uses \(r/d\ge3/8\). For the second the extra term
\(t(d-2r)/D(r,d)\) above \(1/(d+r)\) is nonpositive if \(d\le2r\);
otherwise it is below \(.19<1/(6r)\). Thus for the second term of
\(M_+\), when positive, the negative logarithmic derivative times
\(1-r\) is at least \(4(.446)/(1+t)-5/6>.455\). For the first term
it is at least two. The weighted average exceeds \(3/2\), as required.
For \(t\le1/10\), the same estimates give \(K_v>.485\), a logarithmic
bound exceeding .93 on the second term and a relative weight no more
than .3025. The weighted average then exceeds 1.74, used in place of
\(3/2\) on these boxes.

**Dissent on \(D\).** The following bound accommodates a secant
that can be negative at these ratios. Use \(a,b,P,Q,\pi,\sigma\)
on row \(D\). Put
\[
 i'=k(a),\quad j'=k(b),\quad f=(c-i')_+,\quad h=(c-j')_+,
\quad J=2C-a-b-c[2+t(C^2-a^2-ab-b^2)].
\]
Then \(j'\le i'\) and
\(W(b)(c-j')-W(a)(c-i')=\delta\sigma J\).
The gain to subtract from losses is bounded below by
\[
 U=\frac{-\pi W(b)h^2+
    P\sigma[J_+f-(-J)_+h]-2(-\Lambda)_+}{4c},
 \quad \Lambda=-\pi W(b)h+P\sigma J .
 \tag{1}
\]

To see this, first suppose \(f>0\). By convexity
\[
 G_L(i')/f\le G_L(j')/h\le G_L(0)/c\le1/(2c),
 \qquad G_L(j')/h\ge h/(4c).
\]
Here \(G_L(0)\le1/2\) since subsequent abilities do not exceed one.
The gain divided by \(\delta\) is at least
\(\Lambda G_L(j')/h\). This gives (1), since the numerator without
the last correction is at most \(\Lambda h\), and the correction
covers \(\Lambda<0\). For \(f=0\) the original gain vanishes; the new
gain divided by \(\delta\) is at least \(-\pi W(b)G_L(j')\) since
\(Q=P-\pi\delta\). This again gives (1), including \(h=0\).

For \(d>R\), add to \(U\) the bonus
\[
 U_*=\frac{[-\pi W(b)h-P\sigma(-J)_+]_+(2-2t)}{4c}
                 g(R,h/(2-2t)).
\]
Indeed this is zero unless \(h>0\). At input \(j'\), observing \(c\)
gives \(g(c,j')\); its dissent reaches voter \(d\), adding at least
\(P(-j',c)g(d,K(-j',c))\).
Hence \(G_L(j')/h\) is at least
\[
 h/(4c)+(2-2t)g(R,h/(2-2t))/(4c).
\]
The multiplier of this ratio in both cases above is at least the
bracket before truncation. Whenever that bracket is positive the
additional term is thus available. Combining the two cases on \(d\)
bounds the total loss on these two dissent branches by
\(\max(L_A^0,L_A-U_*)-U\).

## 5. Verification

Run [run.sh](run.sh) from this directory. [unit.cpp](unit.cpp)
compares the upper bounds in §§3–4 to the lower bound in §1 with a
strict inequality. If \(c\le k(a_A)\) all old gains vanish. Otherwise
intersect with \(c\ge k(a_A)\). If \(c\le k_0\), it suffices to
charge \(L_A\) alone. Use the latter shortcut only when it holds for
the whole box. On a box meeting both regimes the nonnegative joint
bound remains safe even where the old tie gains vanish.

The checker uses signed integer arithmetic with overflow traps,
rounding outward at scale \(S=2^{24}\). Use the
[earlier directed rules](../middle_below/README.md#3-reproduction)
on
\[
 0\le v\le1/2,\quad 1/2\le w\le1,\quad y=1,\quad
 0\le t\le64/169,\quad 13/8\le C\le7/4,\quad 3/8\le c\le1 .
\]
Tighten \(t\le1/C^2\) and \(w\ge K(v,1)\).
Start with six closed boxes partitioned at \(v=1/4,7/16\)
and \(t=\lfloor S/10\rfloor/S\). This last split permits the
factor 1.74 only when the upper endpoint is at most \(1/10\).
Bisect the widest coordinate after weighting widths by
\((4,3,3,5,2,2)\), retaining both closed halves. The checks pass
22,357,669 boxes at maximum depth 41. The three integer polynomial
checks cover 240, 240 and 9,504 coefficients.

The [separate diagnostics](check.py) include 180 unit-second
comparisons by exact state likelihoods and the stopped-gain formula,
including 67 suffix rearrangements and 38 copying equalities after
confirmation by \(C\). They also verify an exact example where the
secant \(J\) in §4 is negative. The sign correction in (1) is
therefore material to extending this argument.
