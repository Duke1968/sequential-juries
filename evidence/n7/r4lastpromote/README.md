# Promoting the sixth voter in 2456130

Normalize abilities by $M=a_7$ and let $t=M^2$. Write the original order as
$(x,y,H,1,b,c,a)$ with $0<a<b<x<c\le1/2<y<H<1$ and $H\ge8/13$.
Use [the posterior update](../r4first/descending.md) $K$ and set
$$
 r_0=K(-K(K(-x/2,y),H),1),\qquad \beta=b/c.
$$
If $r_0<b$ and **any** row applies, then
$$
 \rho(3456120)=\rho(c,y,H,1,b,x,a)>\rho(x,y,H,1,b,c,a)=\rho(2456130).
$$

| $t$ | Further restrictions | Minimum $\beta$ |
|---|---|---:|
| $[0,1/4]$ | $H\le3/4$ | .88 |
| $[0,1/4]$ | $H\ge3/4$ | .85 |
| $[1/4,1/2]$ | none | .85 |
| $[1/2,1]$ | none | .83 |
| $[0,1/2]$ | $y\ge4/5,\ H\ge9/10$ | .83 |

## Proof

Apply the estimates from the [sixth exchange](../r4first/other.md). Here $X=x/c$ satisfies $\beta<X<1$. To check the change in ordering hypotheses, the following points suffice.

* The opening increases from $x$ to $c\le1/2$. The first four votes use their signals and fourth confirmation makes the last three copy. Since $K(-x/2,y)\le y/2$, the confirming third magnitude from the split is at most $3/4$, giving $1/8\le r_0<b$. The [through-five curvature certificate](../r4first/descending.md) accepts any fifth ability in $[3/32,1/2]$, independently of the promoted ability. Use $b$ fifth, $c$ promoted.
* On fourth dissent after third confirmation, the old magnitude is at most $r_0<b$. With second confirmation too, the new magnitude can only decrease. For both third signs the [weight and posterior secants](../first_b_below/README.md#2-direct-fifth-loss-and-retained-weights) use fifth clipping at $b$, then sixth clipping at the respective abilities $c,x$. They allow either ordering of $x,b$. If a sixth confirmation retains a live tally, the fifth sign equals the third and the second vote confirmed. Thus the new fifth magnitude is no larger, including fifth copying. The final loss can be bounded with $a$ raised to $b$, as in the [terminal comparison](../first_b_below/README.md#3-comparing-the-final-pair).
* In [the verifier](promote.cpp), $W,W_1$ are fourth dissent probabilities. Compute them directly with monotone endpoints. Indeed $P(-u,1)=(1-u)(2-tu(1+u))/4$ decreases in both $u,t$. Bound each moment factor from below by evaluating $3-A+A^2/4$ at the upper endpoint of $A=ty^2$ or $tH^2$, since $0\le A\le1$. Both the direct and tangent tests require a strictly positive lower bound on the normalized gain.

## Replay

The curvature prerequisite is included in `sh n7/r4first/run.sh`. Run `sh n7/r4lastpromote/run.sh` from the project root for this computer-assisted step. Append a slab index $j=4,\ldots,15$ to test only $j\le32c\le j+1$. We split the first row at $\beta=.90$ and need the last row only up to $\beta=.85$. All boxes are closed and overlap at endpoints. Use the [same arithmetic](../r4first/other.md#coverage) with longest weighted side and weights $(2,4,3,10,2,6)$ below $c=1/4$, $(2,3,3,7,1,3)$ otherwise in coordinates $(X,y,\beta,c,t,H)$. Contract by $\beta\le X$, $y\le H$ and $r_0<b$.

The five main tests and the $.88$–$.90$ extension were replayed separately. Their combined count is 46,251,844 visited boxes and 23,118,275 accepted leaves at depth at most 37. The driver combines both runs in each slab. The largest combined slab has 9,604,106 visits, below the 50 million guard.

Separately, [exact diagnostics](check.py) compared 600 rational profiles and independently reconstructed 120 scores from conditional likelihoods.
