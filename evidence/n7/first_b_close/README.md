# First–sixth exchange down to \(13/8\) with the intermediate voter fifth

**Theorem.** In units of \(p=a_6\), let \(t=p^2\),
\(13/8\le C=a_7/p\le7/4\), \(0<a<b<c<y<1\), \(0<x<c\). Suppose
\[
 b>k_*:=K_t(-K_t(K_t(-x/2,y),1),C)
\]
and either \(x<b\) or \(b\le x,\ b/c\ge17/20\). Then
\[
 \rho(c,y,1,C,b,x,a)>\rho(x,y,1,C,b,c,a)
\]
for the full seven-voter objective, including when \(x<a\).
Multiply the displayed lists by \(p\) to obtain physical abilities.
This extends the [earlier exchange](../first_b_below/README.md).
It uses two interval traversals.

Use the notation of that proof. In particular
\[
 D_t(v,d)=2+tv(d-v),\quad K_t(v,d)=(d+v)/D_t(v,d),\quad
 P_t(v,d)=(d+v)D_t(v,d)/(4d)
\]
on informative ballots. At equality use deterministic copying.
The smallest posterior magnitude on a tie after vote four is still
\(k_*\). Confirmation by \(C\) gives at least \(C/2\), while dissent
on a tie requires a split followed by the third voter. The maximum
magnitude after this split is attained on confirmation and is at most
\(3/4\). Hence \(k_*\ge7/16\). At \(b\le k_*\) use
[copying dominance](../suffix/README.md) to place \(c\) fifth.
The theorem makes a strict comparison only in the complementary case.

## 1. Bounds common to both traversals

