# Second–fourth exchange at small physical scale

**Lemma.** ADO or DADO strictly improves on 12430 whenever the greatest physical ability is at most $1/2$. The four relative abilities are unrestricted.

As in the [half-ability lemma](halfw.md), apply the [triangular comparison](reserve.md) when $2q+r\le3Y/2$. Otherwise exchange $y,z$ along the segment from $(x,y,1,z,w)=(q,r,1,Y,p)$ to $(q,Y,1,r,p)$. Use the notation there, in particular
$$
 t\le1/4,\quad a=x/(2y)\in[1/8,1/2],\quad b=y/z\ge1/2,\quad
 W=w/z\le 2ab\le1,\quad W'=w/y=W/b,
$$
$$
 p_0=(1+a)/2,\quad q_0=(1-a)/2,\quad \delta=ty^2a(1+a)/2,\quad
 Q=q_0(1-\delta),\quad p_0\le P=1-Q\le33p_0/32.
$$
Let $\kappa$ take the values $0,.07,.34$ according as zero, one or both of $W,W'$ exceed $1/2$. We prove on each smooth piece
$$
 D=\frac{16}z(V_z-V_y)+2b<2+\kappa(b-1). \tag{1}
$$
Indeed the term $\kappa(y-z)$ integrates to zero by symmetry. All terminating decimals denote exact rationals.

## Cases covered by the earlier estimates

* For $z\le K(M,1)$ the [copying calculation](inactive.md) bounds $D$ by $5/3+8/85+.071b$, since $tx^2 b/2\le .071b$ by $x\le z\le.75$. This suffices for $b\le1$, and for $b\ge1$ the original $D<2$ suffices.
* For $z>K(M,1)$ and $W\le1/2$, the local bounds in the [half-ability lemma](halfw.md) apply. We need only allow the additional cost $.07(1-b)$ when $W'>1/2$, so $a>1/4$. Use $b\ge 1.5/(1+4a)$.
  * For nonpositive split fifth contribution and $d>1.8$ the bound $B_*\le1.368$ there suffices even with cost $.035$. For $d\le1.8$ and $a\le.3$, the bound including cost in (4) there is at most $.713+.234^2/(12\cdot.35)+.07(1-1.5/2.2)<.75$. Above $.3$ use $B_*\le3+l-3l^2+(1.25-2.75l)_+^2/11\le3.16$, $l=d-1$, by maximizing first in $m$, then in $l$. The resulting bound $1.91q_0+a^2/3+.026p_0+.07(1-1.5/(1+4a))$ decreases from below $.74$.
  * For positive split fifth contribution the final bound there, including cost, is
$$
 -2a^2/3+(11987a+22897)/34000+.07(1-1.5/(1+4a))<.75
$$
by concavity and the tangent at $.325$, with value below $.742$ and slope of absolute value below $.002$.

Henceforth $z>K(M,1)$, $W>1/2$. The weight change on fourth gains costs at most $a^2/3$ as before. Discard both nonpositive split fifth weight changes. We need bounds on the agreement and split derivatives.

## Agreement

Use $u=U$, $n=K(-u,1)/z$ and $R,\nu,\eta,C$ from the [copying calculation](inactive.md). Then
$$
 1/8\le n\le 1-.42b\le.8,
$$
since $K(M,1)-K(-U,1)\ge(1-7t/11)(U+M)/2\ge.42y$. By (2) in the [half-ability lemma](halfw.md), the part through vote three combined with the agreement fourth derivative is at most
$$
 P[1.275-1.5(n-.5)^2].
$$
Put $T=tz^2$, $K=2+Tn(1-n)$, $E=WK$, $g=(1-(1+n)/E)_+$, and $\chi=Cz/P\le2a^2/[(1+a)W]$. Differentiating $16H/z=(1+n)Eg^2$, the agreement fifth contribution including its weight change, divided by $P$, is
$$
 I=R(1+\nu)Eg(3g-2)+(\eta-R+\chi R)(1+n)Eg^2+
 RWT(n+\nu-2n\nu)(1+n)g(2-g).
$$
At fixed $\chi$ this is convex on $W\ge W_0=(1+n)/K$. The coefficient of $(1+n)^2/E$ is
$$
 3R(1+\nu)+(\eta-R+\chi R)(1+n)-RT(n+\nu-2n\nu)(1+n)/K>0
$$
by $0\le\nu\le1/4$. Use the chord from $W_0$ to $1$, with $\Gamma=-I(1)/(1-n)$, to obtain
$$
 I\le-\Gamma\left(2W-1-n+\frac{Tn(1+n)(1-W)}{1+Tn}\right)_+ . \tag{2}
