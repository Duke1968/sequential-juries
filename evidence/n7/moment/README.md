# Three observations maximize the posterior second moment in increasing order

**Theorem.** In the honest linear-signal model with equal priors, let $0<x<y<z<1$. Observe three votes without stopping, and let $M$ be the resulting public posterior bias. Of all six orders, $(x,y,z)$ uniquely maximizes $\mathbb E M^2$.

Consequently, if the largest of four abilities is fixed fourth, the four-vote Bayesian optimum puts the first three in increasing order. Indeed with largest ability $c$ the expected correctness of the posterior favorite is $1/2+c/4+\mathbb E M^2/(4c)$. The same holds for the contribution through vote four in the seven-voter problem. The later gains need separate comparison.

## 1. One observation

Use physical units. From incoming bias magnitude $v<b$, a voter of ability $b$ leaves magnitude $r$ with probability $p$ or $s$ otherwise, where
$$
 r=\frac{b+v}{2+v(b-v)},\quad
 s=\frac{b-v}{2-v(b+v)},\quad
 p=\frac{(b+v)[2+v(b-v)]}{4b}.
$$
For $v\ge b$ the voter copies and leaves the bias unchanged. By [direct integration](../regimes/separated.md), with $t=v^2$, $B=b^2$, the expected squared bias is
$$
 h_B(t)=t+H_B(t),\quad H_B(t)=\frac{(B-t)_+(1-t)^2}{(2-t)^2-tB}.
$$
On $0\le t\le B<1$ put $k=(B-t)/(1-t)$, $J=(1-kt/4)^{-1}$ and
$$
 W_B(t)=4\partial_B h_B(t)=(1-t)J^2,\qquad D_B(t)=-4\partial_t H_B(t).
$$
Use informative-side derivatives at equality. We need
$$
 h_B''(t)>0,\quad h_B'(t)\ge9/16,\qquad
 D_B(t)\ge1-t+\tfrac34(B-t). \tag{1}
$$
Indeed
$$
 h_B''(t)=\frac{2[k^3+16-8k+4t(1-k)]}{(4-kt)^3},\qquad
 h_B'(0)=1-(1+B-B^2/4)/4.
$$
The difference in the last inequality of (1) is
$$
 \frac{k(1-t)[16(1-k)+32t+8kt-4kt^2-3k^2t^2]}{4(4-kt)^2}\ge0.
$$
Joining to the identity at copying preserves convexity and the lower slope bound. Also
$$
 -W_B'(t)=\frac{16(2-k)(t+2)}{(4-kt)^3}\ge1/2.
$$
For $t\le25/36$ this increases in $t$ at fixed $B$. Its derivative is
$$
 \frac{32[8-8t-3t^2+(4t+2t^2)k-3k^2]}{(1-t)(4-kt)^4}>0
$$
by concavity of the numerator in $k$ and checking $0,1$.

## 2. Reduction to a two-vote swap

First sort the opening pair $x<y$, allowing the third ability $z$ any rank. Put $G(u)=h_{z^2}(u^2)$, convex and strictly increasing for $u\ge0$. If $x\le y/2$, order $(y,x)$ gives constant magnitude $y/2$, whereas $(x,y)$ gives mean magnitude $y/2+x^2/(8y)>y/2$. Apply Jensen to $G$.

Take $x>y/2$. Here are the needed [opening weights](../opening/four.md), included to keep the argument self-contained. Write $X=x/y$, $T=y^2$, $E=8-T(1+X^2)$, $F=8-TX(2+X)$, $D=8-T(2X+1)$. In units of $y$ let the two magnitudes for $(x,y)$ be $U,m$, of masses $P,1-P$, and those for $(y,x)$ be $u,d$, of masses $Q,1-Q$. Substitution gives
$$
 m=\frac{2(2-X)}F,\quad d=\frac{2(2X-1)}D,\quad
 \delta=Q-P=\frac{(1-X^2)E}{32X},\quad
 a=\frac{Qu-PU}{\delta}=\frac{2(X^2+X+1)}{(1+X)E},\quad
 R=\frac{1-Q}{\delta}=\frac{(2X-1)D}{(1-X^2)E}.
