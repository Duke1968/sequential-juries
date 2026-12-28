# Taylor remainder on the agreement history

Use $0<t\le1$, $0<p\le h/2$, $h<1$, $h\ge(1+p)/(2+tp(1-p))$ as in [the assembly](assembly.md). Define
$$
 \Gamma(b,c)=\frac{(b+p)^2(c-v)^3(c+v)}{2-tv(c+v)},\qquad v=\frac{b+p}{2+tp(b-p)}.
$$
Let $[f]=(f(h,1)-f(1,h))/(1-h)$. Then
$$
 K=\frac{[\Gamma]}2=\frac{A_1\theta}{2A}-\frac{w_A\beta^2}{A^0 A}
 \ \ge\ K(0)+tK'(0)+\frac{t^2}2 K''(0). \tag{1}
$$
The equality follows by multiplying the divided difference defining $A_1$ in [the moment proof](moments.md) by $\theta/(2A)$ and then restoring the old factor $\theta^0/(2A^0)$ where $\theta^0=V(h+V)$. The difference of these factors is $(\theta^0-\theta)/(A^0 A)$.

## 1. Comparing two remainders

Use $n,o$ as subscripts for $(b,c)=(h,1),(1,h)$. Write
$$
 u=(b+p)/2,\quad s=p(b-p)/2,\quad a=c-u,\quad k=c+u,\quad m=c+2u.
$$
Here $m=1+h+p$ is common to both pairs. Put $D=1+st$. Then
$$
 \Gamma=\frac{2u^2(cD-u)^3(cD+u)}{Q},\qquad
 Q=D^2[D^2-tu(cD+u)/2]=D^4[1-tv(c+v)/2].
$$
We have $hQ_n\le Q_o$. Indeed $D_n\le D_o$, and $hA\le A^0$ since
$$
 (A-A^0)/(1-h)=t[\kappa_p(h+U+V)-U]\le(h+V-U)/2\le1/2<A.
$$

Let $G_i$ be the coefficient of order $i$ at zero of $\Gamma$. Put $d_i=-[t^i]Q$ for $i=2,3,4$, where $[t^i]$ denotes extraction of a single coefficient. Multiplication gives
$$
 d_2=s(3uc/2+u^2-6s),\quad
 d_3=s^2(3uc/2+u^2/2-4s),\quad d_4=s^3(uc/2-s).
$$
These are nonnegative since $s\le u^2/4$ and $c\ge u/2$. Subtracting the quadratic Taylor polynomial leaves $t^3 P/Q$ where
$$
\begin{aligned}
 P={}&G_3+tN+t(d_2G_2+d_3G_1+d_4G_0)\\
 &+t^2(d_3G_2+d_4G_1)+t^3 d_4G_2,\qquad N=2u^2s^4 c^4.
\end{aligned}
$$
We show $P_n\ge0$ and $hP_n\ge P_o$. This suffices for (1).

Write $g=h-p$, $f=1-p$. We have $d_{i,n}\ge(g/f)^3d_{i,o}$. In fact the parentheses of $d_4$ increase by $3p(1-h)/4$. For $d_2,d_3$ their changes divided by $1-h$ are respectively $13p/4-(1+h)/4$ and $5p/2-(1+h)/8$. The old parentheses are at least $5/8-3p$ and $1/2-2p$. Thus each new parenthesis is at least $g/f$ times the old, using $1-g/f=(1-h)/f$.

The next sections establish the remaining comparisons
$$
 G_{i,n}\ge0,\quad h(g/f)^3G_{i,n}\ge G_{i,o}\quad(i=0,1,2),
 \qquad G_{3,n}\ge0,\quad h(G_{3,n}+N_n)\ge G_{3,o}+N_o .\tag{2}
$$
Since $hN_n\le N_o$ by $g/f\le h$, the last inequality implies $h(G_{3,n}+tN_n)\ge G_{3,o}+tN_o$.

## 2. The two lowest orders

Use
$$
 G_0=2u^2 a^3 k,\qquad G_1=2u^3 a^2(a k^2/2+2sm).
$$
Put $x=(1-h)/g$, $r=p/g\le1$. Then
$$
 \frac fg=1+x,\quad \frac{u_o}{u_n}=1+\frac x{1+2r},\quad
 \frac{a_o}{a_n}=\frac{1-x}{1+2x},\quad
 \frac1h=1+\frac x{1+r},\quad k_n\ge k_o.
$$
The activity assumption implies $x\le1+r h f$. When $x\ge1$, $hf=(1+r)(1+x)/(1+r+x)^2\le2(1+r)/(2+r)^2\le1/2$.

