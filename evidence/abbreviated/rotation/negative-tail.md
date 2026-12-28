# Taylor remainder of the split history

Let $1/2\le h<1$, $0\le p\le h/2$, $0\le t\le1$. Define
$$
 v=\frac{b-p}{2-tp(b+p)},\qquad
 \Gamma(b,c)=\frac{(b-p)^2(c-v)^3(c+v)}{2-tv(c+v)}.
$$
Write $[F]=(F(h,1)-F(1,h))/(1-h)$, and let $\operatorname{rem}$ subtract the quadratic Taylor polynomial at $t=0$. Then
$$
 [\operatorname{rem}\Gamma]\ge -t^3(.0036+.0043(2p/h)^2). \tag{1}
$$

## 1. Cancelling two denominator factors

Put
$$
 a=(b-p)/2,\quad u=p(a+p),\quad q=1-tu,\quad
 D=q^2-ta(cq+a)/2.
$$
Let $G_i$ be the coefficient of $t^i$ in $\Gamma$. The expressions in §3 of the [agreement calculation](positive-tail.md) apply with its $u,s,a,k,m$ replaced by $a,-u,c-a,c+a,c+2a$. Put
$$
 Y=G_3-tu(u+ac/2)G_2,\qquad
 Z=\frac{2ta^5u^4}{q}(2c-4a-a/q).
$$
We have
$$
 \operatorname{rem}\Gamma=t^3(Y+Z)/D.
$$
Indeed $\Gamma=2a^2(cq-a)^3(cq+a)/(q^2D)$. Subtracting the quadratic Taylor polynomial and dividing by $t^3$ gives a cubic numerator over $q^2D$. As a polynomial in $q$ its constant and linear terms are $2a^5u^3[-a+(2c-3a)q]$, its cubic coefficient is $(u+ac/2)G_2$, and its value at $q=1$ is $G_3$. This gives the formula, also valid for $u=0$ by continuity.

Use $n,o$ for the arguments $(h,1),(1,h)$. Since $q\ge5/8$ and $D=q^2[1-tv(c+v)/2]$ decreases with $b,c,t$,
$$
 D\ge d=5/8-11p/16.
$$
At $b=c=t=1$, the excess over $d$ is $p(1-2p)(5-4p-2p^2)/16$. Also
$$
 0\le 8[D]=t[1+h+8p-t(hp+2hp^2+2p^2+5p^3)]
 \le(1-p)(5p^2+9p+2)\le 16d .
$$
Indeed the bracket is nonnegative and increases with $h$, and at $h=1$ the expression increases up to $t=1$ since $1+4p\ge p+4p^2+5p^3$. The last difference $8-18p+4p^2+5p^3$ decreases to $5/8$. In particular $0\le [D]/D_o\le2$.

## 2. The rational correction

We claim
$$
 D_n[Z/D]=[Z]-Z_o[D]/D_o\ge-.00075(2p)^2.
$$
For $p=0$ this is immediate. Otherwise take $b\in[h,1]$, $c=1+h-b$, and $\partial=\partial_c-\partial_b$. Write $Z=f g$ with $g=2c-4a-a/q\le 2-5a$. Then
$$
 \partial g\ge9/2,\qquad
 \partial f=-f\left(\frac5{2a}+\frac{2p}u+\frac{tp}{2q}\right)
 \ge-f(9/(2a)+2/5).
$$
Hence
$$
 \frac{-\partial Z}{(2p)^2}\le.8a^4p^2(a+p)^4(9-26a)_+<.00064,
 \qquad
 \frac{2Z}{(2p)^2}\le1.6a^5p^2(a+p)^4(2-5a)_+<.0001 .
$$
Both bounds use $p\le\min(2a,1-2a)$. With this substitution both maxima occur at $a=1/4$. Up to that point the products increase by differentiation. Above it the logarithmic derivatives on the positive ranges are decreasing, starting at a negative value and zero respectively. Integrating $\partial Z$ proves the claim.

It remains to show
$$
 D_*[Y/D]\ge-24/16384,\qquad D_*=\frac{2D_nD_o}{D_n+D_o}\ge d. \tag{2}
$$
Indeed $16384[d(.0036+.0043(2p)^2)-.00075(2p)^2]$ decreases to a value exceeding 24. Its derivative has sign $-473p^2+(620/3)p-33<0$.