$$
Jensen applied to $Qu=PU+\delta a$ bounds the second moment increase divided by $\delta$ below by
$$
 G(ym)-G(ya)+R[G(ym)-G(yd)] .
$$
Since $m>d$ this suffices for $m\ge a$. For $m<a$, the slopes of $h_{z^2}$ lie in $[9/16,1]$. Thus it suffices that $R(m^2-d^2)>2(a^2-m^2)$.

Indeed $a$ increases and $m$ decreases with $X$, so $a/m\le(3/2)(1-3T/8)/(1-T/4)\le3/2$ at $X=1$. Write $J_0=(a-m)(1+X)EF/2$. Then
$$
 0<J_0=(8-5T)(2X^2-1)+T(1-X)(2X^3+4X^2-4X-3)
 \le(8-5T)(2X^2-1).
$$
We have $m-d\ge2(1-X)(24-11T)/(FD)$ by subtracting fractions, and $m+d\ge2(1+X)/F$ since $D\le F$. Hence
$$
 \frac{R(m^2-d^2)}{m(a-m)}
 \ge \frac{(1+X)(2X-1)(24-11T)}{(2-X)J_0}
 \ge\frac{2(24-11T)}{8-5T}\ge6>2(1+a/m).
$$
The middle inequality follows from $(1+X)(2X-1)-2(2-X)(2X^2-1)=(1-X)(3+2X-4X^2)\ge0$.

After sorting $x<y$, consider $z<y$. If $z\ge3x/4$, the swap proved below applies to $y,z$ at $v=x/2$. Now sort the opening again if needed.

When $z<3x/4$, compare inserting $z$ before and after $(x,y)$. In front, Jensen and (1) show that the second moment increases by at least $(9/16)^2 z^2/4$. At the end, let $T$ be the squared bias after $(x,y)$. We have $H_{z^2}(T)\le(z^2-T)_+/4$ because $(2-T)^2-Tz^2\ge4(1-T)^2$. If both endpoints satisfy $T\le z^2$, use
$$
 \mathbb E T\ge h_{x^2}(x^2/4)\ge x^2/4+(3x^2/4)(1-x^2/4)/4\ge25x^2/64 .
$$
The extra moment in units of $z^2/4$ is at most $1-25/36<(9/16)^2$. Otherwise only disagreement can contribute. Its probability is at most $1/2-x/(4y)$ and its magnitude at least $(y-x/2)/2$. For $y\le3x/2$ the gain in those units is at most $(1/3)(8/9)$ and otherwise at most $(1/2)(5/9)$, both smaller than $(9/16)^2$.

## 3. The swap at nonzero prior

**Lemma.** For $0<a<b<1$ and incoming magnitude $0\le v\le2a/3$, the order $(a,b)$ gives a strictly larger second moment after both votes than $(b,a)$.

Keep $B=b^2,t=v^2$, put $A=a^2$, and let $T_j$ denote the squared posterior after one vote of ability $j$. Relative to observing $b$ alone, the two gains are
$$
 L(B)=\mathbb E h_B(T_a)-h_B(t),\qquad G(B)=\mathbb E H_A(T_b).
$$
Use $r,s,p$ for the observation of $b$, $U=r^2$, $V=s^2$. If $r\ge a$, Jensen and (1) give
$$
 L\ge(9/16)H_A(t)\ge(5/64)A(1-t).
$$
Only dissent can contribute to $G$. As $1-p\le s/b$,
$$
 G\le\frac{s(A-s^2)_+}{4b}\le\frac{aA}{6\sqrt3 b}.
$$
But $r\ge a$ implies
$$
 \frac ab\le\frac{1-va}{2-v/a-t}\le\frac{1-3t/2}{4/3-t}<\frac45(1-t),
