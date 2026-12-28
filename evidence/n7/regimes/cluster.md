# A single change of optimal order near equal abilities

**Computer-assisted theorem.** Put $c=a_7$, $t=c^2$, $r_j=a_j/c$ for $1\le j\le7$. Ranks in the order strings start at zero. Assume $r_1\ge249/250$. For each fixed strictly increasing vector of ratios there is a unique $t_*\in(1/3,3/4)$ such that

* for $t<t_*$ the unique optimum is $2456310$,
* for $t>t_*$ the unique optimum is ADO, $3456210$,
* at $t=t_*$ exactly those two orders are optimal.

To select the order at a given input, compare the two reliabilities directly. The equation defining $t_*$ is their equality.

**Wider range.** If $r_1\ge99/100$ and $t\ge1/4$, only those two orders can maximize reliability. For $t\ge15/16$ in this range ADO wins strictly. We make no single-crossing assertion on the wider range.

## Proof by position derivatives

Use $V=(\rho-1/2)/c$ with $t$ held fixed. Write $b_i$ for the normalized ability placed in position $i$ and $D_i=\partial V/\partial b_i$. These are derivatives of the extension to the full box of positional abilities, without re-normalizing during a swap. The following enclosures are computed by [cluster.py](cluster.py).

1. For $249/250\le b_i\le1$ and $0\le t\le1$, each displayed difference below exceeds $1/1250$. For $99/100\le b_i\le1$ and $1/4\le t\le1$ each exceeds $1/5000$.
$$
 D_4-D_3,\quad D_3-D_2,\quad D_2-D_1,\quad D_2-D_5,\quad
 D_1-D_6,\quad D_5-D_6,\quad D_6-D_7 .
$$
2. In the narrower box $\partial_t(D_1-D_5)>1/250$. Also $D_1<D_5$ at $t=1/3$ and $D_1>D_5$ at $t=3/4$. In the wider box $D_1>D_5$ throughout $t\ge15/16$.
3. Every live vote is informative in these boxes. The statements at $t=0,1$ are limits.

For each comparable pair of positions, swapping inverted abilities strictly improves $V$ by integrating the derivative difference on the line interchanging the two abilities. Thus the three largest abilities must occupy positions four, three, two in that order, and the smallest two occupy positions seven and six. Only positions one and five remain.

The normalized ADO advantage is exactly
$$
 E(t)=\int_{r_3}^{r_4}(D_1-D_5)(s,r_5,r_6,1,r_3+r_4-s,r_2,r_1;t)\,ds .
$$
In the narrower box $E'(t)>(r_4-r_3)/250$ and $E$ has opposite signs at $1/3$ and $3/4$. This proves the single crossing. At equality every other order has a strict improving swap.

## Reproducing the enclosures

The public bias is divided by $c$ and oriented toward the most recent vote. At depth $i$, let $j$ count votes for this side, let $v$ be the normalized bias and put $b=b_{i+1}$. For $0\le v<b$ define
$$
 k(w)=\frac{b+w}{2+tw(b-w)},\qquad
 p(w)=\frac{(b+w)[2+tw(b-w)]}{4b},\qquad
 r=k(v),\quad s=k(-v),\quad P=p(v),\quad Q=p(-v).
$$
Let $H$ denote the conditional normalized value above chance. It is $v/2$ for $j=4$ and $(b^2+v^2)/(4b)$ for a live node at $i=6$. Otherwise let $F,G$ be the conditional child values at $(i+1,j+1,r)$ and $(i+1,i-j+1,s)$ respectively. Thus $H=PF+QG$. With $z=v/b$ and primes on $F,G$ referring to their own incoming biases,
$$
\begin{aligned}
 H_v&=\frac{2+t(b^2-3v^2)}{4b}(F-G)
 +\frac{(1+z)[1-tr(b-2v)]F'-(1-z)[1-ts(b+2v)]G'}4,\\
 H_b&=-\frac{z[2-t(b^2+v^2)]}{4b}(F-G)
 +\frac{1-tv^2}{2b}(rF'+sG').
\end{aligned}
$$
Derivatives for later positions are the corresponding $P,Q$ averages. By reflection start at $(1,1,b_1/2)$ and use $H_v/2$ for $D_1$.

For the mixed derivatives carry each scalar together with its derivative in $t$ at fixed positional abilities. Products and quotients use the ordinary chain rule. At incoming signed argument $w$ use
$$
 \dot k=\frac{[1-tk(b-2w)]\dot w-kw(b-w)}{2+tw(b-w)},
 \qquad
 \dot p=\frac{[2+t(b^2-3w^2)]\dot w+w(b^2-w^2)}{4b}.
$$
At the root $\dot v=0$.

The verifier uses the 256 closed ranges $[h/256,(h+1)/256]$, with all seven $b_i$ varying simultaneously in their full ranges. For the wider result only $64\le h\le255$ is used. It checks $0\le v<b$ before each update. Endpoints for $p,k$ use monotonicity. Both increase in $w$, and $k$ increases in $b$. For $w\ge0$, $k$ decreases in $t$ and $p$ decreases in $b$ and increases in $t$. The last three directions reverse for $w\le0$. These follow by differentiating the two fractions. All operations enclose their results between integer multiples of $2^{-60}$ rounded outwards, with rational evaluations at the monotone endpoints. No floating-point comparison determines a sign.

Run `python3 n7/regimes/cluster.py` from the project root. The checks constitute a computational part of this theorem.