Let \(X=x/c,\ \beta=b/c,\ \delta=c-x,\ T=tc^2\).
For the scaled objective \(4C[(\rho-1/2)/p-C/4]\), divide the change
by \(c\delta\). The contribution before the last three voters is
the change of the expected squared magnitude entering \(C\).
Its lower bound in these units is
\[
 B=\frac{(1+X)(3-ty^2)(3-t)}{64}.
\]
Apply the [moment derivative](../sixend/README.md#1-value-through-five-observations)
using separate active squared-input slopes \((3-ty^2)/4\) and
\((3-t)/4\). Indeed, with \(U=K_t(x/2,y),\,m=K_t(-x/2,y)\) and
\(q=P_t(x/2,y)\), the squared moment is
\(qH(U^2)+(1-q)H(m^2)\) with \(H\) the unit voter's
[convex one-step moment](../moment/README.md).
Differentiate with respect to \(x^2\). Replace the secant of \(H\)
and the slope at \(U^2\) by \(H'(m^2)\), lowering only nonnegative
terms. The result is \(H'(m^2)\) times the derivative of the
second moment after voter two, at least \((3-ty^2)/16\).
Integrate from \(x^2\) to \(c^2\). All three votes are active
throughout this interpolation.

Compute the remaining losses as in
[§§1–3 of the earlier proof](../first_b_below/README.md#1-pairing-histories-on-both-signs-at-vote-four).
These are old minus new contributions. Keep both signs at \(C\),
omitting only the settled unanimity. In particular a confirmation
by \(C\) need not produce copying. For \(k<c\) retain the signed
fifth loss \(L_5\) with its exact clipping secant. At a 3–1 tally
retain only a fifth vote for the trailer, followed by confirmation.
At 2–2 retain either fifth sign, followed by dissent. In the earlier
notation the retained sixth sign is \(i=-eI\).
Concretely, on fourth dissent and \(I=+\) use \(l=j,i=+\).
On fourth confirmation and \(I=-\) use \(l=-,i=+\), as only fifth
dissent can keep the trailer alive. In both tie rows use either
\(l\) and \(i=-\). If \(k\ge c\) all old gains vanish, so zero suffices. At an uncertain
cut include zero among the alternatives as in §2 below.

Only the following derivative changes are needed for the new range.
For an ability \(d\le1\) and \(|v|\le d\),
\[
 0\le K_{t,v}(v,d)\le13/16.
\]
On negative inputs \(K_{t,v}\le1/D_t\le169/210\), using
\(t\le64/169\). On positive inputs \(K_{t,v}\le(1+t)/2\).
For voter four the derivative is at most \(1/2\) since
\(3(7/8)^2<(13/8)^2\). The fifth update including copying is
1-Lipschitz, hence \(|\gamma|\le(13/16)^2/4\) for the retained
post-fifth secant. Thus on an informative sixth vote the earlier
comparison of the two sixth outputs uses
\[
 R_0=\frac{2(1-T)}{(2+T/4)^2}-\frac{13}{16}|\gamma|>0.
\]
Use the larger of this bound and the exact active secant there.
The earlier copying argument is unchanged. On a possible confirming
copy use \(R=0\), and on a dissenting copy the new mass is zero.
In particular every nonzero new retained weight has output magnitude
no larger than the matched old one.

For \(x<b\), [bca.cpp](bca.cpp) now checks the original sufficient
condition \(\sum L_5+\sum[L_6+L_7]_+< B\).
The high-ratio case uses one further estimate.

## 2. Retaining negative seventh losses

[high.cpp](high.cpp) treats \(b\le x,\ \beta\ge17/20\). Put \(A=a/c,\ \alpha=4\beta/5\).
Use the same side of \(A=\alpha\) on all histories. With the
[earlier quantities](../first_b_below/README.md#3-comparing-the-final-pair), put
\[
 H_z=(z-h/c)_+,\quad U=mL+fQ,\quad V=nQR,\quad F=(1-X)R,\quad
 N(H)=UH^2-V(2H+F).
\]
Here \(h\) is the old sixth magnitude, \(m,n\) the two weights after
five, \(Q\) the new retained sixth probability and \(L\) the normalized
old minus new sixth probability. Upper bounds on \(U\) and lower
bounds on the nonnegative \(R\) suffice.

On \(A\le\alpha\), positive seventh losses increase with \(A\).
Use the prior estimate at \(\alpha\), namely
\[
 E(\alpha)=\min\left\{
 \frac{mP_6H_\alpha^2}{\alpha(1-X)},
 \frac{[N(H_\alpha)]_+}{\alpha}\right\}.
\]
Sum the positive parts of \(L_6+E(\alpha)\).

On \(A\ge\alpha\), use \(E(\beta)\) unless the following bound
improves it. If \(\alpha>h/c\), the signed seventh loss is at most
\(N(H_A)/A\). Indeed the old gain uses \(H_A^2\) and the new gap
is at least \(H_A+F\) whenever its weight is positive. For \(U\ge0\)
the quadratic is convex, and for \(U\le0\) it is nonincreasing
on \(H\ge0\). Thus \(G=\max\{N(H_\alpha),N(H_\beta)\}\) is an
upper bound on the numerator. Whenever \(G<0\), replace \(E(\beta)\)
by \(G/\beta\), using \(A\le\beta\). The program requires both
\(\alpha>h/c\) and \(G<0\) throughout the box for this replacement.

On this side add the sixth loss before truncating. Retain the signed
total when the old branch is certain to exist with \(k<c,\ r<c\)
and either a confirming fifth vote or \(k<b\). Here \(r\) is the old
fifth magnitude. Otherwise include zero as an alternative. Indeed
\(r\ge c\) makes both remaining old gains vanish, and a fifth dissent
when \(k\ge b\) has zero mass. Skip such a branch when certain in
either verifier. The final high-ratio test adds the common fifth losses
to the larger of the two sums, requiring a result strictly below \(B\).

## 3. Coverage and reproduction

Run `sh n7/first_b_close/run.sh` from the repository root. Both
programs use the earlier outward rounding at \(2^{-24}\), overflow
traps, monotone endpoint evaluations and exact product secants.
They upper bound any lost old branch with zero if the corresponding
old gain is absent. They divide by \(1-X\) directly only when
its lower bound is positive. They bisect a widest weighted
coordinate, keeping both closed halves. Failure to resolve a box,
a failed arithmetic guard or an exhausted visit limit stops the proof.

* **First traversal.** Use \((X,y,\beta,c,t,C)\) with
  \(0\le X\le\beta,\ 7/16\le y,c,\beta\le1,\ c\le y,\)
  \(0\le t\le64/169,\ 13/8\le C\le7/4\). Intersect with
  \(tC^2\le1\) and \(\beta c>k_*\), tightening both \(\beta,c\)
  by outer bounds. The weights are \(5,3,5,8,3,3\).
* **High traversal.** Measure all abilities in units of \(pc\).
  The coordinates are now \((X,Y,\beta,Z,T,D)\) with
  \(Y=y/c,\ Z=1/c,\ T=tc^2,\ D=C/c\). In this paragraph \(D\)
  denotes the fourth ability.
  The code uses these coordinates as `X,y,beta,Z,t,C`,
  respectively, and sets the sixth ability to one. All ratios in
  the secant formulas agree with the original normalization.
  In particular \(ty^2=TY^2,\ t=TZ^2\) in the formula for \(B\).

  Since \(c>7/16\), use \(1\le Y\le Z\le16/7\),
  \(13Z/8\le D\le7Z/4\le4\) and \(0\le T\le1/D^2\).
  The input arrays split \([13/8,4]\) at \(15/8,17/8,5/2,25/8\)
  and \([17/20,1]\) for \(\beta\) at \(9/10\), rounding the latter
  cut down to the grid on both sides. Start \(X\) at each lower
  \(\beta\) endpoint and retain \(\beta\le X\le1\). Intersect with
  \(\beta>k_*/c\) using the same update in the new units.
  Weights are \(7,3,4,3,5,4\).

The separate [diagnostics](check.py) passed 220 rational exchanges by
two independent score calculations, including 12 fifth-vote threshold
equalities and 40 cases with \(\beta=17/20\) in the high-ratio range.