$$
We claim $\Gamma\ge n-.22$, improved to $n-.20$ when $W\ge.75$. Use respectively $c=2/3,4/9$ as upper bounds on $\chi$. At $W=1$,
$$
 .695n\le R\le n,\quad .155n\le R\nu\le n/4,\quad
 \eta\le.282,\quad (1-n)/2\le g\le g_*=(1-n)(1+n/4)/2 .
$$
These follow from $u\le.75$ and $(1-tu^2)/2\le U_y\le1/2$. Thus $\Gamma/(1+Tn)$ is bounded below by
$$
 A=.85n(2-3g_*)+[.695(1-c)n-.282](1+n)g_*
 -n[n+(1-2n)_+/4](1+n)(1.5+.5n)/8,
$$
using only $c=2/3$ for $n\ge.5$ so the square bracket is negative. For $n\ge.5$, expansion at $.5$ gives $A+.20-n\ge.039+.38h+.68h^2$, $h=n-.5\le.3$. For $n\le.5$ let $h=n-.25$. For either pair $(c,v)=(2/3,.22),(4/9,.20)$ and either $j=0,1$,
$$
 (1+jn/4)A+v-n\ge .0048-.108|h|+.89h^2>0 .
$$
Indeed the coefficients of $h^2,h^3,h^4,h^5$ are respectively at least $.974$, at most $.295$ in absolute value, at most $.1$ in absolute value and at most $.02$ in absolute value. This proves the claim by linearity in $T$.

Write $f=1.5(n-.5)^2-I$. Then $f\ge0$ throughout. Indeed $I>0$ requires $n<.22$ and $I\le.095(1-n)$ by the chord. We shall also use the following estimates.

* For $W\le.75$, $f\ge1.5(.42b-.5)_+^2$. If $I\le0$ this follows from the bound on $n$. Otherwise use $f\ge1.5(.28)^2-.095(7/8)>.034$ and $b\le37/24$. To see the latter, the bound $V\le33/32$ in the split calculation of the half-ability lemma gives $(3-a)b\le4.125$, and $ab\le.5$.
* For $W\ge.75$ put $u_0=2W-1.5$. In (2) the additional summand inside the positive part is at most $.015$ when $n<.20$, whereas $2W-1-n\ge.3$ then. Thus $-I\ge(n-.205)(2W-1-n)_+$, since $.075\cdot.015\le.005\cdot.3$. Dropping the positive part on the right, with $h=n-.5$, gives
$$
 f\ge .5h^2+(u_0-.295)h+.295u_0\ge .295u_0-.5(u_0-.295)^2 . \tag{3}
$$
  If $b\ge2W$ then $u_0\le1/24$ and $h\le-.13-.42u_0$. Substitution in the first quadratic gives $f\ge.046+.32u_0$.

## Split

Let $F_+,F_-$ be the two conditional derivatives on split openings, including the probabilities of the third vote and the gains after it. The [endpoint lemma](split-endpoints.md) gives
$$
 Q(F_++F_--1.25)\le q_0(H(W)-1.25)
$$
where $H$ is linear between successive values $2.97,3.28,4.04$ at $W=.5,.75,1$.

## Integration

In view of $f\ge0$ and $.025P\le.026p_0$, it now suffices to prove
$$
 q_0(H-1.25)+a^2/3+p_0(.026-f)-\kappa(b-1)<.75. \tag{4}
$$

* When $W'>.5$ use $b\ge W/(2a)$ and $\kappa=.34$. Insert $f\ge0$ up to $.75$ and (3) thereafter. The bound is affine and then convex in $W$, so check $.5,.75,1$ using (3) at the middle point since it is the weaker estimate there. Each result is concave in $a$. At $.38,.43,.38$ respectively the values are below $.716,.734,.737$ with slopes of absolute value below $.015$. The tangents suffice.
* When $W'\le.5$, we have $2W\le b\le37/24$, $\kappa=.07$. Up to $W=.75$ use $f\ge1.5(.42b-.5)_+^2$ and $a\ge W/(2b)$ in the decreasing bound in $a$. With $H-1.25=1.1+1.24W$, the resulting quadratic increases up to $W=b/2$ even if that endpoint exceeds $.75$ (the derivative is at least $.465-.155-.277/b$). Inserting $W=b/2$ gives
$$
 .375(1.1+.62b)+1/48+.625[.026-1.5(.42b-.5)_+^2]-.07(b-1)<.75
$$
  by checking the increasing expression at $37/24$. Above $W=.75$ use $a\ge3W/(8.25+W)\ge.25$ by $(3-a)b\le4.125$. With the stronger bound following (3), the result is at most
$$
 .375(2.03+1.52u_0)+1/48-.625(.020+.32u_0)-.07(.5+u_0)<.75
$$
  since $u_0\le1/24$.

This proves (1) and hence the exchange.