$$
the last inequality reducing to $1/12-11t/24+t^2>0$. Thus $G<L$.

Suppose $r<a$. This persists as $B$ decreases to $A$. There $L=G$. We prove on the interval
$$
 \frac{-4L'(B)}{\lambda}<\frac23\le\frac{-4G'(B)}{\lambda},\qquad
 \lambda=\partial_B h_B(t)=W_B(t)/4. \tag{2}
$$
This proves the lemma by integration.

### Left side of (2)

Here $T_a,T_b\le U\le25/36$ since $r\le (b+v)/2\le5/6$. We claim $\mathbb E W_B(T_a)\ge\mathbb E W_B(T_b)$. Hold $B$ fixed, write $Y$ for the varying intermediate squared ability from $A$ to $B$, and denote the corresponding endpoints by $U_Y,V_Y$, the mass of the higher endpoint by $p_Y$. Both endpoints increase, $p_Y$ is nonincreasing (constant if $v=0$). The increasing convex function $f=-W_B$ on $[0,U]$ gives
$$
 \frac{d}{dY}\mathbb E f(T_{\sqrt Y})
 \ge f'(U_Y)[p_Y U_Y'+p_Y'(U_Y-V_Y)]\ge0.
$$
Indeed use $f(U_Y)-f(V_Y)\le f'(U_Y)(U_Y-V_Y)$ and discard the nonnegative lower-endpoint derivative. The bracket is $\partial_Y h_Y(t)-(1-p_Y)V_Y'\ge(1-t)/4-(1-t)/8$ since $(1-p_Y)V_Y'=(1-t)V_Y/(2Y)$ by differentiation and $V_Y\le Y/4$. Put $\omega=U+V$, $m=\mathbb E T_b$. Since $W_B(u)\ge 1-u+u(B-u)/2$ on the active piece,
$$
 -4L'(B)\le W_B(t)-\mathbb E W_B(T_b)
 \le W_B(t)-1+(1-B/2)m+(\omega m-UV)/2 .
$$
In the last expression use $rs=kJ/4$, $r+s=bJ$, $m=t+k(1-t)^2J/4$, $B=t+k(1-t)$, all by substitution. Write $\ell$ for that upper bound divided by $\lambda$. With $d=1-k$, clearing denominators gives
$$
\begin{aligned}
 24(4-kt)(2/3-\ell)
 &=12t^2-13t+4+d(24+43t+21t^2-6t^3)\\
 &\quad +d^2(36-63t+21t^2+6t^3)\\
 &\quad +d^3t(33-57t+6t^2)+3d^4t^2(1-2t).
\end{aligned}
$$
The constant is positive by its discriminant and the other summands are nonnegative by $t\le4/9$.

### Right side of (2)

Write $q=v/b$, $h=(r-s)/(r+s)=q(1+d)/2$, and $\Delta=U-V$. We have
$$
 -p'\Delta=\lambda h^2,\qquad
 pU'=(1-t)U/(2B),\quad (1-p)V'=(1-t)V/(2B),