For $x\le1$, $a_o/a_n\le(1+x)^{-3}$ by multiplication. This gives the $G_0$ comparison immediately, which is automatic for $x>1$. For $G_1$ put
$$
 R=\frac{4s_n m}{a_n k_n^2}=\frac{4r(2+3r+x)}{(1+2x)(3/2+2r+x)^2},\qquad
 U=(1+2x)R\le\frac{4r(2+3r)}{(3/2+2r)^2}\le\min(4r,2).
$$
At $x\le1$ the ratio of the parentheses in $G_1$ (old over new) is at most
$$
 \frac{(1-x)/(1+2x)+(1+x)R}{1+R}
 =1-\frac{(3-U)x}{1+2x+U}.
$$
For $y=x/(1+x)$ and $v=2r/(1+2r)$ this is at most $1-(1-3v/2)y$, since
$$
 \frac{(1+x)(3-U)}{1+2x+U}\ge
 \min\left(\frac{3-U}{1+U},\frac{2(3-U)}{3+U}\right)\ge\frac{1-r}{1+2r}.
$$
For the last inequality use $U\le1+6r/(2+r)\le1+4r/(1+r)$, from $U\le4r$ for $r\le2/5$ and $U\le2$ otherwise. Consequently
$$
 \frac{(1+x)^3G_{1,o}}{hG_{1,n}}
 \le(1-vy)^3(1+x)[1-(1-3v/2)y]\le1.
$$
Indeed the final two factors multiply to $1+3vx/2\le1+3vy$ and $(1-vy)^{-3}\ge1+3vy$.

For $x\ge1$ drop the term $a_o k_o^2/2\le0$. Since $R\le 4r(3+3r)/(3(5/2+2r)^2)\le32/81$, we get
$$
 \frac{(1+x)^3G_{1,o}}{hG_{1,n}}
 \le \frac{32(1+x)^4}{113h}
 \left(1+\frac{x}{1+2r}\right)^3\left(\frac{x-1}{1+2x}\right)^2.
$$
Use $x\le1+r/2$. Then the product of the last two powers is at most
$$
 \left(\frac{2+5r/2}{1+2r}\right)^3\left(\frac{r}{6+2r}\right)^2\le \frac{27}{512}
$$
by monotonicity, since the logarithmic derivative has the sign of $17r^2+17r+8$. If $r\le1/2$ use $h\ge1/2$ and $x\le5/4$ to conclude. If $r\ge1/2$ use $1/h\le11/6$ and $hf\le12/25$. Thus $x\le37/25$ and $(x-1)/(1+2x)\le (32/33)r/(6+2r)$. The bound is then at most
$$
 \frac{32}{113}\left(\frac{62}{25}\right)^4\frac{11}6\frac{27}{512}\left(\frac{32}{33}\right)^2<1.
$$

## 3. Signs of the two new terms

The remaining Taylor expressions obtained by multiplication by $Q$ are
$$
\begin{aligned}
 G_2={}&2u^3 a[u a^2 k^3/4+s a(3u-c)k m/2+2s^2(5u^2-c^2-cu)],\\
 G_3={}&u^5a^3k^4/4+u^4s a^2 k^2(2u-c)m\\
 &+u^3s^2 a(c^4-2c^3u-14c^2u^2+6cu^3+21u^4)
 +4u^3s^3(c^3-10cu^2+10u^3).
\end{aligned}
$$
For the new terms $c=1$, $1/4\le u\le3/4$. For $G_2$ the last two summands inside the bracket are nonnegative if $u\ge3/5$. Otherwise $u a^2 k^3/4\ge (1/4)(2/5)^2(5/4)^3/4$, and the last summand is at least $-2s^2\ge-2(9/100)^2$ by $s\le u^2/4$ and $5u^2\ge u$. The middle summand can be negative only if $u<1/3$. There the two losses sum to at most $(1/36)(1/4)(4/3)(5/3)/2+2/36^2$, also less than this lower bound for the first term.

For $G_3$ put $\ell=s/u^2\le1/4$. Then
$$
 \frac{4G_3}{u^5}\ge (1-u)^3(1+u)^4
 +4\ell\left[u(1-u^2)^2(4u^2-1)-u^2(1-u)-u^4/8\right].
$$
Here the quartic is bounded below by $-4$ using $21u^4-14u^2\ge-7/3$, and $1-10u^2(1-u)\ge-1/2$. The first product decreases. At $u\le1/2$ it exceeds $3/5$, while $u(1-4u^2)\le1/5$. For $1/2\le u\le7/10$ the first product exceeds $1/5>4/27+(7/10)^4/8$. Above $7/10$ it exceeds $7/50$ and the positive term in brackets exceeds $1/8$. This gives both required signs.

## 4. The second-order comparison

Normalize the two abilities about their mean by
$$
 w=(1-h)/(1+h)\le1/3,\qquad r=2p/(1+h)\le(1-w)/2 .
