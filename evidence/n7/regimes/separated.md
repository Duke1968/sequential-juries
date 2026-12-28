# A separated strongest voter

**Theorem.** Let $0<a_1<\cdots<a_7<1$ in the honest sequential model with equal priors and conditionally independent linear signals. If $a_7\ge3a_6$, the optimal fixed orders are exactly
$$
 (a_4,a_5,a_6,a_7,\sigma(a_1,a_2,a_3)),\qquad \sigma\in S_3 .
$$
In particular the suffix is immaterial throughout this region. All decimals are exact.

## Conditional moments

Let $v$ be the signed posterior bias toward a given side. A voter of ability $b$ chooses that side precisely for oriented signals above $-v/b$. For $|v|<b$, integrating the densities gives the vote probability and updated bias,
$$
 P(v,b)=\frac{(b+v)[2+v(b-v)]}{4b},\qquad
 K(v,b)=\frac{b+v}{2+v(b-v)} .
$$
The other vote uses $-v$. At $|v|\ge b$ the voter copies with unchanged bias. An active vote leaves absolute bias at most $b$, since $K$ increases in $v$ and $K(b,b)=b$. The expected absolute bias divided by two after one vote is $|v|/2+(b-|v|)_+^2/(4b)$.

Write $t=v^2$, $B=b^2$. The expected squared bias after one vote is
$$
 h_B(t)=t+(B-t)_+ R(t,B),\qquad
 R(t,B)=\frac{(1-t)^2}{D},\qquad D=(2-t)^2-tB .
$$
Indeed the informative expression is $\sum_{\pm}(b\pm v)^3/[4b(2\pm v(b\mp v))]$.

For $0\le t\le B\le1/9$ the following bounds apply from the informative side,
$$
 .22\le R\le1/4,\qquad
 .22\le\partial_B h_B\le1/4,\qquad
 .71\le\partial_t h_B\le.78 . \tag{1}
$$
To see this, $4(1-t)\ge D=4(1-t)-t(B-t)\ge4(1-t)(1-t/2)\ge4(1-t)^{3/2}$. Use $\partial_B h_B=4(1-t)^3/D^2$ and
$$
 -5/4\le -2/(1-t)+(4+B-2t)/D=\partial_t\log R\le0.
$$
For the lower bound the second term is at least one, and for the upper bound use $D\ge 4(1-t)(1-t/2)$. Thus $\partial_t h_B=1-R+(B-t)\partial_t R\ge3/4-5/144$.

For $B\le1/9$ the function $h_B$ is increasing and convex in $t$. On the active piece,
$$
 \tfrac12D^3\partial_t^2 h_B=
 16-8B+B^3-(36-12B+3B^2)t+(24+3B)t^2-(5+4B)t^3>0
$$
by $t,B\le1/9$. The derivative jumps up to one at $t=B$.

## The optimal three observations

For any three distinct abilities at most $1/3$, starting from zero bias and observing all three votes, the unique order maximizing expected squared bias is increasing. Its value increases strictly in each ordered ability.

**First two.** Add a fourth observation of fixed ability $d$ strictly between $1/3$ and one. It is always informative. The expected excess correctness of the posterior favorite after these four observations is $d/4+\mathbb E M^2/(4d)$, with $M$ the signed bias after three observations. Thus the [four-observation opening comparison](../opening/four.md) proves that sorting the first pair strictly increases $\mathbb E M^2$, for any choice of the third voter.

For an increasing triple, every observation is informative. Increasing any one of the abilities while preserving their order strictly increases the same four-observation value by [convexity of the continuation](../opening/README.md), hence strictly increases $\mathbb E M^2$. For the two-observation moment needed below compare directly. If $0<x<y\le1/3$ with $x\le y/2$, the descending pair leaves constant magnitude $y/2$ and $h_{y^2}(x^2/4)>y^2/4$. Otherwise $y^2/4<x^2$ and (1) gives
$$
 h_{y^2}(x^2/4)-h_{x^2}(y^2/4)\ge(.22-.78/4)(y^2-x^2)>0 .
$$
For the increasing pair both partial derivatives in (1) are strictly positive.

**Last two.** Let $0<a<b\le1/3$ and let the prior magnitude be $0\le v\le2a/3$. We show that $(a,b)$ yields a strictly larger final second moment than $(b,a)$. Write $A=a^2$, $B=b^2$, and let $T_j$ be the squared bias after a single vote of ability $j$ from this prior. Relative to observing $b$ alone the two gains are
$$
 L(B)=\mathbb E h_B(T_a)-h_B(v^2),\qquad
 G(B)=\mathbb E H_A(T_b),\quad H_A(t)=h_A(t)-t .
