# Small physical scale and a fifth ability up to half the third-ranked ability

**Lemma.** If $a_5\le1/2$ and $p\le r/2$, ADO or DADO strictly improves on 12430. The fourth ability may approach the greatest ability arbitrarily closely.

Apply the [triangular comparison](reserve.md) when $2q+r\le3Y/2$. Otherwise $q>Y/4$, $r>Y/2$. We again integrate the [straight exchange inequality](inactive.md)
$$
 \frac{16}z(V_z-V_y)+2y/z<2. \tag{1}
$$
Only the region $K(M,1)<z$ needs proof. Put $t=a_5^2\le1/4$, $a=x/(2y)$, $j=ty^2$, $b=y/z$, $d=1/z$, $W=w/z$. Then
$$
 1/8\le a\le1/2,\quad 1\le d<2,\quad b\ge 3/[2(1+4a)],\quad W\le\min(1/2,2ab).
$$
Indeed $2x+\min(y,z)>3\max(y,z)/2$ persists throughout the path. Write
$$
 p_0=(1+a)/2,\quad q_0=(1-a)/2,\quad
 \delta=ja(1+a)/2,\qquad P\le33p_0/32,\quad Q=1-P=q_0(1-\delta).
$$
Here $P$ denotes agreement probability. All finite decimals below stand for exact rationals.

## Opening and agreement terms

The cost from changing the opening weights is at most $a^2/3$. To see this use the [opening weight derivative](inactive.md). The derivative with respect to an incoming magnitude $u\le3/4$ of the conditional fourth gain multiplied by $16/z$ is, on the active piece,
$$
 2n(1-n)[2-t(1+2u-u^2)]-[2+t(1-3u^2)](1-n)^2,
 \qquad n=K(-u,1)/z .
$$
For $n\le1/4$ this is negative. Otherwise its coefficient of $t$ is nonpositive, since $2n(1+2u-u^2)\ge(1-n)(3u^2-1)$ when $3u^2>1$. Thus it is at most $2/3$. Multiply by $(-P_y)(U-M)\le a^2/2$. The other split history has nonpositive weight cost, as do both split fifth corrections. There is no fifth correction after agreement because $W\le1/2$.

Put $u=U$, $n=K(-U,1)/z$. At any scale, adding the opening fractions gives $U+M\ge y$, while
$$
 K(M,1)\ge(1+M)/2-tM/4,\quad
 K(-U,1)\le(1-U)/2+\frac{tU(1+U)}{2(2+U)}
 \le(1-U)/2+7tU/22 .
$$
Indeed $U\le3/4$ and $2-tU(1+U)\ge(1-U)(2+U)$. Hence $K(M,1)-K(-U,1)\ge(1-7t/11)y/2\ge.8y/2$ for $t\le1/4$. Thus $1/8\le n\le.8$. Denote by $F$ the conditional agreement fourth derivative in (2) of the [copying proof](inactive.md). We claim
$$
 F+\frac{2y-16B_y}{zP}\le1.25+\epsilon-1.5(n-.5)^2,
 \qquad
 \epsilon=\begin{cases}0,&a\le.21,\\ .025,&a>.21.\end{cases} \tag{2}
$$
Here $B$ is the baseline through vote three. Write $R=1.025$ for $a\le.21$ and $R=1.27$ otherwise. The baseline term on the left is at most
$$
 tx^2y/[z(1+a)]\le txy/(1+a)\le tRu^2
$$
since $u\ge16y(1+a)/33$ and $2a(33/16)^2/(1+a)^3\le R$.

For $D_n=(1+4n)(n-.5)^2$, direct use of the fourth derivative formula gives
$$
 F\le1.25-D_n+\frac{t(1-n)}2[1+n-4n(1+2n)u-cu^2],
$$
$$
 c=\begin{cases}
 3+5.4n+6.4n^2,&n\le7/22,\\
 4.9-.6n+6.4n^2,&n\ge7/22 .
 \end{cases}
$$
Indeed $(1+u)[4-tu(1+u)]\ge4+3.2u$. The coefficient of $2U_y$ in the derivative after removing $1-n$ is $1-3n+t[1-3u^2+n(1+4u+u^2)]/2$. If $n\le1/3$ it is nonnegative, replacing the possibly negative bracket by $-11/16$ for $n\le1/4$ and using its positivity beyond $1/4$. Otherwise use $1-2U_y\le tu^2$. The resulting coefficient available for $c$ is $3-n+6.4n(1+n)-(6n-2)_+$.