## 3. Symmetric coordinates

Set
$$
 w=\frac{1-h}{1+h}\le1/3,\quad r=\frac{2p}{1+h}\le(1-w)/2,\quad
 \tau=\frac{t}{(1+w)^2},\qquad k=\frac{(1+h)[D]}{D_n+D_o}\in[0,2].
$$
For a formal variable $x$, evaluate the following polynomials at $(b,c,p)=(1-x,1+x,r)$,
$$
 P=16384 G_3,\qquad U=16384u(u+ac/2)G_2,\qquad T=P-\tau U .
$$
Subscripts on these three letters denote powers of $x$. Since $G_3,u(u+ac/2)G_2$ have degrees 12 and 14 respectively,
$$
 16384 D_*[Y/D]=\frac{1}{(1+w)^{11}}
 \sum_{j=0}^6(T_{2j+1}-kT_{2j})w^{2j}. \tag{3}
$$
Indeed the two weights on $T(w),T(-w)$ are $1-kw,1+kw$. We prove the sum is at least $35-4500w^2$. This suffices by $24(1+w)^{11}\ge4400w^2$ (minimize the ratio at $2/9$) and $w\le1/3$.

The calculations below only require products of linear factors in $x$. To reproduce the identities, substitute
$$
 2a=1-r-x,\quad 2u=r(1+r-x),\quad 2(c-a)=1+r+3x,\quad
 2(c+a)=3-r+x,\quad c+2a=2-r
$$
in §3 of the [agreement calculation](positive-tail.md), reversing the sign of its $s$ as above. For each factor $l+mx$ update coefficients by $C_i\mapsto lC_i+m C_{i-1}$. Quotients by $r$ at zero denote their polynomial extensions.

### Constant term

Write $V=P-U$. It suffices to show $U_1-kU_0\ge0$ and $V_1-kV_0\ge35$ at $k=0,2$. The two expressions for $U$ divided by $r(1-r)^2(1+r)^3$ are
$$
\begin{aligned}
 &135-355r+849r^2-1425r^3+3465r^4-629r^5+1823r^6-1559r^7,\\
 &81-205r+623r^2-755r^3+3411r^4-243r^5+1417r^6-2765r^7+740r^8 .
\end{aligned}
$$
The last four terms of the first line starting at degree four dominate $3000r^4$, and the second line has the same bound from degree four on. Completing the square thus gives lower bounds $135-355r+670r^2$ and $81-205r+570r^2$, both positive.

The corresponding expressions for $V$ divided by $(1-r)^3(1+r)^2\ge9/32$ are
$$
\begin{aligned}
 &432-1089r+2551r^2-5005r^3+4331r^4-2339r^5+9093r^6-1295r^7-1559r^8,\\
 &270-657r+1931r^2-3905r^3+3259r^4+25r^5+10673r^6-5931r^7-1285r^8+740r^9.
\end{aligned}
$$
Since $4331-2339r+8000r^2\ge4150$, completing squares gives lower bounds $432-1089r+1040r^2$ and $270-657r+760r^2$, both exceeding 125. This proves the claim.

### Quadratic term

We show $T_3-k T_2\ge-3780$. First,
$$
\begin{aligned}
 P_2/[2(1-r^2)]={}&-81-813r+4019r^2-7505r^3\\
 &+r^4(17717-19223r-5119r^2+661r^3+5736r^4),\\
 -U_2/[2r(1-r)(1+r)^2]={}&63+151r-840r^2+39r^3+330r^4\\
 &+3629r^5+2632r^6-4203r^7+503r^8.
\end{aligned}
$$
The parenthesis times $r$ is at most $18254r-21906r^2<3805$ by $-5119+661r+5736r^2\le-3354$ and $r^2\ge.8r-.16$. Hence the first expression is at most $-81-813r+1092r\le59$ by $4019r-3700r^2\le1092$. The second is at most $63+151r-119r^2<110$ by $r\le1/2$. Thus $P_2\le118$, $-U_2\le124$.

Next
$$
\begin{aligned}
 P_3/2={}&-1452+1289r+152r^2-3748r^3-7696r^4\\
 &-15962r^5+59400r^6-4484r^7-32484r^8+8057r^9,\\
 U_3/[2r(1+r)]={}&-535+565r-1053r^2-3203r^3-1031r^4\\
 &+8931r^5+7937r^6-4177r^7-10694r^8+4796r^9.