$$
They agree at $B=A$. Set $r=K(v,b)$, $s=K(-v,b)$ and $p=P(v,b)$.

While $r<a$, both magnitudes increase with $B$. By (1), $L'\ge-.03$ since $T_a\le A\le B$. Also $-.29\le H_A'\le-.22$ below $A$, and
$$
 0\le-p'=\frac{v(2-b^2-v^2)}{8b^3}\le\frac1{6B}.
$$
Consequently
$$
 \begin{aligned}
 G'&\le-.22[p(r^2)'+(1-p)(s^2)']+.29(-p')(r^2-s^2)\\
   &=-.22\,\partial_B h_B(v^2)+.07(-p')(r^2-s^2)
    \le-.22^2+.07/6<-.03 .
 \end{aligned}
$$
This proves $L>G$ up to the threshold by integration.

When $r\ge a$, $b\ge2a-v\ge4a/3$. Since $1-p\le(b-v)/(2b)\le s/b$,
$$
 G\le s(A-s^2)_+/(4b)\le A/(8\sqrt3).
$$
Jensen's inequality and (1) give
$$
 L\ge .71[h_A(v^2)-v^2]\ge .71\cdot.22\cdot5A/9>A/(8\sqrt3) .
$$

**Third voter weakest.** After sorting the first pair, write the order as $(x,y,z)$ with $x<y$. If $z<y$ and $z\ge3x/4$, the previous comparison at $v=x/2$ moves $y$ to the end. Then sort the first two again.

Suppose instead $z<3x/4$. Compare inserting $z$ before and after $(x,y)$. In front, Jensen's inequality and (1) give a second moment of at least
$$
 h_{y^2}(h_{x^2}(z^2/4))\ge h_{y^2}(x^2/4)+.71^2 z^2/4.
$$
At the end the prior magnitude is at least $x/4$ after disagreement, and at least $K(x/2,x)\ge.73x$ after agreement, whose probability is at least $1/2$. Using $R\le1/4$, the extra second moment is at most
$$
 \frac{z^2}4\,\frac{1-(73/75)^2+8/9}{2}<.71^2 z^2/4.
$$
This completes the three-observation argument.

## Comparison of all seven-voter orders

Set $c=a_7$, $p=a_6$, $q=a_5$, with $3p\le c$. Before voter $c$ acts, the absolute bias is at most $p$. Whenever reached, that voter leaves magnitude at least $(c-p)/2\ge p$. All subsequent voters copy. Thus voter $c$ decides the verdict if reached, with conditional probability of correctness
$$
 \frac12+\frac c4+\frac{v^2}{4c}
$$
at incoming bias $v$.

In the first four positions voter $c$ is always reached. With three predecessors, the moment argument selects precisely $(a_4,q,p)$, with squared moment $M_*$. With two predecessors the best moment is $h_{p^2}(q^2/4)$ by the first-pair argument. This exceeds the one-predecessor maximum $p^2/4$, and prepending $a_4$ increases it strictly by the Jensen bound above. In particular
$$
 M_*>p^2/4+.70q^2/4.
$$

For later placement stop the weak prefix at the majority or immediately before $c$, whichever comes first. Let $T$ be the squared bias then. On early decision the correctness advantage is $\sqrt T/2$, since the decisive vote names the posterior favorite. Thus the expected correctness advantage is
$$
 c/4+\frac{\mathbb E T-\mathbb E[\mathbf1_{\rm early}(c-\sqrt T)^2]}{4c}.
$$
Unanimity through vote four has probability at least $1/8$, since each subsequent vote on a unanimous path agrees with probability at least $1/2$. Therefore the subtraction in the numerator is at least $(c-p)^2/8\ge p^2/2$.

Each weak vote of ability $b$ increases the conditional second moment by at most $b^2/4$. Also $h_{b^2}(t)\le3t/4+p^2/4$ for $t\le p^2$. The latter applies to a frozen history too. Hence
$$
 \mathbb E T\le\min\{(p^2+5q^2)/4,\ [1-(3/4)^6]p^2\}.
$$
If $q\le2p/3$, use the first bound and $(5-.70)q^2<2p^2$. Otherwise use the second and $1/2-(3/4)^6<1/4+.70/9$. Either way $\mathbb E T-p^2/2<M_*$. This excludes every placement after fourth, proving the theorem including all six ties.