It remains to check at $t=1/4$
$$
 G=\epsilon+(4n-.5)(n-.5)^2
 -[(1-n)(1+n-4n(1+2n)u-cu^2)+2Ru^2]/8\ge0 .
$$
This expression increases in $u$. In fact $(1-n)c\ge2.54$ up to $.6$ and is at least $1.70$ thereafter, while $4n(1-n)(1+2n)\ge1.408$ on $[.6,.8]$. For $n\le7/22$ insert $u=1-2n$. Up to positive factors the two results are
$$
 -512n^5+912n^4+304n^3-876n^2+292n-21,
 \quad -1280n^5+2280n^4+760n^3-2288n^2+828n-67.
$$
Both are concave and positive at $1/8,7/22$.

For $n\ge7/22$ use $u/z\ge(24/33)(1+a)/(1+4a)$ and $nu\ge (u/z)(1-u)/2$. Thus insert $19/(80n+19)$ for $a\le.21$, and $2/(11n+2)$ otherwise. With $h=n-.5$ the two numerators after clearing positive denominators are
$$
\begin{aligned}
 &2048000h^5+3731200h^4+2170736h^3+430264h^2+4917h+103,\\
 &1548800h^5+2670800h^4+1497760h^3+297320h^2+10520h+521.
\end{aligned}
$$
Using $h\ge-2/11$ in the quintics, the terms of degree at least two are at least $60000h^2$ in each expression. Indeed the resulting quadratic factors increase from the left endpoint. Both remaining quadratics have negative discriminant. This proves (2).

## Two posteriors after a split

Let
$$
 m=q_0 b,\quad M=zm/(1-\delta),\quad
 s=K(-M,1)/z,\quad v=K(M,1)/z,\quad
 S=(d-m)/2,\quad V=(d+m)/2 .
$$
The capital letters $S,V$ here are local to this calculation. We have $s<v<1$ and $v\le V\le33/32$. For the latter signs use $2+tM(1-M)\le33/16$, and
$$
 2\delta/t\le(1-M)(1+zm)=1-M^2-\delta M(1-M).
$$
Indeed $\delta\le3/32$, $M\le1/2$. For $a\le.45$ the left side is at most $.45(1+.45)$, and otherwise use $M\le.55/[2(1-3/32)]$.

Let $T$ denote the conditional fourth gain after a split differentiated by $(16/z)(\partial_z-\partial_y)$. Both fourth votes are informative. The conditional value through vote four is $z/4+\mu/(4z)$, where $\mu$ is the expected squared third magnitude. With $c=3-t+t^2/4\ge11/4$ we have
$$
 4\mu\ge1+cM^2,\qquad 2\mu'\ge cM.
$$
These follow from the [baseline identity](small.md) at opening abilities $2M,1$. More explicitly $4\mu=1+M^2[c+i(16-8t+t^3-ci)/(64-(16+4t)i+i^2)]$ with $i=4tM^2$. The added fraction increases, since its numerator increases and denominator decreases. Subtracting the third value $(1+M^2)/4$ gives
$$
 T\le 4d-d^3-\frac{11d}4(M/z)^2+2M_y(M/z)(4-11d/4).
$$
With
$$
 B_*=4d-d^3-11dm^2/4+(4-11d/4)m
$$
we therefore have
$$
 QT\le q_0 B_*,\qquad
 Q(T-1.25)\le q_0(B_*-1.25)\quad(d\le1.8). \tag{3}
$$
Indeed $1\le2M_y=(1-ja^2)/(1-\delta)^2\le1+2.5\delta$, and $m\le d/2$. The needed sign $4d-d^3-1.25\ge1.25d(4-11d/4)_+$ follows on $[1,16/11]$ by positive derivative of the difference, and on $[16/11,1.8]$ at the two endpoints.

## Nonpositive fifth contribution

Suppose first that the sum of the conditional split fifth derivatives is nonpositive. For $d>1.8$, $B_*\le4d-d^3\le1.368$, so (2) and the first part of (3) suffice. For $d\le1.8$ the left side of (1) minus $1.25$ is at most
$$
 q_0(B_*-1.25)+a^2/3+p_0[33\epsilon/32-1.5(n-.5)^2]. \tag{4}
