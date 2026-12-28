# The nonunanimous threshold

Use [the same notation](README.md). Suppose $r=K(-x/2,y)$ and $b=K(r,z)<U$. Among orders $(w,x,y,z,b,p,q)$ with $p>q$ and fixed sufficiently small weak triple, the largest weak voter must open.

## A tangent bound

Write $T_h f$ for the expected $f$ of updated absolute bias. For increasing convex differentiable $f$ and $0<v\le h/2$, put $s=K(v,h)$, $l=K(-v,h)$, $P=P(v,h)$, $\alpha=f'(h/2)$ and $\beta=f'(l)$. Then $l<h/2<s$ and
$$
 (T_hf)'(v)\ge\beta v/h+(\alpha-\beta)[P(s-h/2)]'
              \ge 3\alpha v/(4h).
$$
Indeed $P',s'>0$, $f(s)-f(l)\ge\alpha(s-h/2)+\beta(h/2-l)$ and
$$
 [Ps+(1-P)l]'=v/h,\qquad
 [P(s-h/2)]'=\frac{h(2-h^2)+4v+3hv^2}{8h}\ge\frac{3v}{4h}.
$$

Let $f(u)=T_b(|\cdot|/2)(u)$. Since $b>z/2$, $f'(z/2)=z/(4b)$. Apply the bound twice and [convexity](../opening/README.md) to $F=T_yT_zf$:
$$
 F'(x/2)\ge(3/4)^2\frac{x}{2y}\frac{y}{2z}\frac{z}{4b}
 =\frac{9x}{256b}.
$$
Correctness through five equals $H(w)=1/2+T_x F(w/2)$ since unanimity only suppresses a copy. After $x$ mean magnitude rises by $w^2/(8x)$. The tangent gives $H(w)-H(0)\ge9w^2/(2048b)$. The finite rational branches are analytic from the right near zero, so $H'(w)\ge(9/1024-o(1))w/b$.

## The emerging path

Condition on a positive opening vote. Only $++--$ and $+-++$ reach $b$ at equality in the limit. On the first,
$$
 m=K(K(-K(w/2,x),y),z)=b-Lw+O(w^2),\qquad 0<L\le1/16.
$$
The other replaces $w$ by $-w$ and forces copying. Each derivative $K_v(v,h)\le1/2$ at $|v|\le h/2$ since $2h^2-6v^2+v^2(h-v)^2\ge0$. The three priors at zero are $0,-x/2,r$ with $r<y/2$.

Only $++--+$ leaves vanishing bias. Here the favorite **leads** 3–2. With $\pi(w)$ the mass of $++--$ and $\pi(0)\le1/2$, set
$$
 R=\pi(w)P(-m,b),\qquad v=K(-m,b).
$$
Then $R'>0$, $R\le(1/64+o(1))w/b$, $Rv'=(\pi(0)L^2/4+o(1))w/b\le(1/2048+o(1))w/b$.

Correctness is $H+RG$, where $G=0$ for $v\ge p$ and otherwise
$$
 G=g(p,v)+P(-v,p)g(q,K(-v,p)).
$$
The respective bounds $3/(4p),1/(2p)$ on the absolute derivatives of $P(-v,p)$ in $v,p$, together with $g(q,\cdot)\le p/4$ and $K_v,K_p>0$, give $G_v\ge-1$, $G_p\le3/8$, $G_q\le1/4$. The expression is continuous at switches.

Hence $\partial_w(H+RG)\ge(17/2048-o(1))w/b$. As in the [unanimous exchange](README.md), first replace $e$ by $w$ in the sorted suffix at cost at most $3R(w)(e-w)/8$, then increase the opener to $e$. Improvement is at least
$$
 \frac{e-w}{4096b}\,[17(e+w)-24w-o(e)]>0.
$$
The errors are uniform in $p,q\le e$. The [rational checks](nonunanimous.py) verify both copying regimes by joint likelihood.
