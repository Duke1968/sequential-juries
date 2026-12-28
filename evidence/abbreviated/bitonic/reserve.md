# A triangular ADO region for 02431 and 12430

For a normalized order $(x,y,1,z,w)$ with $x,w\le y\le z$ and
$$
 2\max(x,w)+y\le3z/2,
$$
ADO strictly improves reliability. In particular, both 02431 and 12430 are eliminated when $2q+r\le3Y/2$.

Use the [small-voter formulas](small.md) with
$$
 b=y/z,\quad a=x/z,\quad p=a/b,\quad T=tz^2,\quad d=1/z,
 \qquad P_0=(2+p)/4,\quad Q_0=1-P_0.
$$
In the same units $z^2/64$, the baseline advantage of ADO over this order is at least
$$
 4-(1+T-T^2/4)b^2-3a^2 .
$$
Put $c_0=\min(b,3/4-b/2)$. Since $a,w/z\le c_0\le1/2$, the fifth vote cannot help after opening agreement. The conditional gain bound there is
$A=64/27-16Tb^2/9+T^2 b^2/3$.

## Disagreement bound

Put $m=M/z$, $m_0=(b-a/2)/2$ and $\kappa=64c_0^2/27$. We have $m_0\le m\le b/2$. The fourth gain is at most $2[f(d-m)+f(d+m)]$, with $f(s)=s(2-s)_+^2$, and the fifth gain at most $\kappa d$. Together they are at most
$$
 G=4-(b-a/2)^2+\kappa.
$$
For $d\le4/3$ use the fourth-gain bound $4(1-m_0^2)-(d-1)$ of the small-voter lemma. For $d\ge4/3$ use $64/27$, taking $d\le5/2$ since otherwise the smaller third-vote magnitude already exceeds $z$. Then
$$
 4-b^2-64/27-3\kappa/2>0
$$
by piecewise concavity and checking $b=0,1/2,1$.

When $b\ge9/10$ and $T\le1/8$, replace $\kappa$ in $G$ by $7\kappa/8$. Indeed $c_0\le3/10$ implies $\kappa\le 16/75$. The same estimates for $d\ge11/10$ suffice, as the slack for $11/10\le d\le4/3$ is at least $(1-\kappa)/10$, and for $d\ge4/3$ use $64/27+(13/8)\kappa<3$. For $d\le11/10$ we have $m\ge3/8$ and $t=Td^2\le121/800$. Thus the dissenting third voter leaves
$$
 k/z=\frac{d-m}{2-tM(1+M)}
 \le\frac{11/10-3/8}{2-(121/800)(3/4)}<2/5.
$$
The fifth vote cannot help on this history, since the next dissent leaves magnitude at least $(z-k)/2>3z/10$. The other third vote has probability at most $(1+M)(2+t/4)/4<7/8$, which proves the refinement.

## Two endpoint signs

Write $e=7/8$ in the refined case and $e=1$ otherwise. As $P\ge P_0$ and $A\le G$, subtract the conditional bounds weighted by $P_0,Q_0$. The resulting lower bound is
$$
 J(p,b)+\frac{b^2(4p-1)}9 T+\frac{b^2(1-p)}{12}T^2,
$$
where
$$
 J=\frac{44P_0}{27}-b^2(1+3p^2)+Q_0[(b-a/2)^2-e\kappa].
$$
This is concave in $p$ for fixed $b,T$ because
$$
 b^{-2}J_{pp}=-6+3(1-p/2)/4<0.
$$
At $p=0$ the bound is at least $22/27-(1/2+1/9)b^2-32c_0^2/27>0$ by piecewise concavity and checking $b=0,1/2,1$. At $p=1$, possible as the upper endpoint when $b\le1/2$, it is at least $(528-1957 b^2)/432>0$.

Otherwise the upper endpoint is $p=3/(4b)-1/2\ge1/4$. Both scale terms are nonnegative. With $e=1$ at this endpoint, direct substitution yields
$$
 27648 J=-19+\frac{1-b}{b}(31624b^2-40076b+14631).
$$
The quadratic exceeds $1000$ by completing the square. This suffices for $b\le9/10$. For $b\ge9/10$ we have $1/4\le p\le1/3$. If $T\ge1/8$, the last scale term is at least $(9/10)^2(2/3)/(12\cdot64)>19/27648$. If $T\le1/8$, the refinement adds $Q_0\kappa/8\ge(5/12)(3/25)/8>19/27648$. Both yield strict dominance.