$$
For $a\ge.3$ use $B_*\le3+1/12+25/176$ by maximizing the two quadratics $d-1-3(d-1)^2$ and $1.25m-2.75m^2$. The upper bound decreases in $a$ and is less than $.75$ at $.3$.

For smaller $a$ put
$$
 l=d-1,\quad r=.75(1-a)/(1+4a),\qquad
 \eta=(128/165)(.3+.6r).
$$
Here $m\ge r\ge21/88>5/22$. Consequently
$$
 B_*\le3+1.25r-2.75r^2+[1-2.75r(1+r)]l-3l^2.
$$
Also $u/z\ge\lambda=(32/33)(.3+.6r)$ and $\eta=.8\lambda$. Since $K(-u,1)$ decreases with $u$,
$$
 n\le\frac{d-\lambda}{2-\lambda(1+\lambda)/4},
 \qquad (n-.5)^2\ge(\eta-l)_+^2/4
$$
by $\lambda\le.55$. Thus (4) is at most $I+Kl-3q_0 l^2$, where
$$
 I=q_0 f+a^2/3-p_0 g,\quad
 f=1.75+1.25r-2.75r^2,\quad
 g=3\eta^2/8-33\epsilon/32,
$$
$$
 K=q_0[1-2.75r(1+r)]+.75p_0\eta .
$$
Use $q_0=10r/(3+16r)$, $a=1-2q_0$. With either constant $\epsilon$, $I$ is concave and $K$ decreases. Indeed
$$
 I''=q_0''(f+g-4a/3)+q_0 f''-p_0g''+2q_0'(f'+g')+8(q_0')^2/3<0
$$
since $q_0''\le-3.2q_0'$, $q_0'\le.65$, $f+g-4a/3\ge1.3$, $f'\le0$, $g'\le.16$. For $K$ use $1-2.75r(1+r)<.75\eta$, $q_0\ge.35$.

For $1/8\le a\le.2$ take $\epsilon=0$ and use the tangent to $I$ at $r=.42$ where $I<.741$, $|I'|<.011$. This gives $I<.742$, while $K<.086$ at $r=1/3$. On $[.2,.25]$ and $[.25,.3]$ take $\epsilon=.025$ as an upper bound. Here $I$ increases in $r$ since $I'(1/3)>0$. Checking $I$ at the upper and $K$ at the lower $r$ endpoint gives respectively $I<.74$, $K<.174$ and $I<.713$, $K<.234$. Each of the three estimates gives $I+K_+^2/(12q_0)<.75$.

## Positive fifth contribution

Write $\sigma=+1$ for dissent ($n=s$) and $-1$ for confirmation ($n=v$), and put
$$
 D=2-\sigma tM(1+\sigma M),\quad k=(1-\sigma M)/D=nz,\quad
 R=nD^2/4,\quad h=1-n.
$$
Then $zR$ is the third-vote probability, and
$$
 \nu=-k_y=\frac{\sigma M_y[2-t(1+2\sigma M-M^2)]}{D^2},\qquad
 \eta=-(zR)_y=\sigma M_y[2+t(1-3M^2)]/4.
$$
Put $E=2W\le1$, $E_n=W[2-tk(z+k)]$, $g=(1-h/E_n)_+$. The conditional fifth gain including the third-vote probability is $z^2RhE_ng^2/16$. Applying $(16/z)(\partial_z-\partial_y)$ gives
$$
 R(1-\nu)E_ng(3g-2)+(\eta-R)hE_ng^2
 -RWtz^2(n+\nu+2n\nu)hg(2-g).
$$
Here $|\nu|\le.305$ and $|\eta|\le.344$, since $2[2-t(1+2\sigma M-M^2)]\le D^2$ and $M_y=(1-ja^2)/[2(1-\delta)^2]\le512/841<.61$ by $\delta\le3/32$. Consider the last term. It is nonpositive on dissent. On confirmation it can be positive only if $v<.8$, and is then at most
$$
 v E_n h g\,(1.064/3)(.305-.39v)_+
$$
since $R\le1.064v$ and $Wtz^2/E_n\le1/6$. For $g\le1/2$ it cannot make the total confirming contribution positive because $3g-2\le-1/2$. For $g\ge1/2$ it is absorbed by $.25(1-v)hE_n g^2$, since $.71(.305-.39v)_+\le.25(1-v)$.

