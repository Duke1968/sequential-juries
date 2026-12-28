# The quartic for the active split comparison

Use [the split comparison](split.md), including $x=h+el$, $e=1-h$ and $q=th/2$. We prove its last inequality
$$
 D(l)=nR-P^2>0.
$$
Set $r=th\in[0,1]$, $u=2h-7/6\in[0,5/6]$. In this calculation $l$ varies at fixed $u,r$. Write
$$
 A=D(0),\qquad B=2D(0)+D'(0),\quad C=2D(1)-D'(1),\qquad E=D(1).
$$
The coefficient $d_4$ of $l^4$ in $D$ is nonnegative. Indeed the cubic term in $R$ comes only from $n a_*^2$ and $X(a_*+b_*)$, and is nonpositive since $X$ has nonnegative quadratic coefficient. We have the identity
$$
 D(l)=A(1-l)^2+B l(1-l)^2+C l^2(1-l)+E l^2+d_4 l^2(1-l)^2 . \tag{1}
$$

## Endpoint at $l=0$

Here $A$ is exactly $F(q)$ at the [endpoint $p=h/2$](../rotation/split.md#endpoint-ph2), hence positive. Two stronger bounds follow from the same estimate $F(q)\ge F(0)+qF'(0)+9q^2/10$. Let $v=2-3h$. Then
$$
 \begin{aligned}
 518400F(0)&=147200+186560v+157296v^2+18956v^3-37501v^4,\\
 1555200F'(0)&=418160+1985440v-517378v^2-992725v^3+300172v^4+14675v^5.
 \end{aligned}
$$
For $0\le v\le1/4$ we have $A\ge F(0)>28/100$. For $-1/4\le v\le0$, bounding negative terms at $-1/4$ gives $F(0)>193/1000$ and $F'(0)>-8/100$. Completing the square gives $A>19/100$ there.

## A curvature bound for $B$

Write $w=h-7/12=u/2$. All $h$ derivatives in this proof hold $r=th$ fixed. We prove
$$
 B\ge-.445+.72u+1.8u^2+.45u^3 . \tag{2}
$$
Decimals denote exact rationals. To simplify multiplication use $q=r/2$, $n=n_0-\nu l$, $P=P_0-p_1l$, $a_*=a_0-a_1l$, $a_*+b_*=c_0-c_1l$. Thus $\nu=(5h+r)/4$ and $p_1=3h/2-r/4$. Write $X=X_0-X_1l+X_2l^2$, likewise $Y$, and $j=3(1-q)v_*/2$, using $v_*=5h/4-1/2-2q/5$. Then $R=R_0-R_1l+R_2l^2-R_3l^3$ with
$$
 \begin{aligned}
 R_0&=n_0a_0^2+X_0c_0+jY_0,\\
 R_1&=2n_0a_0a_1+\nu a_0^2+X_1c_0+X_0c_1+jY_1,\\
 B&=(2n_0-\nu)R_0-n_0R_1-2P_0(P_0-p_1).
 \end{aligned}
$$

Substitution at $h=7/12$, rounding down after multiplication and dropping positive higher terms, gives
$$
\begin{aligned}
 10^4 B&\ge-3891-5144r+13021r^2-5134r^3,\\
 5000 B_h&\ge9928-12267r+15761r^2-3556r^3-126r^4 .
\end{aligned}
$$
At $s=r-1/4$ the first cubic equals $-142189/32+3231s/8+(18341/2-5134s)s^2\ge-4450$, using the positive bracket for $s\ge0$ and completing the square for $s<0$. At $s=r-1/2$ the second polynomial is $58259/8+764s+(10238-3808s-126s^2)s^2\ge7200$.

Set $B_{hh}=\sum_{i=0}^5g_i r^i$. The useful combinations after differentiation are
$$
 \begin{aligned}
 1600g_0&=3(373h^2+26664h-3666),\\
 -230400g_2&=3738735h^4+6927030h^3-13760h^2+1260610h-1734011,\\
 1382400(g_3+g_4)&=-124768h^6+2090067h^5+4944495h^4+2131000h^3\\
 &\hspace{1cm}{}+4290276h^2+3034440h-2350500,\\
 2560g_5&=-3(15h^4+40h^3+12h^2-12h-24).
 \end{aligned}
$$
By monotonicity, $g_0\ge13.05+22w$, $g_2\le-3$, $g_3+g_4\ge1.4$ and $g_5\ge-.04$. Also $g_4<0$, since
$$
 -1382400g_4=124768h^6+489783h^5+264090h^4-390100h^3+662040h^2+412380h+58140>0 .
$$
Finally
$$
 230400(g_0+g_1+g_2)
 =-3738735h^4+11653470h^3-8875936h^2+6895154h+127539.
$$
The right side is convex since its second derivative is concave and positive at both endpoints. Its tangent at $7/12$ gives $g_0+g_1+g_2\ge13.05+22w$.

Now $g_2r^2+1.4r^3\ge(g_2+1.4)r$ by $g_2+1.4(1+r)\le0$. As $g_0\ge22+22w$ we conclude that
$$
 B_{hh}\ge g_0+(g_1+g_2+1.4)r-.04\ge14.4+22w.
$$
Integrating twice gives (2).

## Completing the square for $E$

Use $n_*=n(1)=1+7h/4-r(h^2+4h+2)/8\ge1.65$ by $r\le h$ and concavity at $r=h$. Write
$$
 E=n_* F-\delta^2,\qquad F=R(1)-hP(1)+h^2n_*/4,\quad
 \delta=P(1)-hn_*/2 .
$$
We show
$$
 E\ge.019+.028u+.80u^2 . \tag{3}
$$

First $|\delta|\le.06$. The coefficient of $r^2$ is $h^3(h+4)/40\le1/8$. At $r=0$ the value is $-(3h-2)(7h-6)/80$ of absolute value at most $1/80$. At $r=h$ the value times 320 is
$$
 -1+42e+47e^2-264e^3+200e^4-80e^5+8e^6.
$$
This is at least $-1$ by $42+47e-264e^2\ge0$, and at most $-1+46e$ by $47e-180e^2\le4$. Hence the upper bound follows by convexity. The lower bound follows because the deficit below the chord is at most $1/32$.

Write $F=\sum_{i=0}^3 f_i(h)r^i$. Substitution at $7/12$ gives
$$
 10^4F\ge538-1830r+2438r^2-707r^3,\qquad
 1000F_h\ge35+153r+188r^2-11r^3 .
$$
At $s=r-1/2$ the first cubic equals $1153/8+311s/4+(2755/2-707s)s^2\ge140$ by completing the square. The second lower bound is at least 35.

For the curvature, differentiating the factored expression for $F$ gives
$$
 \begin{aligned}
 160 f_0''&=7(146-9h),\qquad 2880 f_1''=15675h^2-19356h+5933,\\
 51840(f_1''+f_2'')&=22580h^3+100887h^2-308031h+82754,\\
 25920f_3''&=-1875h^4-3250h^3+8340h^2+3177h-1495 .
 \end{aligned}
$$
Thus $f_0''\ge5.99$, $f_3''\ge0$, and $f_1'', f_1''+f_2''\ge-2$ by completing the square and monotonicity respectively. Hence $F_{hh}\ge3.99$, giving $F\ge.014+.035w+1.995w^2$. The bounds on $n_*,\delta$ prove (3).

## Comparing the two inner terms

We have
$$
 C-B=\nu R_2+n_*R_3,\quad
 R_2=n_0a_1^2+2\nu a_0 a_1+X_2c_0+X_1c_1+jY_2,\quad
 R_3=\nu a_1^2+X_2c_1.
$$
Every term is nonnegative. In particular $J\ge0$ since $K(-h/2,1)\le h$, $I\ge I_x\ge0$, and $5h-3+2r\ge0$ by $6h+r\ge4$ for $h\le2/3$ and directly otherwise. Thus $C\ge B$.

For $h\le3/4$ the sharper $C-B\ge.64 e$ follows from
$$
 a_1\ge3e/8,\quad c_1\ge5e/8,\quad c_0\ge1/2,\quad
 X_2\ge19e/128,\quad X_1\ge95e/128,
$$
using $5-3h-r/2\ge19/8$. Drop $jY_2$ and substitute these bounds with $n_0\ge1+19h/8$, $n_*\ge1+7h/8$, $\nu\ge5h/4$, $a_0\ge1-3h/4$. The resulting lower bound for $(C-B)/e$ is
$$
 5(-2376h^3+1197h^2+1659h+152)/8192>.64
$$
by concavity and the two endpoints.

## Completion

* For $h\ge3/4$, $u\ge1/3$ and (2) gives $C\ge B>0$. Apply (1).
* For $2/3\le h\le3/4$, $u\ge1/6$. Thus $B\ge-.275$, $C\ge-.062$ and $E\ge.045$, since the bound for $B+.64e$ increases in $u$ and $e=5/12-u/2$. Equation (1) gives
$$
 1000D(l)\ge(190-275l)(1-l)^2+[45-62(1-l)]l^2>0 .
$$
For $l\le1/2$ the first term exceeds $50l^2$ while the second is at least $-17l^2$. Up to $2/3$ thereafter both are nonnegative. For $l\ge2/3$ use $(1-l)^2\le l^2/4$.
* For $7/12\le h\le2/3$, the activation requirement $h\ge(4+2x)/9$ gives
$$
 l\le(7h-4)/(2e)\le(1+54u)/10
$$
by the chord of the convex rational function over this range. Put $y=(10l-1)/54\le u$. In (2) discard the cubic term, substitute $y$ for $u$ in the quadratic bounds for $B,E$ and $B+.64e$, and use these in (1). These bounds increase on $[-1/54,1/6]$. Since $A\ge.28$, writing $z=3l-2$ gives
$$
 59049000D(l)\ge
 18200z^4-710420z^3+2846172z^2+460423z+95318>0 .
$$
The cubic and quadratic are at least $2135752z^2$, and the resulting quadratic has negative discriminant. This completes the split comparison.