$$
In polynomial expressions below evaluate $G_i,N$ at $(b,c,p)=(1-w,1+w,r)$. Interchanging the original abilities replaces $w$ by $-w$. Write $\mathcal D f=(f(w)-f(-w))/(2w)$. By homogeneity the $G_2$ inequality in (2) reduces to
$$
 \mathcal D[(1-w)(1-w-r)^3 G_2]\ge0 .
$$
Put $v=w^2/(1-r)^2\le1/4$, since $w\le\min(1/3,1-2r)$. Substitution of the formula in §3 gives
$$
 \frac{2048}{(1-r)^5}\mathcal D[(1-w)(1-w-r)^3G_2]
 =A+Bv+Cv^2+(1-r)T v^3,
$$
where
$$
\begin{aligned}
 A={}&54+157r+93r^2-719r^3-483r^4+2183r^5+3223r^6+1451r^7+185r^8,\\
 B/2={}&-130+375r+159r^2+4811r^3+13951r^4+4533r^5-8291r^6-4791r^7-377r^8,\\
 C={}&-2006-57r+16919r^2+79507r^3-35689r^4-97323r^5+15605r^6+27665r^7+1523r^8,\\
 T={}&4(3154-12761r+24100r^2+14437r^3-34686r^4-1183r^5+9352r^6+467r^7)\\
 &+w^2(-2006-24999r+52552r^2-2626r^3-22986r^4-1231r^5)\\
 &+2w^4(145r^3+2436r^2+1509r-130)+27w^6(r+2).
\end{aligned}
$$
The first line of $T$ is at least $4(3154-12761r+22000r^2)>5200$. The coefficient of $w^2$ is at least $-2006-24999r$, so $T>3500$. Also $A>0$ since $2183r^4-719r^2\ge-60$ and $483r^3<61$. The positive $r^4$ term in $B$ covers all higher losses. Thus $B\ge-260+750r+9622r^3$. Likewise $C\ge-2035+16000r^2$ by grouping powers of degree at least three. At $r\ge1/4$ both $B,C$ are positive. Indeed $C(1/4)>0$ and $C'>0$ there since $3\cdot79507>2\cdot35689+5\cdot97323/4$.

For $r\le1/4$, $A\ge54+100r$ by $719r^2+483r^3\le57$. A lower bound is therefore
$$
 54+100r-(260-750r)v-(2035-16000r^2)v^2+2500v^3 .
$$
This decreases in $v\le1/4$. Substituting $1/[9(1-r)^2]$ for $v$ and multiplying by $729(1-r)^6$ gives
$$
 2491+18324r-90585r^2+466920r^3-987570r^4+918054r^5-398034r^6+72900r^7 .
$$
The cubic and quartic together are at least $220000r^3$, and $18324-90585r+220000r^2>0$.

## 5. The third-order comparison

In the same normalization it suffices to show $\mathcal D[(1-w)(G_3+N)]>0$. Indeed $N$ has two more degrees than $G_3$, so returning to the original variables multiplies its contribution by the squared mean, at most one. Its contribution is nonpositive by $hN_n\le N_o$.

Put
$$
 16384\mathcal D[(1-w)(G_3+N)]=A+2B w^2+C w^4+4D w^6+E w^8+2F w^{10}+27w^{12}.
$$
The two lowest terms suffice up to a small loss. Directly,
$$
\begin{aligned}
 A={}&351+1116r+2240r^2+4008r^3+827r^4-6712r^5+1704r^6\\
 &+13344r^7-19051r^8-24068r^9+12280r^{10}+12312r^{11}+1649r^{12},\\
 B={}&-1371-2102r-3948r^2-2944r^3-18578r^4+148r^5+81212r^6\\
 &+24368r^7-42571r^8-6670r^9+5224r^{10}.
\end{aligned}
$$
Thus $A\ge351+1116r+2240r^2+2330r^3$ by grouping the powers from degree six on. Also $B\ge-1371-2102r-5200r^2-2944r^3$ since the terms from degree six on are at least $69000r^6$ and $18578r^2-69000r^4\le1252$. Hence $A+2Bw^2\ge46+648r+1084r^2$.

For completeness the remaining loss is bounded by grouping higher powers of $r$ with the indicated positive terms.
$$
\begin{aligned}
 C={}&6717+9944r+22496r^2-48112r^3-253542r^4+6616r^5\\
 &+r^6(129304-49024r-40463r^2-2048r^3-512r^4)
 \ge-87442r^2,\\
 D={}&175-15974r+19484r^2-1840r^3-13565r^4+18638r^5+8370r^6+128r^8\ge-18250r,\\
 E={}&-1047+18060r+23328r^2-26616r^3-7869r^4+2048r^5+512r^6\ge-1047,\\
 F={}&45-990r-684r^2-256r^4\ge-1364r .
\end{aligned}
$$
Using $w\le1/3$, the total loss is below $1080r^2+101r+1$. This proves the last comparison and hence (1).