On dissent $R\ge.82s$, $1/4\le s$, and $.19\le\nu\le.305$. If $s\le.45$, $g\le s$ gives a nonpositive term since $.695(2-3g)\ge(.344/(.82s)-1)_+hg$. Otherwise $\eta\le R$, so a positive contribution requires $g>2/3$. By contraction of the two third magnitudes,
$$
 v-s\ge(1-t/2)M/z\ge7m/8,\quad
 1-s\ge1-v+E H,\qquad H=7(1-a)/(64a).
$$
The first bound follows by subtracting the two posterior fractions. Thus $g\le1-H$ and $Es\le E(1-EH)\le1-H$ whenever $H<1/3$. The upper bound on the dissent contribution is
$$
 C_s=.81(1-H)^2(1-3H)_+\le2(a-21/85)_+,
$$
where the last inequality uses $\max_a(71a-7)^2/a^3$ on $a\ge21/85$, attained at $a=21/71$.

On confirmation $R(1-\nu)\le1.37v$, $R-\eta\ge v+.25$. The latter leaves $1.25v$ after the absorption. For $h=1-v$ and a positive term, $h<E/3$ and the upper bound is
$$
 \Delta(v,E)=v[1.37(E-4h+3h^2/E)-1.25h(E-2h+h^2/E)].
$$
Indeed the bracket increases in $E$ and decreases in $h$ on $0\le h\le E/3$. If the dissent term is positive then $h/E<1/3-H\le1/3-7/64$, which also implies $\Delta(v,E)>0$. Hence in the case of a positive sum we have $h<E/3$ and may bound the confirming term by $\Delta(\min(V,1),E)$.

Expand $B_*$ using $S=V-m$. Put $e=S-.5$, $L=(V+.5)^2/4$, $G(V)=-1+8V-3V^2-4V^3$. Then
$$
 B_*-1.25=G(V)+L(V-.5)-Le-[3+(V-.5)/4+3.75e]e^2.
$$
Since $S\ge9/32$ and $V>2/3$, the square bracket exceeds $2.15$. Thus
$$
 B_*-1.25+\Delta(\min(V,1),1)
 \le G(V)+L(V-.5)+L^2/8.6+V^2[1.37(3V-2)-1.25(1-V)V]
 \le1.815-2(V-.78)^2. \tag{5}
$$
For the first bound complete the square and use $V\ge1$ directly if needed. For the second put $h=V-.78\in[-.114,.252]$. The slack is at least $.011-.013|h|+h^2(1.06-3.05|h|-1.26h^2)>0$ by expansion and completing squares.

If $d>1.8$, use the first part of (3), with extra cost $1.25q_0\delta$ when passing to (5). This is absorbed by the square there, since $V\ge.9625$, $y\le4m/d\le4(33/16-d)/d<.59$, and $\delta\le(3/32)y^2$. We have therefore bounded the left side of (1) minus $1.25$ by
$$
 q_0[1.815+2(a-21/85)_+]+a^2/3+33p_0\epsilon/32.
$$
For $.19\le a\le21/85$ this is below $.75$, checking $.19$ with $\epsilon=0$ and $.21$ with $\epsilon=.025$ since the bound decreases on each piece. Above $21/85$ use $33\epsilon/32\le.026$. The resulting concave quadratic has maximum below $.75$ by completing the square.

Finally let $a<.19$. Then $m\ge1/3$ and $V\le33/32$ imply $d<1.8$. Moreover
$$
 E\le16aV/(3-a),\qquad V>3(3-a)/(9+13a)>.734,
$$
using $b\le d$ and $1-v<E/3$. With $p=\min(V,1)$, $h=1-p$, the increase of $\Delta(p,\cdot)$ from $E$ to $1$ divided by $1-E$ is at least $p(1.37-2.62h)>.48$ since $E\ge3h$. Hence (5) may be reduced by $.48(1-E)$. Set $k=16a/(3-a)\le5.7a$. Completing the square in $V$ gives
$$
 1.815-2(V-.78)^2-.48(1-kV)\le1.335+.3744k+.0288k^2\le1.335+2.14a+.94a^2.
$$
Here $C_s=\epsilon=0$, so the bound for (1) minus $1.25$ is at most $.6675+.4025a<.75$. This proves the exchange.
