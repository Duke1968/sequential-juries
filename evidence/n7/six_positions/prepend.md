# A deterministic fourth ballot forces a strict dissent threshold

Consider a maximizing six-list $(x,y,M,w,c,d)$ in physical units, with $M$ strongest and $w$ always copying. Put
$$
 K(v,h)=\frac{h+v}{2+v(h-v)},\quad
 U=K(x/2,y),\quad s=K(-U,M),\quad q=K(U,M),\quad
 z=K(-K(K(w/2,x),y),M).
$$
**Claim.** We must have
$$
 w\le s<c\le q,\qquad d>K(-z,c),\qquad
 w=a_2,\quad d=a_3.
$$

By [deletion](../six_thirdw/README.md), $x<y$, $w,d$ are the two weakest and $d<c$. Thus all displayed inputs are active where used. We have $w\le s$. If $c\le s$ the last three all copy, impossible by [minimum information](../opening/README.md). If $c>q$, deleting $w$ restores positive gain after three unanimous votes, contradicting optimality.

Suppose $d\le K(-z,c)$. Prepend $w$ to $(x,y,M,c,d)$. This [strictly raises](../opening/README.md#2-convexity-when-all-votes-are-observed) expected posterior magnitude when all ballots are observed. It costs nothing to stop the new order at quota four.

* If the first four agree, the magnitude is at least $q$. Both $c,d$ copy.
* If $c$ decides on confirmation the output magnitude is at least $c/2\ge d$.
* If $c$ decides on dissent it joins the three votes opposed by $M$, since $M$ determines the posterior favorite. Thus $w,x,y$ agreed and $M$ dissented. The input to $c$ is exactly $z$ and the output $K(-z,c)$ is at least $d$.

The original stopped order has at most the full-observation value of $(x,y,M,c,d)$, since $w$ adds no information. This proves strict improvement. Finally $z\le s$, so $d>K(-z,c)\ge K(-s,c)$. In the original order, agreement, dissent by $M$, copying by $w$, and dissent by $c$ leave $d$ informative. [Rank separation](../six_all/README.md) forces $w$ weakest.

[Exact likelihood tests](prepend.py) give 204 strict improvements at and below the boundary.