$$
by differentiation in $B$. Since $(pU+(1-p)V)'=\lambda$,
$$
 \frac{-4G'}{\lambda}
 =(1+h^2)\frac{U D_A(U)+V D_A(V)}{U+V}
 -h^2\frac{4[H_A(V)-H_A(U)]}{\Delta}. \tag{3}
$$
At $\Delta=0$ take the continuous limit.

At fixed $B,v$, view (3) as a function of $A\in[U,B]$. Its derivative is at least $1/2$. Indeed in (3) with $D_A$ replaced by $-W_A'$, the last quotient becomes the uniform average of $-W_A'$ on $[V,U]$. That average is at most $-W_A'(U)$ by §1. Its coefficient $h^2$ is covered by the weight $(1+h^2)U/(U+V)=(1+h)^2/2$ at $U$. The remaining weights sum to one and both endpoint values are at least $1/2$.

At $A=U$, (1) gives $D_U(U)=1-U$, $D_U(V)\ge1-U+7\Delta/4$. The quotient in (3) becomes
$$
 \frac{4(1-V)}{4-V\Delta/(1-V)}
 \le 1-U+\frac{11}{10}\Delta
$$
because $V\le1/4$ and $\Delta\le1-V$. Thus for $\theta=0$ or $1/2$, using $A\ge9t/4$,
$$
 \frac{-4G'}{\lambda}
 \ge1-U+\Delta\left[\frac74(1+h^2)\frac V{U+V}-\frac{11}{10}h^2\right]
    +\theta(9t/4-U) .
$$
Set $P_\theta(h)=(1+\theta)(1+h)^2-\frac72 h(1-h)^2+\frac{22}5 h^3$. Use
$$
 (r+s)^2=\frac{(1-d)(1-dq^2)}{(1-h^2)^2},
 \qquad t=\frac{(1-d)q^2}{1-dq^2}.
$$
The preceding lower bound equals
$$
 1-\frac{1-d}4\left[\frac{(1-dq^2)P_\theta(h)}{(1-h^2)^2}-\frac{9\theta q^2}{1-dq^2}\right].
$$
For $h\le1/4$ use $\theta=0$. Then $P_0(h)\le4(1-h^2)^2/3$ since
$1/3+3h/2-32h^2/3-9h^3/10$ is concave and positive at both endpoints. This proves (2) in this case.

For $h\ge1/4$ take $\theta=1/2$, put $P=P_{1/2}=3/2-h/2+17h^2/2+9h^3/10$ and use $1/(1-dq^2)\ge1+dq^2$. It suffices to show
$$
 F(q)=(1-d)\left[\frac{(1-dq^2)P(h)}{(1-h^2)^2}-\frac92q^2(1+dq^2)\right]\le4/3
 \qquad \left(\frac1{2(1+d)}\le q\le\frac23\right).
$$

**Convexity.** Take $d$ fixed and write $B_j(h)=P(h)/(1-h^2)^j$. Since $h=q(1+d)/2$,
$$
 \frac{F''(q)}{1-d}
 =dB_1''(h)+\frac{(1-d)^2}4 B_2''(h)-9-54dq^2.
$$
For $1/4\le h\le2/3$, $B_1''\ge20+120h^2$ and $B_2''\ge22+300h^2$. Indeed
$$
 B_1=3/2-h/2+(10h^2+2h^3/5)/(1-h^2),
$$
and $B_2=B_1/(1-h^2)$ has coefficients $23/2,-1/10,43/2,3/10,63/2$ in degrees two through six, then positive coefficients. Use $945h^4\ge(945/16)h^2$ after differentiation.

Consequently $(1+d)^2 F''(q)/(1-d)$ is bounded below by an affine function of $h^2$ with slope
$$
 75d^4+120d^3+90d^2-96d+75>0
$$
and value at $h^2=1/16$ equal to
$$
 (163d^4+440d^3+410d^2-64d+19)/16>0.
$$
Both signs follow by completing squares.

**Endpoints.** At the lower endpoint $36000(1+d)^4(4/3-F)$ equals
$$
 78656d^5+264304d^4+289148d^3+99727d^2+26321d+9844 .
$$
At $q=2/3$, put $z=d-1/2$. The quantity $90(d-2)^2(d+4)^2(4/3-F)$ equals
$$
 -80z^6-768z^5-3793z^4+3945z^3+9288z^2-1161z/4+9477/16>0.
$$
Indeed $|z|\le1/2$ leaves more than $6200z^2$ after grouping the higher powers with the quadratic term, and the constant exceeds the absolute linear term. This proves (2), completing the swap lemma and the theorem.

The [identity checks](identities.py) and [adversarial diagnostics](check.py) are independent of the proof.
