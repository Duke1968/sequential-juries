# Five and six informative voters can tie

Take physical abilities
$$
 (a_1,\ldots,a_7)=(1,h,59,93,97,99,187)/2000,\qquad 45\le h\le50.
$$
Digit $j$ denotes $a_{j+1}$. Since $187/99>13/8$, the
[four-order theorem](../four_close/README.md) makes the following
comparison globally sufficient.

| Order | Informative ranks throughout | $h=45$ | $h=50$ |
|---|---|---:|---:|
| $3456210$ | $2,3,4,5,6$ | equal | equal |
| $3456120$ | $2,3,4,5,6$ | equal | equal |
| $2456310$ | $1,2,3,4,5,6$ | $-1867$ | $9283$ |
| $2356410$ | $1,2,3,4,5,6$ | $-15954$ | $-3449$ |

An entry $n$ means $n<10^9(\rho-\rho(3456210))<n+1$.
The first two values are constant because ranks 0 and 1 always copy
when reached. The last two strictly increase. Only the sixth ballot
can add a varying gain, with fixed input histories, at least one active,
and gain $(h/2000-u)_+^2/(4h/2000)$ at magnitude $u$.

Hence there is a unique $h_*\in(45,50)$ satisfying
$\rho(2456310)=\rho(3456210)$. This defines an exact algebraic witness
since multiplying the difference by $h$ gives a quadratic on the interval.
Exact likelihood signs give $45.844102358631<h_*<45.844102358632$.
At $h_*$ the first three rows maximize. Recovering copies from the
five-informative lists alone would miss the third row.

The [rational check](mixed.py) integrates both state likelihoods at the
endpoints. For the uniform rank sets, propagate signed bias intervals
until four votes agree. A ballot of ability in $[b,c]$ at prior in
$[l,r]$ is active if $b>\max(-l,r)$ and copies if $l\ge c$ or $r\le-c$.
Otherwise the check fails. With $K(v,d)=(v+d)/(2+v(d-v))$, the active
children lie in $[K(l,b),K(r,c)]$ and $[-K(-l,c),-K(-r,b)]$ by monotonicity.
Run `python3 -B n7/five_last/mixed.py`.
