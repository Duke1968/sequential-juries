# First–sixth exchange with the strongest fourth

Write $M=a_7$, $t=M^2$ and use units of $M$. Assume
$$
 \tfrac12<x<d<c<z<1,\qquad x<y<z,\qquad 0<e<x .
$$
Then $B=(d,y,z,1,c,x,e)$ strictly improves $A=(x,y,z,1,c,d,e)$.
The covered words are `1256430`, `1356420` and `1456320`.
The last ability can lie on either side of $1/2$.

The [verifier](six.cpp) obtains a positive lower bound for the secant
of $F=4(\rho-1/2)/M$ by $\delta=d-x$. Primes denote values for $B$
and $\dot g=(g'-g)/\delta$. This computation uses the same $e$
on every history without adding a traversal coordinate for $e$.

## Contributions through six

Use the [two lower bounds through five](../q2down/README.md#firstsixth-exchange)
with the [moment and secant proof](../q3up/exchange.md). Both orders have
$d/2<y$, and after the second ballot the magnitude is at most $y<z$,
so all votes through the fourth are active. The magnitudes after two
and three are at most $3/4$ and $7/8$, respectively. These bounds keep
the moment denominators positive. The two estimates use

* the hypothetical score $c+\mathbb E[M_1(R^2)]/c$ for $R$ after three,
  subtracting the squared correction at unanimity and its positive-part
  version at other fourth confirmations, and
* the true through-four score $\mathbb E[M_z(v^2)]$ for $v$ after two,
  adding the weighted fifth gains on live histories.

The through-five formulas only require $c>1/2$, since fourth dissent
leaves magnitude at most $1/2$. For subsequent path masses and magnitudes
use the [fifth copying rules](../q2down/README.md#fifth-copies).

For a live prefix of five votes let $v,v'$ denote its magnitudes.
When $v\ge d$ the old sixth and seventh gains both vanish since $e<x<d$.
Otherwise put $V=v$, $W=\min(v',x)$, $\omega=(W-V)/\delta$,
$U=1-V/d$, $u=1-W/x$. Use the
[sixth-gain secant](../q3up/exchange.md#votes-six-and-seven)
$$
 Uu-(1+\omega)(U+u)
 = -1+(1-U)(1-u)-\omega(U+u).
$$
Take the better lower endpoint and apply the path probability product
rule. Include zero in the lower estimate if old copying is possible.
When $\delta$ has positive lower endpoint, discarding the new sixth gain
also gives a lower bound. Apply this last bound only to the sixth term.
The seventh contribution is accounted for separately.

## One upper bound for the total loss at seven

For each such prefix take the sixth sign leaving a tie. Write $m,m'$ for
the full path masses, $k,j$ for the two magnitudes after this sign.
Compute $\dot m$ by the same
[probability secants](../q3up/exchange.md#votes-six-and-seven).
Use the clipped output slope for $(j-k)/\delta$ on active sixth votes.
On new copying a dissent has zero mass, and for confirmation $j=v'$
and $k\ge V$, so $(j-k)/\delta\le\dot v$.

Let $q=(e-k)_+$ and $g_e(k)=q^2/e$. Convexity of $g_e$ gives
$$
 \frac{m g_e(k)-m'g_e(j)}{\delta}
 \le \frac{-\dot m\,q^2+2m'(j-k)q/\delta}{e}
 \le \frac{\alpha q^2+\beta q}{e}.
$$
Use $\alpha=\max(0,-\inf\dot m)$ and any upper bound $\beta$ on
$2m'(j-k)/\delta$ from the preceding slope bounds. Retain its sign.
This formula also holds on a zero-mass new dissent by ignoring the
corresponding slope.

For each history $i$, $k$ lies in an interval $[l_i,h_i]$. The numerator
is convex in $q$, so its maximum is bounded by testing both endpoint
values $(e-l_i)_+,(e-h_i)_+$. If old copying is possible replace the
second endpoint by zero. This covers both branches and is implemented
by $h_i=x_U$ since $0<e\le x_U$.

For $N_i(e,r)=\alpha_i(e-r)_+^2+\beta_i(e-r)_+$ put
$$
 H(e)=\sum_i\max\{N_i(e,l_i),N_i(e,h_i)\}.
$$
Between consecutive knots $0,x_U$ and all $l_i,h_i$ in that range,
each positive part is affine, so $H$ is convex there. If $H(s)\le Ls$
at all positive knots it holds also at zero since $H(0)=0$.
Convexity on each piece then proves $H(e)/e\le L$ everywhere.
Thus the largest nonnegative upper estimate of the summed losses at
positive knots suffices.

In [six.hpp](six.hpp) a fresh list holds at most ten terms per box,
one for each live five-ballot prefix with the first sign fixed.
At each knot evaluate $(\alpha q+\beta)q/e$ outwards. With scale
$2^{26}$ round the first product up and the signed final quotient
toward $+\infty$, using truncation toward zero for a negative numerator.
Subtract the joint upper bound once from the lower score secant.

## Coverage and checks

Start $x$ in $[j/8,(j+1)/8]$ for $4\le j\le7$, the other nonterminal
abilities in $[1/2,1]$ and $t$ in $[0,1]$. Intersect with the weak rank
inequalities, dropping empty boxes. A box without a strict lower bound
splits into closed children on the longest weighted side, using weights
$(7,6,6,3,6,6)$ for $(x,y,z,t,c,d)$. All interval operations round
outwards and signed arithmetic traps overflow.

Run `sh n7/firstlast7/six.sh` from the project root. The argument
`six 5` selects a single panel, replacing 5 by any $j$ above.
The `diagnostics` target checks the bound against 384 exact score
secants, including small positive spacings and 24 constructed fifth
or sixth copying thresholds. These checks are separate from the
exhaustive traversal.

| $j$ | Visits | Maximum depth |
| --- | ---: | ---: |
| 4 | 29,115,451 | 35 |
| 5 | 26,254,647 | 35 |
| 6 | 4,861,331 | 35 |
| 7 | 39,167 | 24 |
| **Total** | **60,270,596** | **35** |
