# Sorting the fifth and sixth voters after an increasing high triple

Let $M$ be the largest ability. In units of $M$, suppose
$$
 1/2<x<y<z<1,\qquad 1/2<c<d<1,\qquad 0<e<c .
$$
Then
$$
 \rho(x,y,z,1,d,c,e)>\rho(x,y,z,1,c,d,e).
$$
No rank comparison between the opening and the suffix is required.
In particular this excludes $2356140$, $2456130$ and $3456120$
under these hypotheses. It removes 20 words when all abilities exceed
$M/2$, and 10 with a single weak voter. The comparison keeps the entire
opening fixed, including on histories with copying.

## All histories after four votes

Put $t=M^2$ and use
$$
 D(s,h)=2+ts(h-s),\qquad K(s,h)=(h+s)/D(s,h),\qquad
 P(s,h)=(h+s)D(s,h)/(4h).
$$
For a current favorite with normalized magnitude $u$ and signed lead
$m$, a vote with sign $i$ (confirmation $+1$, dissent $-1$) has probability
$P(iu,h)$, resulting magnitude $K(iu,h)$ and new favorite's lead $1+im$.
These active formulas apply through vote four. After the first vote
the magnitude is $x/2<y$, after two it is at most $3y/4<z$, and after
three at most $z<1$.

Reflect the first vote to plus. Condition on both second signs giving
$m=2,0$, then both signs $i,j$ at votes three and four. The new lead
is $g=1+j(1+im)$. For each resulting magnitude $r$, bound the conditional
advantage in units $4/[M(d-c)]$. Put $w=r/d$, $b=c/d$, $a=e/d$ and
$\theta=td^2$. Use the following tests.

* Lead $4$ is decided. Lead $-2$ uses `F(w,b,θ,+1)` because the favorite trails.
* Lead $2$ uses `F(w,b,θ,−1)`. The implementation can drop this
  nonnegative term, by [sorting on 3–1](../suffix/README.md). It does so
  unless $r<d$ and $\theta w^2<7/8$ hold throughout the box.
* Lead $0$ uses `T(w,b,θ,b)` below the threshold $r=c$. At and above
  the threshold zero is valid by [sorting on a copying tie](../suffix/README.md).
  Include the smaller lower bound at a crossing. This counts **all three**
  ties, including the tie after the two opening votes agree and are followed by two opposite votes.
  The verifier bisects without accepting if the active-tie calculation
  would use an upper bound on $\theta w^2$ exceeding $2/3$.

Magnitudes divided by $d$ are capped at one, since the entire suffix
copies for $r\ge d$. Combine child bounds by the conditional
probabilities at each vertex, in reverse chronological order. The
acceptance test requires the resulting lower endpoint to be positive.

## Conditional estimates at high ability

Use [the same functions](../v3b0/suffix.hpp) as in
[the earlier conditional comparison](../v3b0/suffix.md). Its original
range had $\theta b^2\le1/4$. Here $\theta$ may go up to one. The
following checks justify carrying over the conditional inequalities.

Use $D,K,P$ in suffix units with $\theta$ replacing $t$ and
$\delta=1-b>0$. For signed input $s$ with $|s|\le b$ write
$k=K(s,1)$, $v=K(s,b)$, $p=P(s,1)$ and $q=P(s,b)$. The [two secants](../v3late/README.md#conditional-secants)
for changes in ability and incoming magnitude are exact identities.
In particular $k-v=2\delta(1-\theta s^2)/(D(s,1)D(s,b))\ge0$.
The clipped second vote subtracts $p(k-b)_+^2/(b\delta)$ from the
unclipped comparison. Since $k-s=(1-s)(1-\theta s^2)/D(s,1)$,
$$
 \frac{(k-b)_+}{\delta}\le\frac{1-\theta s^2}{D(s,1)} .
$$
Indeed $(k-b)/(1-b)$ decreases in $b$ for fixed $k\le1$ and $b\ge s$.

**Lead of two.** Orient $s$ toward the trailer. With
$G(a,u)=(a-u)_+^2/a$ and $P_*,Q_*$ the probability and normalized
bias mass of two trailer votes, the gain over always electing the
leader is $4Q_*+P_*G(a,Q_*/P_*)$ in units $4/(Md)$. The
[two-vote identity](../suffix/README.md#two-consecutive-votes-against-the-leader)
for $4Q_*$ and monotonicity of both masses hold over the full
physical range. When $k\ge b$, the old output $K(v,1)\ge k$ by
$v\ge s$, so the last vote gives no gain for either order.
Otherwise use convexity in the magnitude and $a\le b$ to allow a loss
of at most
$$
 2qP(v,1)(1-K(v,1)/b)_+
 \big(K(k,b)-K(v,1)\big)_+/\delta .
$$
This gives the [signed estimate](../v3late/README.md#three-votes-against-one)
including truncation below by zero. For $s\le-b$ keep only the sorted
bias-mass gain. For $s\ge b$ zero suffices.

**Ties.** The [through-six moment identity](../v3late/README.md#ties)
and clipping corrections are algebraic for $\theta\le1$. In the
terminal correction formula the extrapolated confirmation probability
$P(k,b)$ is at least one for $k\ge b$ since
$2-\theta k(k+b)\ge0$. Thus the bound $\alpha$ on the old minus new
mass secant in that calculation stays valid when the sorted second
vote copies. On an active second dissent, the old magnitude
$u=K(-v,1)$ exceeds or equals the new $u'=K(-k,b)$ by monotonicity.
Consequently
$$
 G(a,u')-G(a,u)\ge 2(u-u')\left(1-\frac{u+u'}{2a}\right)_+.
$$
This follows by subtracting squares for $a\ge u$ and dropping a
squared negative part otherwise. The same nonnegative coefficients,
optional supporting tangent in $a$ for $\alpha<0$, and
[piecewise concave minimization](../v3b0/suffix.md) therefore apply.
The endpoint $b$, zero and the four capped knots suffice to bound
the terminal correction for all $0<a\le b$ together. No step requires
$\theta b^2\le1/4$. The numerical guard on $\theta w^2$ keeps both
moment denominators positive.

## Verification

Run `sh n7/secondhigh7/run.sh` at the repository root. Append $j$
for a single panel. The [verifier](verify.cpp) uses directed integer
intervals on the $2^{-26}$ grid with signed overflow traps.
Start with $x,y,z,b,d\in[1/2,1]$, $t\in[0,1]$. Panel $j$ restricts
$j\le 8b\le j+1$. Intersect with the opening order, $b<1$ and the
necessary bounds $d\ge1/(2b_U)$ and $b\ge1/(2d_U)$. Bisect a
longest side using weights $(1,2,4,6,10,3)$ in the indicated order,
including the shared endpoint in each child. Resource guards abort
the proof if exhausted.

| Panel | Visits | Depth |
|---:|---:|---:|
| 4 | 2,631 | 15 |
| 5 | 31,919 | 20 |
| 6 | 373,819 | 28 |
| 7 | 23,266,433 | 40 |
| Total | 23,674,802 | 40 |

The [independent checks](check.py) use exact joint likelihoods for
840 full comparisons and 2,520 conditional comparisons including
large physical abilities and nearly equal fifth and sixth voters.
The proof uses the exhaustive interval traversals.
