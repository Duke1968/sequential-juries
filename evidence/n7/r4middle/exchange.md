# Exchange secant

Use score $4(\rho-1/2)/M$. A dot denotes new minus old divided by $\delta=c-y$. Write $u=x/2$, $D(v,h)=2+tv(h-v)$ and $P(v,h)=(h+v)D(v,h)/(4h)$.

## Through four

The score equals one plus expected squared magnitude after three. Its secant is at least
$$
 \frac{12-4tH^2+t^2H^4}{16}\cdot\frac{(1-tu^2)(c+y)}4.
$$
Indeed the first factor is the [minimum slope](../moment/README.md) of the one-vote second moment at $H$ as a function of squared input. Subtract that slope times squared input. The remainder is convex and increasing in squared input, hence convex in signed bias. Its expectation increases weakly since the second ballot spreads the signed endpoints at fixed mean. The second factor bounds the second-vote moment secant below by the [same formula](../six_zd/README.md).

For sign $i=\pm1$ at vote two, start the posterior magnitude and mass at $K(iu,y),P(iu,y)$ and replace $y$ by $c$. Their secants are
$$
\frac{2(1-tu^2)}{D(iu,y)D(iu,c)},\qquad
-\frac{ij[2-t(u^2+yc)]}{4c},\quad j=u/y.
$$
At $j=1$ the old second-vote dissent has zero mass and dummy magnitude zero, so the same secants apply. Propagate through $H,1$ by the [active secants](../six_zd/README.md). Both act informatively since $K(x/2,c)<c\le H$. At sign $s$, update the signed lead $m$ toward the favorite to $1+sm$. Skip a fourth confirmation with positive lead since $b$ necessarily copies and settles any live tally. Retain confirmation with a tie.

## Remaining gains

At third confirmation followed by fourth dissent both inputs to $b$ are active up to equality. Indeed they satisfy $g'\le g\le r\le b$ since the second magnitudes increase. An empty intersection of these bounds excludes the box.

Apply the [fifth and sixth secants](../q4zd/README.md), using both product-rule forms for mass-weighted gains. At six the old ability $d=c$ falls to $z=y$. For incoming magnitude $v$ replace $v$ by $\min(v,d)$ in the active formulas and likewise at $v',z$. The clipped secant lies between $\dot v$ and $-1$. On confirmation add back the excess, whose secant is $\dot v$ minus the clipped secant. This matters at vote seven if $a>y$.

If both sixth votes copy, the old sixth and seventh gains vanish. Drop any new seventh gain there. For $y\le1/8$ one may discard both new gains at six and seven outright, bounding the change by minus the old gains divided by $\delta\ge3/8$. All products use the resulting truncated endpoints and their secants consistently. The box passes only with strictly positive total lower bound.
