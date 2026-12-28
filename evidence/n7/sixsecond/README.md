# Excluding 235641 by exchanging the second and fifth voters

**Theorem.** Use the [stopped six-vote score](../single/README.md), normalize by $p=a_6$, and take $t=p^2$, $C=a_7/p\ge2$. For $0<d<x<y<c<1$ we have
$$
 V_4(x,c,1,C,y,d)>V_4(x,y,1,C,c,d).
$$
The score notation here uses normalized inputs. This is exactly $245631$ beating $235641$.

**Corollary.** Of the ten [lists](../twofold/README.md) $xyz6cd$ with increasing opening and decreasing end, only $345621,245631$ can maximize $V_4$. The [third–fifth comparison](../sixthird/README.md) forces $z=5$. The [first–sixth comparison](../sixend/README.md) forces $d=1$. The remaining choices for $(x,y,c)$ are $(3,4,2),(2,4,3),(2,3,4)$, and the last loses by the theorem.

## Proof

Use the [third–fifth notation](../sixthird/README.md) for $D,K,P,u,M,k,W,G$, with $z=1$ fixed. Increase $y$ while decreasing $c$ at unit speed until they exchange. Put $X=x/2$. Throughout $d\le x\le\min(y,c)$ and $0<t\le1/C^2$. For the scaled score
$$
 4C[(V_4-1/2)/p-C/4]=\mathbb E u^2+\mathbb E G
$$
the [moment comparison](../topfive/second.md) gives
$$
 \partial_y\mathbb E u^2 \ge A y,\qquad A=(3-t)(1-tX^2)/8.
$$
Indeed in that proof $H$ is convex in the squared magnitude with slope at least $(3-t)/4$. After applying the secant bound the remaining weights sum to at least $(1-tX^2)/4$ for differentiation in $y^2$.

Set $\lambda=11/32$. We prove
$$
 (\partial_c-\partial_y)\mathbb E G < \lambda c+(A-\lambda)y . \tag{1}
$$
The right side is positive since $A\ge\lambda(1-c^2/16)$ and $c,y\le1$. Thus (1) holds when $C\ge23/8$ or $c\le9/16$, since then $k\ge(C-7/8)/2\ge c$ or $k\ge9/16\ge c$ respectively. At all interior smooth points (1) gives a strict lower bound $\lambda(y-c)$ on the score derivative along the path. This integrates to zero. The score is continuous and piecewise rational with the copying extension, so strict improvement follows.

## Calculation of the cost in (1)

For a sign $e=\pm1$ at vote two, and $a=\pm1$ at vote three relative to vote two, put
$$
 v=K(eX,y),\quad v_y=2(1-tX^2)/D(eX,y)^2,\qquad
 u=K(av,1),\quad u_y=a v_y K_v(av,1).
$$
Let $G_{ea}$ denote the corresponding tail gain with the branches specified by the [tally table](../sixthird/README.md). On $k<c$, write $\delta=c-k$, $r=k/c$, $m=t(C+2u)$, $J=u_y(1-mk)/M$. Thus $J=(\partial_c-\partial_y)k$. The fifth term is $G_0=W\delta(1-r)/4$, with
$$
 (G_0)_c=W(1-r^2)/4,\qquad
 (G_0)_u=(1-r)[M(3k-c)-m(C-u)(c+k)]/4\ge0
$$
by the [fifth-gain lemma](../topfive/README.md). Each surviving sixth term has form $W P_* d b^2$, where $P_*=P(\sigma k,c)$, $w=K(\sigma k,c)$, $b=(d-w)_+/(2d)$, and $\sigma=\pm1$. Its contribution to $(\partial_c-\partial_y)G_{ea}$ is
$$
 [u_y(M+(C-u)m)P_*+W((P_*)_c+J(P_*)_k)]d b^2
 -W P_* b(w_c+Jw_k).
$$
On $k\ge c$ the gain vanishes. At a threshold crossed by a box include zero as well as the active formula.

Let $G_e$ be the third-ballot average of $G_{ea}$. For its derivative difference, average the preceding expressions, including $(G_0)_c-u_y(G_0)_u$, then subtract $v_y P_v(v,1)(G_{e+}-G_{e-})$. Now average over vote two and add
$$
 B=\frac{X[2-t(y^2+X^2)]}{4y^2}(G_+-G_-).
$$
This accounts for both changes of probability and gives the left side of (1).

For $y\le1/2$ use $B\le y/40+3/256$ to avoid a small denominator. Indeed the vote-five part of $G_+-G_-$ is bounded above by $Xy/5$ by the [slope and squared-magnitude bounds](../topfive/second.md). Its coefficient in $B$ is at most $x/(4y^2)$. For vote six discard the subtracted nonnegative gain. Following opening agreement and third confirmation no gain is possible since $H\ge k\ge9/16>d$. Third dissent has probability at most $1/2$ and gives $u\le1/2$, hence $k\ge3/4$. Then $W Q\le2k(1-k)\le3/8$ on $k<c$. Multiplying by $d/4$ and the preceding probability and coefficient gives at most $3/256$.

## Reproduction

The [verifier](verify.cpp) starts with $x,y,d\in[0,1]$, $c\in[9/16,1]$, $t\in[0,1/4]$, $C\in[2,23/8]$. It propagates $d\le x\le\min(y,c)$ and $tC^2\le1$. It bounds the derivatives above using outward-rounded arithmetic at scale $2^{-24}$ and the [monotone update bounds](../sixend/README.md). If the upper endpoint for the prior exceeds the lower endpoint of an ability, a negative formal lower bound on dissent is replaced by zero. A confirmation probability bound above one is harmless since the weighted average of the upper endpoints is maximized by moving the probability toward the larger one. For $y$ touching zero use $X/y\in[0,1/2]$ and the preceding bound on $B$. The active and copying formulas agree in value. A threshold followed on an entire segment uses the copying derivative.

Run `sh n7/sixsecond/run.sh` to compile with overflow traps. Repeated closed bisections give 4,325,774 successful boxes of maximum depth 43, excluding empty boxes. The [rational checks](check.py) independently compare the two permutations at fixed profiles.