\end{aligned}
$$
The second line pair is negative since $8931r^2+7937r^3\le3225$. In the first, the terms of degree six and up dominate $49000r^6$. Moreover
$$
 r^2(3748+7696r+15962r^2-49000r^3)\le1750.
$$
For $r\le3/8$ the parenthesis is at most $3748+9000r$ by completing the square. Above $3/8$ it is at most $3748+7696r-2413r^2<7000$. Thus $P_3/2\ge-1452-461r+152r^2\ge-1645$ and $T_3-kT_2\ge-3290-2(118+124)>-3780$.

### Quartic term

We show $w^2(T_5-kT_4)\ge-620$. For $P$ use
$$
\begin{aligned}
 P_5/4={}&1840+831r-1102r^2+14129r^3-39524r^4-1399r^5+15794r^6+695r^7,\\
 P_4-P_5/2={}&-3037+11606r-24700r^2-19854r^3+167326r^4\\
 &-8470r^5-94644r^6-47634r^7+38927r^8 .
\end{aligned}
$$
The first is positive by $831\ge1102r$ and $14129-39524r-1399r^2\ge-6000$. Up to $r=2/5$ the second is at most $-3037+11606r<1610$ by convexity of $-19854r+167326r^2$. Above $2/5$ it is at most $-3037+11606r+7300r^2<4600$ since $167326r^2-19854r<32000$. Here $w\le1-2r<1/5$.

For $U$ use
$$
\begin{aligned}
 U_4/r={}&625+5052r-3936r^2+12468r^3+33818r^4\\
 &+16684r^5-68792r^6-28996r^7+28045r^8+2984r^9,\\
 U_5/r={}&3213+1640r+4608r^2+7408r^3-69606r^4\\
 &-57240r^5+52600r^6+43264r^7-18783r^8.
\end{aligned}
$$
Thus $U_4\ge0$ by grouping powers from degree four on, and $U_5/r\le4033+8312r^2-40000r^4\le4500$. Combining at $k=0,2$ gives a loss at most $\max((3220+2250)/9,(9200+2250)/25)<620$.

### Remaining terms

We use $T=\tau V+(1-\tau)P$. The first two coefficients needed satisfy
$$
\begin{aligned}
 -P_6/4&=1139+10645r+2720r^2+4410r^3-13053r^4-16391r^5+8882r^6,\\
 -V_6/4&=1139+9944r-2382r^2-166r^3-23310r^4+948r^5+26170r^6-6646r^7-2849r^8,\\
 -P_7/4&=964-5329r-16764r^2+2570r^3+1280r^4+4295r^5,\\
 -V_7/8&=482-3015r-6847r^2+6057r^3+7072r^4-165r^5-6331r^6+1795r^7 .
\end{aligned}
$$
Grouping the higher powers with the linear terms in the first pair and the quadratic terms in the second gives $T_6\le0$, $T_7\ge-3856$.

Finally
$$
\begin{aligned}
 P_8&=2279+12762r-30468r^2-19082r^3+8381r^4,\\
 V_8&=2279+9549r-42828r^2+902r^3+45203r^4+2397r^5-11774r^6,\\
 P_9&=2(616-2649r-3570r^2+3767r^3),\\
 V_9&=1232-5923r+4072r^2+16078r^3-17368r^4+2917r^5,\\
 P_{10}&=18(76r^2-113r-17),\quad V_{10}=2(2053r^4-3984r^3+1050r^2-482r-153),\\
 P_{11}&=-54(r+4),\quad V_{11}=36(20r^3-43r^2+2r-6),\\
 P_{12}&=-27,\quad V_{12}=-27(r+1)(4r+1),\quad P_{13}=0,\quad V_{13}=-27r .
\end{aligned}
$$
Thus $T_8\le10000$, $T_9\ge-5000$, $T_{10}\le2000$, $T_{11}\ge-610$, $T_{12}\le0$, $T_{13}\ge-14$ by $r\le1/2$. The total remaining loss divided by $w^2$ is below
$$
 3856/81+25000/729+4610/6561+14/59049<84.
$$
Since $3780+620+84<4500$, (3) proves (2), completing (1).
