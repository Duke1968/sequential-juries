# Descending suffix after 2465

**Claim.** Let $M=a_7$, $t=M^2$ and divide all abilities by $M$.
Write the order $2465310$ as $(x,y,1,w,c,b,a)$. Assume
$$
 0<a<b<x<c\le1/2,\qquad 2/3<y<w<1,\qquad 13/16<w.
$$
Then
$$
 \rho(2456310)>\rho(2465310).
$$
The [strongest-third restrictions](../r4third/README.md) give these high
voter bounds for any maximizer of this form with four weak abilities.
The comparison keeps all voters except three and four in place.
[Exchanging one and five alone can fail](../r4third/obstructions.py).

## Proof

Use the [two-vote secant](../seven_twohigh/exchange.md) and the
[shared kernel](../t4bca/swap.cpp), taking the descending branch.
Measure reliability in units $2(\rho-1/2)/M$. Use
$$
 D(v,h)=2+tv(h-v),\quad
 K(v,h)=\frac{h+v}{D(v,h)},\quad P(v,h)=\frac{(h+v)D(v,h)}{4h}
$$
for an active vote with signed prior $v$. Ties at a copying threshold
are evaluated by continuity with zero dissent mass.

Condition on the first two votes. With $q=x/2$, the inputs to ballot
three are $v=K(\pm q,y)$ with probabilities $P(\pm q,y)$ and leads
$m=2,0$ respectively. We have $v\le K(1/4,1)\le5/8$ and
$K(v,1)\le13/16$. Both ballots three and four are therefore active in
both orders. Fourth confirmation leaves at least $1/2$ in the rival.
In the incumbent the magnitude after three is at least
$u_*=K(-5/8,1)$. Since
$$
 2u_*-3/8=(65/64)tu_*\ge tu_*(13/16-u_*),
$$
we have $K(u_*,13/16)\ge1/2$. All remaining gains therefore arise
on fourth dissent.

### Contribution through four

Put $X=v^2$, $r=tX$ and
$$
 B_h=(2-r)^2-trh^2,\qquad
 H_h=X+(h^2-X)(1-r)^2/B_h,\qquad L=4(1-r)^3/(B_1 B_w).
$$
$H_h$ is the expected squared magnitude after an active vote of
ability $h$. Subtracting the conditional scores through four and
dividing by $1-w$ gives
$$
 \frac{1+H_w-w-H_1/w}{2(1-w)}
 =\frac{1-H_1/w-(1+w)L}{2}.
$$

For clarity, the endpoint choices in the shared kernel follow from
these identities and inequalities. $H_1$ increases in $X$ by the
[moment lemma](../moment/README.md). It decreases in $t$ because
$$
 \partial_t\log((1-r)^2/B_1)=
 -2X(2-r-t)/[(1-r)B_1]\le0.
$$
$L$ increases in $w$. In either derivative below, replacing $w$
by $1$ in the contribution from $-\log B_w$ bounds it above, so
$$
 \partial_t\log L\le\frac{X[-4+4t-r(t-r)]}{(1-r)B_1}\le0,
 \qquad
 \partial_X\log L\le\frac{t[-4+2t+r(t+r)]}{(1-r)B_1}\le0 .
$$
Also $H_1\le(1+3X)/4$ by setting $t=0$ and
$L\le4(1-r)/(4-r)^2\le(1-r/2)/4$ by $B_w\ge B_1\ge(4-r)(1-r)$.

### Remaining gains

For either sign $i$ at vote three, let $u=K(iv,1)$, $u'=K(iv,w)$
and $p=P(iv,1)$, $p'=P(iv,w)$. Write dots for new minus old divided
by $1-w$. Then
$$
 \dot u=\frac{-2(1-r)}{D(iv,1)D(iv,w)},\qquad
 \dot p=\frac{iv(2-r-tw)}{4w}.
$$
Fourth dissent leaves lead $-im$. The
[fourth-vote secants](../six_weakop/secants.md) give the differences
of magnitude and path weight at that node. Propagate the remaining
gains for $(c,b,a)$ by the [weighted recursion](../seven_first/paths.md).
The second bound from [conditional slopes](../seven_twohigh/exchange.md#continuations-and-copying)
applies because $a\le b$ guarantees no remaining gain if voter six
copies. It includes the one-sided derivatives at copying boundaries.
The shared code takes the larger valid lower bound on each path.
The restriction on the first two magnitudes in the earlier two-vote
certificate is used there to ensure active third and fourth ballots.
Here their activity was checked directly.

Weight the two conditional lower bounds with the endpoint of the
agreement probability that minimizes their mixture. The comparison is
unconditional and the rival stays fixed on every history.

## Verification

[verify.cpp](verify.cpp) uses outward integer intervals at unit
$2^{-24}$ with signed overflow traps. In $(x,y,w,b,c,a,t)$ use the
closed bounds above and $0\le t\le1$, rounding $2/3$ down. Initialize
six closed slabs $j/32\le w\le(j+1)/32$ for $26\le j\le31$.
Propagate $a\le b\le x\le c$ and $y\le w$. Bisect a longest weighted
side with weights $(2,4,6,8,7,1,4)$, sharing the midpoint. Every
nonempty leaf requires strict positivity. The endpoint $w=1$ encloses
the secant limit. Hitting a depth or visit limit fails the test.

Run `sh n7/t4cba/run.sh` from the project root. The separate
[diagnostic](check.py) verifies 106 exact scores and secant lower
bounds by direct likelihoods and the gain recursion. It includes three
fifth-vote threshold equalities.

| Slab | Visits | Accepted | Maximum depth |
|---|---:|---:|---:|
| 26 | 430,741 | 215,371 | 26 |
| 27 | 753,403 | 376,702 | 27 |
| 28 | 1,347,857 | 673,929 | 29 |
| 29 | 2,182,681 | 1,091,341 | 32 |
| 30 | 4,083,965 | 2,041,983 | 34 |
| 31 | 8,352,645 | 4,176,323 | 41 |
| Total | 17,151,292 | 8,575,649 | 41 |
