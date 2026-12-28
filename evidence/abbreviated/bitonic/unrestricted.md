# Completing the second–fourth exchange

**Lemma.** Either ADO or DADO strictly improves on 12430 throughout the strict domain.

Apply R at $2q+r\le1.5Y$. Otherwise $r>Y/2$, so X suffices if $Y\le1/2$ because $K(M,1)\ge1/2$. Use AQ for $t\le1/4$ and then BA for $q\le.35Y$. Otherwise start from $(x,y,1,z,w)=(q,r,1,Y,p)$ and increase $y$ to $Y$ while decreasing $z$ to $r$. Put
$$
 a=x/(2y),\quad b=y/z,\quad W=w/z,\quad W'=w/y,\quad
 k=.68-.26t,\quad C=(W-.5)_+-b(W'-.5)_+ .
$$
Then $a\in[.175,.5]$, $b\ge.5$, $W\le 2ab$, $W'\le2a$. We will prove on each smooth piece that
$$
 D=\frac{16}z(V_z-V_y)+2b<2+k C . \tag{1}
$$
The benefit of $C$ is that $z C=(w-z/2)_+-(w-y/2)_+$ changes sign under the interchange of $y,z$. So does $y-z$. Integrating $16(V_y-V_z)>2(y-z)-kzC$ proves strict improvement to DADO. At the switches the value is continuous by A.

## Copying after split and confirmation

If $z\le K(M,1)$, X gives $D<2$. We need more only when $C<0$. Then $b<1$, $W'>.5$, $a>.25$, and $C\ge-(1-b)/2$. Use the estimate of X with $P\ge(1+a)/2$ and with the baseline bounded by $tx^2b/2\le.28125tb$ since $x\le z\le.75$. This gives
$$
 D+k(1-b)/2\le5/3-a/3+8/85+.28125tb+k(1-b)/2<2,
$$
since the last two terms sum to at most $.3075$.

## Informative fourth vote

Assume $z>K(M,1)$. With $p_0=(1+a)/2$, $q_0=(1-a)/2$, $\delta=ty^2a(1+a)/2$, put
$$
 H(W)=(1-\delta)(F_++F_-)+1.25\delta .
$$
Here $F_\pm$ are the two conditional split derivatives in AQ, including the third-vote masses but excluding derivatives of the opening masses. Let $g$ be as in BB, $g_*=\min(g,.025)$, $G=g_*+(g_*)_+/8$. Then
$$
 D\le1.25+q_0[H(W)-1.25]+p_0 tG+a^2(1-.7t)/3. \tag{2}
$$
In fact BB, including its cap, bounds the baseline with agreement, and $p_0\le P\le9p_0/8$. BM bounds the agreement fifth term including its weight change by zero. The two split fifth weight changes are nonpositive.

For the remaining fourth weight change use the first derivative in AF. At $t=0$ it is at most $2/3$. With $n$ held fixed, at $t=1$ the formula is
$$
 (1-n)[2n(1-u)^2-3(1-u^2)(1-n)] .
$$
This is convex in $u$. At $u=0$ it is at most $.2$ by completing the square and at $u=.75$ it is at most $.125$. Affinity in $t$ and $(-P_y)(U-M)\le a^2/2$ give the last term of (2).

## Two bounds on the split

For $W\le.5$ we have
$$
 H(W)\le H_0=3.128+.168t .
$$
When the sum of the conditional fifth derivatives is nonpositive, use BC. For $d>1.8$ the fourth derivative is at most $1.368$. Otherwise BC bounds $H(W)$ by $3+f(m,t)$, with $f<.128+.168t$ through $m=5/16$ and decreasing thereafter. Here $m=q_0b<.9$ since $b<2$. When the fifth sum is positive, BK and BL give $H(W)<3.043+.24t\le H_0$. Moreover in both cases the right side of (2) is strictly below $2$ for $W\le.5$, by the original comparisons with $E(a,t)$ in BC and BL. These are local bounds requiring only $W\le.5$ at the current point.

For $W\ge.5$ the function $H$ is convex in $W$, even if the extension to $1$ takes $w$ past $x$. Indeed both fifth terms are active since $1-Tn(1+n)/2\ge1-n$ in the notation of AQ. The reciprocal coefficient there has sign given by
$$
 3R(1-\nu)+(\eta-R)(1-n)+
 RT(n+\nu+2n\nu)(1-n)/(2\beta).
$$
By BK, $\ell\le(1+2/9)^2/(2-1/2)<1$, hence $|\nu|\le1/2$, $|\eta|\le3/4$. For dissent $\nu,\eta\ge0$, so the expression is positive. For confirmation $R\ge n\ge1/2$, $\nu\le0$, $n+\nu+2n\nu\ge-1/2$ and $\beta\ge1-n$, which also give positivity. The remaining dependence is affine. The two endpoint estimates BN and BO give
$$
 H(1)\le H_1=(2.4-.16t)+1.47=3.87-.16t .
$$

## Comparing the endpoints

For $W\le.5$, if $a\le.25$ then $C=0$. For $a\ge.25$, $b\ge W/(2a)$ implies $C\ge1/(8a)-.5$. For $W\ge.5$ the same relation implies
$$
 C\ge\min(W-.5,W/(4a)-.5).
$$
This minimum is affine in $W$ at fixed $a$. By convexity it suffices to compare (2) at $W=.5,1$. At $.5$ use the preceding local bound when $a\le.25$. For the other cases we need
$$
 .75+k\min(W-.5,W/(4a)-.5)
 -q_0(H_i-1.25)-p_0tG-a^2(1-.7t)/3>0 \tag{3}
$$
with $i=0,1$ respectively. In particular the comparison at $.5$ covers all $W\le.5$ requiring a negative correction.

The following two upper bounds on $G$ both follow from its piecewise linear formula,
$$
 G\le .84a-.288625,\qquad G\le.028125 .
$$
For the first note $g\le.84a-.29175$ and $(g_*)_+/8\le.003125$. All comparisons are affine in $t$ so use $t=.25,1$.

At $W=1$, $a\le.25$, take the first bound. The left side of (3) is then bounded below by a concave quadratic in $a$. At $.175,.25$ its values exceed $.0056$ for both $t$ endpoints.

For $.25\le a\le.5$ multiply (3) by $a$. Through $.375$ use the first bound on $G$ and put $u=a-.35$. Above $.375$ use the second and put $u=a-.38$. Substitution gives the following lower bounds for the resulting cubics by using $u\le.025,.12$ respectively in the negative cubic term.

| $W$ | $t$ | $.25\le a\le.375$ | $.375\le a\le.5$ |
|---|---|---|---|
| $.5$ | $.25$ | $.00124-.00269\lvert u\rvert+.482u^2$ | $.00191+.0867825u+.609u^2$ |
| $.5$ | $1$ | $.00321-.00667\lvert u\rvert+.188u^2$ | $.00381+.22641u+.882u^2$ |
| $1$ | $.25$ | $.00304-.0963171875u+.812u^2$ | $.00104+.0075825u+.939u^2$ |
| $1$ | $1$ | $.00861-.06876875u+.395u^2$ | $.00755+.17673u+1.089u^2$ |

For example the first cubic is $.0012419140625+.0026828125u+.492078125u^2-.38u^3$. The left column is positive by completing squares for the first two rows and using $u\le.025$ for the others. In the right column use $u\ge-.005$. Thus (3) holds throughout, proving (1) and the lemma.
