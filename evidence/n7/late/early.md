# Locating the strongest voter when abilities are separated

**Theorem.** Put $c=a_7$ and $p=a_6$.

* If $c\ge2p$, every maximizing order has $c$ third or fourth.
* If $c\ge5p/2$, every maximizing order has $c$ fourth.
* If $c\ge23p/8$, the only maximizers are $3456$ followed by an arbitrary permutation of $012$.

We exclude the early positions by comparing their best possible continuation to the value of ADO through vote four. The [late-position bound](README.md) excludes positions five through seven. All abilities are physical.

## Bounds after dissent

Use $W=4c(\rho-1/2-c/4)$. At any position through the fourth, $c$ is always observed. Let $M$ be the expected squared bias immediately before $c$. Then $W=M+R$ where $R$ is $4c$ times all expected gains after $c$. At incoming magnitude $u$, confirmation leaves magnitude at least $c/2\ge p$, so only dissent matters. Its probability is at most $(c-u)/(2c)$ and the resulting magnitude is $k\ge(c-u)/2$. The conditional contribution to $R$ is at most $4k$ times the subsequent conditional gain. The gain is bounded above by observing every remaining vote, ignoring early stopping.

Let $b$ be the largest remaining ability. If $k\ge b$ there are no more gains. Otherwise put $v=k/b<1$, $\lambda=3/4$. For $j$ remaining voters the bound on the conditional contribution is
$$
 b^2 R_j(v),\qquad R_j(v)=v[2(1-v)-\lambda^{j-1}(1-v^2)] .
$$
Indeed raise all remaining abilities to $b$ by [convex continuation](../opening/README.md). A vote sends the squared bias $t\le b^2$ to a random square with mean at most $b^2/4+\lambda t$. Thus the last vote faces mean square at most $b^2[1-\lambda^{j-1}(1-v^2)]$. Its expected correctness above chance is bounded by $b/2-b\lambda^{j-1}(1-v^2)/4$. Subtract $k/2$ and multiply by $4k$. Each $R_j$ decreases for $3/4\le v\le1$, since its derivative is bounded above by $2-4v+3v^2-1\le0$.

## First and second

In first position $W=0$, strictly below ADO. Consider second position after ability $x$, so $M=x^2/4$. Write $b>h$ for the two largest remaining abilities. The [ADO moment bound](README.md), with $\beta=11/16$, gives
$$
 W_{\rm ADO}\ge (x^2+\beta b^2+\beta^2 h^2)/4
$$
by rearrangement. Assume $k<b$, so $v\ge3/4$, and put $l=h/b$.

**If $k\ge h$**, all votes before $b$ copy. If $b$ confirms, all subsequent votes copy too. On a dissent the remaining at most four observations contribute at most $h(1/2-\lambda^3/4)<.4h$. Indeed raise all to $h$ and use the preceding bound on expected correctness at any prior $s<h$, subtracting $s/2$. The resulting bound decreases in $s$ and is largest at zero. At $s\ge h$ there is no gain. Therefore
$$
 R/b^2\le v(1-v)^2+.8v(1-v)l
 \le 3/64+.15l<(\beta+\beta^2 l^2)/4
$$
by $2l\le1+l^2$.

**If $k<h$**, take the five-voter bound and retain the restriction that only one remaining voter exceeds $h$. We claim
$$
 R/b^2\le R_5(v)-\lambda^4(1-l^2)/4 . \tag{1}
$$
If the first remaining voter is weaker than $b$, raise it to $h$ and all others to $b$. Relative to the all-$b$ bound, the first squared-moment bound saves $(b^2-h^2)/4$. Through the next three votes that saving propagates with factor $\lambda^3$. The final conditional correctness bound converts it to a saving of $v\lambda^3(1-l^2)/4$ in units of $R/b^2$, which suffices.

Otherwise observe $b$ first, raise the next two to $h$ and the last two to $b$. The squared bias $T$ after the first observation is at most $b^2(1+v)^2/4$. Through the two observations of ability $h$ the upper bound on its conditional mean becomes
$$
 T+(1-\lambda^2)(h^2-T)_+ .
$$
Compared to using $b$ twice this saves $(1-\lambda^2)\min(b^2-h^2,b^2-T)$. Since $v<l$, this is at least $(1-\lambda^2)(b^2-h^2)/2$. After the penultimate voter the saving retains a factor $\lambda$, giving $v\lambda(1-\lambda^2)(1-l^2)/2$ in units of $R/b^2$. This proves (1).

Finally, since $v\ge\lambda$ and $\lambda^4<\beta^2$,
$$
 R_5(v)-\lambda^4(1-l^2)/4<(\beta+\beta^2 l^2)/4 .
$$
It suffices to substitute $v=l=\lambda$ on both sides. This excludes position two.

## Third

Suppose $c\ge5p/2$. Write $x,y$ for the first two abilities in voting order and $b$ for the largest ability remaining after $c$. We first show
$$
 W_{\rm ADO}\ge M+\beta^2 b^2/4 . \tag{2}
$$
Insert $b$ before the opening $(x,y)$. Its first observation leaves squared bias $b^2/4$. For $B\le1/4$, $h_B$ is convex with slope at least $\beta$, including across copying, by the [moment lemma](../moment/README.md), §1, since $h_B'(0)\ge 1-(1+B)/4$. Thus Jensen gives
$$
 \mathbb E M_{bxy}^2\ge h_{y^2}(h_{x^2}(b^2/4))
 \ge h_{y^2}(x^2/4)+\beta^2b^2/4 ,
$$
where $M_{bxy}$ denotes the signed bias after these votes. The first term on the right is $M$. By the [increasing triple theorem](../moment/README.md) the left side cannot decrease when sorted. Increasing the ordered abilities to the largest three below $c$ also cannot decrease it, by the [observation lemma](../opening/README.md) applied with $c$ appended. This proves (2).

For $u\le p/2$ all later voters copy since $k\ge p$. Otherwise the opening must have agreed and $u\le3p/4$. When $u\le7p/10$ we have $v\ge9/10$ whenever $k<b$, so the bound $R_4(9/10)<\beta^2/4$ suffices. When $u>7p/10$, $u\le(y+x/2)/2$ implies $y>9p/10$. The opening agreement probability is then at most
$$
 (1+x/(2y))(1+y^2/8)/2\le(7/9)(33/32).
$$
Since $v\ge7/8$ and $(7/9)(33/32) R_4(7/8)<\beta^2/4$, again $R<\beta^2 b^2/4$. This excludes position three.

## Fourth

For $c\ge23p/8$, any three predecessors leave magnitude at most $7p/8$, by iterating the upper bound $(p+u)/2$. Thus even a dissent by $c$ leaves magnitude at least $p$. All later votes copy. The [three-observation theorem](../moment/README.md) gives the unique increasing opening for each set of three predecessors. Increasing their abilities in order strictly improves the moment up to the three strongest below $c$, by appending $c$ as above. This leaves exactly six tied suffixes.
