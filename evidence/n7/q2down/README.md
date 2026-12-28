# Two weak voters, with $y,c<z$

Normalize by $M=a_7$ and let $t=M^2$. No strict profile has a maximizing order
$$
 A=(x,y,z,1,c,d,e),\qquad
 0<x,e\le\tfrac12<y,z,c,d<1,\qquad y,c<z.
$$
If $\max(z,d)\le8/13$, the [four-order theorem](../four_close/README.md)
excludes either weak opener. The following interval proof treats $\max(z,d)\ge8/13$,
including either order of $x,e$ and either order of $c,d$.

## Score comparisons

Use $F=4(\rho-1/2)/M$. [The verifier](verify.cpp) tries two tests.

* Bound the secant for $B=(d,y,z,1,c,x,e)$ below as explained next. Require strict positivity.
* Sort the high abilities $y,z,c,d$ as $a<b<f<h$. Apply the
  [direct and centered tests](../q2promote/README.md#regions-and-rivals) of
  [q2p::accept](../q2promote/high.cpp) for the six-vote prefixes
  $(b,f,h,1,a,x)$, $(a,f,h,1,b,x)$ and $(a,b,h,1,f,x)$, appending $e$.
  The incumbent uses $e=1/2$ as an upper bound. A successful test certifies
  a strictly superior prefix score. Only the sorted index map changes.
  Indeed, the incumbent has active first four votes by $x/2<y<z$,
  $K(\pm x/2,y)\le y$, and $K(\pm v,z)\le z$ for $v\le z$.
  Its fifth copy may leave sixth gains, included by the full recursion.
  Each rival uses increasing opening abilities. The centered tests hold each
  permutation fixed over its box.

## First–sixth exchange

In [first.hpp](first.hpp) write $\delta=d-x>0$, with a dot for $(B-A)/\delta$
on corresponding quantities. Use the notation, weighted secant rules and
[hypothetical through-five calculation](../q3up/exchange.md) of the earlier
exchange. Its opening hypotheses here follow from $d/2\le1/2<y<z$. The
hypothetical score is $c+\mathbb E[M_1(R^2)]/c$ for magnitude $R$ after
three votes. The fourth dissent has magnitude at most $1/2<c$. Subtract
the weighted secant of $(k-c)^2/c$ at unanimity and $(k-c)_+^2/c$ at other
fourth confirmations, $k$ being the fourth output magnitude. This calculation
does not use $c\ge z$ or $c\ge d$.

Independently, the true score through four equals $1+\mathbb E[M_z(v^2)]$
for $v$ after vote two. Indeed, at magnitude $R$ after vote three the
strongest voter gives $2\mathbb E[V_4\mid R]=1+R^2$. The constant cancels
in the secant. Use $m_h(v)=M'_h(v^2)$ and $\alpha_h=m_h(0)$.
By the [moment bound](../q3down/README.md#a-quantitative-moment-inequality), $M_h''\ge9t/32$ on the active
range. Thus $A_z(v)=M_z(v^2)-\alpha_z v^2$ is even convex and
$A'_z(v)\ge D(v)=9tv^3/16$ for $v\ge0$. In the earlier
[two-support estimate](../q3up/exchange.md#a-hypothetical-score-through-five)
put $U=K(x/2,y), V=K(-x/2,y), W=P(d/2,y)\dot U, L=(x+d)/(8y)$.
A lower bound on the through-four secant is
$$
 \alpha_z m_y(x/2)(x+d)/4+\min(L,W)D(U)+(L-W)_+ D(V).
$$
The first term uses the tangent of $M_y$ at $x^2/4$. For the residual,
the upper atom's movement contributes at least $W A'_z(U)$.
Since $P(d/2,y)\ge P(x/2,y)$ the probability transfer uses the tangent at
$V$, as does the movement of the lower atom. Together these contribute
at least $(L-W)A'_z(V)$. When $W>L$, replace $A'_z(V)$ by the upper
slope $A'_z(U)$ before applying $D$. On each nonunanimous
history add the weighted secant of the fifth gain, whose unweighted slope is
$$
 -\dot H\left[(1-k/c)_++(1-k'/c)_+\right],\qquad
 H=\min(k,c),\quad H'=\min(k',c).
$$
Take the larger of the two through-five lower bounds.

### Fifth copies

Use the clipped input $H$ for fifth probabilities. At uncertain clipping
include the slopes $0,\dot k$ and every intermediate value. Dissent has
output $K(-H,c)$ and zero mass on copying. Confirmation leaves magnitude
$K(H,c)+k-H$. If $\kappa$ is the secant multiplier for $K$ at $H,H'$,
the output slope is $\dot k+(\kappa-1)\dot H$ and lies in the product of
$\dot k$ with the hull of $1,\kappa$. This retains the correct unchanged
magnitude on copying even for $d>c$. Omit decided branches.

### Terminal losses

Use the [sixth secant and seventh loss](../q3up/exchange.md#votes-six-and-seven)
with $e\le1/2\le d$. Specifically, with masses $a,a'$ through the sixth
sign that leaves a tie, old magnitude $k$, and upper bound $\gamma$ on
its slope, put $b=(1-2k)_+$. Since $w=(1-k/e)_+\in[0,b]$, convexity
bounds the old minus new seventh gain per $\delta$ above by
$$
 (-\dot a)_+ w^2/2 + 2a'\gamma w
 \;\le\;\max(0,(-\dot a)_+ b^2/2+2a'\gamma b).
$$
For a copied sixth confirmation, use the corrected upper slope from the
earlier calculation. A copied dissent has zero mass. If the old sixth
copies, both old terminal gains vanish since $d\ge e$.

If $\delta_L>0$, a second lower bound discards the new terminal gains
and subtracts only the old weighted gains at $e=1/2$, divided by $\delta$.
Use only this estimate if $x_L<1/8$, requiring $\delta_L>0$. The other
terminal estimate uses $x_L\ge1/8$ to keep denominators separated from zero.

## Coverage and reproduction

The [driver](verify.cpp) starts with $x\in[0,1/2]$, $t\in[0,1]$,
$y,z,c,d\in[1/2,1]$. It splits $d$ at $5/8$, imposes the high ranks
and rounds the largest high voter's lower bound $8/13$ down.
Each rank is listed in increasing order. The exchange is attempted at
depth at least seven when $d_L<3/4$ and its denominator guards hold.
On failure both closed children of one coordinate are covered. The
weights $(3,4,5,2,5,5)$ for $(x,y,z,t,c,d)$ and the centered derivative
penalties affect only the splitting choice. The underlying
[fixed-point arithmetic](../six_positions/bounds.cpp) uses a $2^{-26}$
grid, outward rounding and checked signed overflow. The derivative and
secant tests include threshold equality by continuity and branch hulls.

| Panel | High ranks | Orders | $d\le5/8$ visits | $d\ge5/8$ visits |
|---:|---|---|---:|---:|
| 0 | $d<y<c<z$ | `0356421`, `1356420` | 2320103 | 590351 |
| 1 | $d<c<y<z$ | `0456321`, `1456320` | 3329481 | 521689 |
| 2 | $c<d<y<z$ | `0456231`, `1456230` | 3128645 | 940767 |
| 3 | $y<d<c<z$ | `0256431`, `1256430` | 723979 | 470973 |
| 4 | $c<y<d<z$ | `0356241`, `1356240` | 594099 | 471143 |
| 5 | $y<c<d<z$ | `0256341`, `1256340` | 321655 | 320353 |
| 6 | $c<y<z<d$ | `0346251`, `1346250` | 7215 | 144793 |
| 7 | $y<c<z<d$ | `0246351`, `1246350` | 4371 | 137723 |

The 16 panels pass in 14027340 visits with maximum depth 34.

Run `sh n7/q2down/run.sh` at the workspace root. Append `i j` for rank
panel `i` and lower (`j=0`) or upper (`j=1`) band. The script also runs
[90 independent rational-likelihood diagnostics](check.py), including
the two fifth-action thresholds after $++--$, small $d-x$, and the
$8/13$ face. In all 90 cases the estimated secant lower bound passed.
The direct or centered test succeeded in 86 cases, each confirmed by
exact comparison. The theorem relies on exhaustive interval coverage.
