# Swapping the strongest two in 2465130

Write $M=a_7$, $t=M^2$ and use normalized abilities. Suppose
$$
 0<a<b<x<c\le1/2,\qquad 2/3<y<w<1,\qquad w>13/16.
$$
Then
$$
 \rho(x,y,w,1,b,c,a)>\rho(x,y,1,w,b,c,a).
$$
Thus $2456130$ strictly beats $2465130$, even if some late ballots copy.
The [third-position restriction](../r4third/README.md) gives these
high-ability bounds whenever $2465130$ could maximize with four weak
abilities. No assumption on the optimality of $2465310$ enters the proof.
The [descending comparison](../t4cba/README.md) uses the same estimates
with suffix $c,b,a$.

## Prefix and gain through four

The first two ballots coincide. Use [the posterior notation](../s4third/README.md#active-prefixes-and-the-sorting-reduction).
After the first ballot let $p=P(x/2,y)$ and
$v_\pm=K(\pm x/2,y)$. Condition on either result, with magnitude
$v=v_\pm$ and lead $m=2$ on agreement or $m=0$ on dissent.
Here $v\le5/8$ and $K(v,1)\le13/16<w$, so both exchanged
ballots are active in both orders. Fourth confirmation leaves magnitude
at least $1/2$ in both orders. Indeed in the old order use
$u\ge K(-5/8,1)=(3/8)/(2-65t/64)$ at input to voter four.
Then $u(2-tw+tu)\ge3/8\ge2(1-w)$, so $K(u,w)\ge1/2$.
In the new order use $K(u,1)\ge1/2$.

Scale the difference by $2/(M(1-w))$. For $X=v^2$ put
$$
 B_h=4(1-tX)-t^2X(h^2-X),\quad
 H_h=X+(h^2-X)(1-tX)^2/B_h,\quad
 L=4(1-tX)^3/(B_1 B_w).
$$
The [two-vote comparison](../seven_twohigh/exchange.md) gives the
through-four term, with either signed lead,
$$
 \frac{1+H_w-w-H_1/w}{2(1-w)}
 =\frac{1-H_1/w-(1+w)L}{2}.
$$
No division by the small exchange gap is needed for this bound.

For upper bounds, take $H_1$ at the largest $X$ and $L$ at the smallest
$X$ and largest $w$. Indeed $H_1$ increases by the
[moment theorem](../moment/README.md#1-one-observation). Also
$L=(H_1-H_w)/(1-w^2)$ is an average of $W_B(tX)/4$ for physical
squared ability $B$ between $tw^2$ and $t$, so decreases in $X$.
It increases in $w$ by its formula. Use both $H_1\le(1+3X)/4$ and
$L\le(1-tX/2)/4$ as in the linked comparison.

Evaluate both upper bounds at the smallest $t$. For $H_1-X$ the
logarithmic derivative in $t$ is
$$
 \frac{X[-4+2t(1+X)]}{(1-tX)B_1}\le0.
$$
For $L$, bound $-\partial_t\log B_w$ above by $-\partial_t\log B_1$
using $X\le w^2\le1$. This gives
$$
 \partial_t\log L\le\frac{X[-4+4t-t^2X(1-X)]}{(1-tX)B_1}\le0.
$$
These formulas extend to the closed endpoints used for subdivision.

## Last three votes

Use the [weighted continuations](../seven_twohigh/exchange.md#continuations-and-copying)
on fourth dissent only. If $i$ is the confirmation or dissent sign at
vote three, the favorite's signed lead after four is $-im$.
At either endpoint where the incoming mass is $P_0$ before fourth
dissent with input $u$ and ability $h$, initialize the ratio of mass
to magnitude by $P_0D(-u,h)^2/(4h)$. This follows by cancelling
the common $h-u$ and remains valid at zero mass.
The [propagated ratios](../six_front/README.md#small-abilities) cover
weak abilities arbitrarily close to zero. The alternative derivative
enclosure when the first two suffix abilities are at least $1/128$
also applies in either order since the last is the weakest.

If $A,D$ are the resulting lower bounds for agreement and dissent at
vote two, the test requires $pA+(1-p)D>0$, using the worse endpoint
of $p$. Both outcomes use the same fixed swap.

## Computer-assisted verification

[The verifier](swap.cpp) uses boxes in $(x,y,w,b,c,a,t)$, initially
with $x,b,c,a\in[0,1/2]$, $t\in[0,1]$, $y\in[2/3,1]$ and
$j\le32w\le j+1$ for $26\le j\le31$. Tighten by
$a\le b\le x\le c$ and $y\le w$. Bisect a widest weighted
side with weights $(2,4,6,8,7,1,4)$, keeping both copies of each
midpoint. Use outward integer arithmetic at scale $2^{24}$, with
signed overflow traps. The guards fail on unresolved boxes.

The six slabs passed in 20,467,756 visits with 10,233,881 accepted
boxes and maximum depth 40.

Run `sh n7/t4bca/run.sh` from the project root or append one slab index
to replay only that interval. [Separate exact checks](check.py)
compare the lower bounds with 360 rational swaps and reconstruct
both scores independently from likelihoods.

The restriction $x<c$ matters. At
$(2021,2125,2283,4980,9648,9657,10000)/40985$ the same swap
starting at $3465120$ loses more than $6\cdot10^{-7}$.
