# Rotation when the last two voters copy after two consecutive votes against vote one

**Theorem.** Let $0<x\le h<1$, $h\ge K(x/2,1)$ and $0<w\le z\le K(K(-x/2,1),h)$. Then
$$
 V(x,h,1,z,w)>V(x,1,h,z,w).
$$
More generally for $z\le3/4$, the baseline and the two histories with vote three against vote two give a strictly positive difference. This last assertion excludes both suffix gains on the history where votes two and three agree against vote one.

Use the [conditional identities](../common/README.md), the [agreement calculation](agreement.md), and its notation $p=x/2$, $d=1-h$, $B$ and $U_b,M_b,D_b,E_b$. All differences are new minus old, scaled by $16h/d$. Write $q=tp$. In particular $0\le q\le p\le h/2$ and $1/2\le h\le1$.

## Suffix slopes

The gain over following the third posterior of magnitude $k$ is $\phi(k)+J_\pm(k)$, where $\phi(k)=(z-k)_+^2/(4z)$ and the sign is positive if the majority is favored. At $k<z$ put
$$
 m=k/z,\quad W=w/z,\quad T=tz^2,\quad A=1\mp m,\quad D=2\mp Tm(1\pm m),\quad E=WD.
$$
On the active piece $E>A$, write $r=A/E$. Direct differentiation gives
$$
 J_\pm(k)=z A(E-A)^2/(16E),\qquad
 -16J_\pm'(k)=\pm[E(1-r)(1-3r)+AWT(1\pm2m)(1-r^2)] .
$$
Both corrections vanish on the other pieces. For $T\le9/16$,
$$
 -J_-'(k)\le1/20,\qquad -J_+'(k)\le m/8. \tag{1}
$$

* For the minus sign $E\le M=137/64$. Use $-E(1-r)(1-3r)=E/3-3(A-2E/3)^2/E$. This suffices for $m\le1/2$. Otherwise $A>2M/3$ and $1-r^2\le2(M-A)/M$. Thus $M(4/5+16J_-')$ is at least
$$
 4M/5-M^2/3+3(A-2M/3)^2-9(2m-1)(M-A)/4>0
$$
by its negative discriminant $-839/16384$.
* For the plus sign the right side for $-16J_+'$ is convex in $r$ since it is a positive multiple of $1/r$ plus an affine function. The endpoint $r=1$ gives zero. At $W=1$,
$$
 2m+16J_+'=\frac{A(1+3m)}2+
 Tm(1+m)\left(1-\frac{3A^2}{2D}\right)
 -AT(1+2m)(1-A^2/D^2).
$$
Since $2A\le D\le2$, the middle term is nonnegative. The other two terms sum to at least $A(5+24m-27m^2+18m^3)/64\ge0$. The same identity gives $-J_+'\le m/8+T/64$ for arbitrary $T\le1$. Indeed substitute $2A,2$ for $D$ in the middle and last terms respectively. Adding $T/4$ to this affine bound gives $m^2(3+8m-2m^2)/4$ at $T=1$.

## A common denominator for each history

Let $A$ denote opening agreement then dissent and $S$ opening split then dissent from vote two. For each take $j=p,-p$ respectively and write
$$
 D_b(j)=2+tj(b-j),\quad v_b=(b+j)/D_b(j),\quad
 \kappa_j=(v_1-v_h)/d=\frac{2(1-tp^2)}{D_1(j)D_h(j)}.
$$
Thus $v_b=U_b,M_b$ respectively. Put
$$
 \alpha_j=1-v_h,\quad\beta_j=h-v_1,\quad
 H_j=2-tv_h(1+v_h),\quad H_j^0=2-tv_1(h+v_1).
$$
Then $H_j^0\le H_j$. For $A$ this is proved in [the agreement case](agreement.md). For $S$ use $\kappa_{-p}\ge1/2$ and $v_1\ge v_h$, so $\kappa_{-p}(h+v_1+v_h)\ge v_h$.

In the old order increase $H_j^0$ to $H_j$ in the mass and magnitude. This leaves their product unchanged and can only increase the old suffix gain. Indeed the conditional gain is nonnegative and decreasing by convexity of the [conditional value](../common/README.md) and its slopes in $[-1/2,1/2]$. The resulting new and old masses and magnitudes are
$$
 a_j=\frac{(h+j)D_h(j)\alpha_j H_j}{16h},\quad
 b_j=\frac{(1+j)D_1(j)\beta_j H_j}{16h},\qquad
 r_j=\alpha_j/H_j,\quad s_j=\beta_j/H_j.
$$
Since $\alpha_j-\beta_j=d(1+\kappa_j)$, direct cancellation gives
$$
 \frac{16h}d(a_j-b_j)=H_j n_j,\qquad
 \frac{16h}d b_j(r_j-s_j)=X_j,
$$
$$
 n_j=1+h+j[4-t(h+p^2)]\ge0,\qquad
 X_j=(1+j)[hD_1(j)-1-j](1+\kappa_j)\ge0.
$$
Use subscripts $A,S$ in place of $p,-p$. The two changes of mass times magnitude sum to
$$
 n_A\alpha_A+X_A+n_S\alpha_S+X_S=B+4(h-p^2). \tag{2}
$$
In fact on an opening split, the mass times magnitude for an agreeing third voter minus that for a dissenting third voter is the incoming weighted magnitude, by the martingale identity. Its scaled change is $16h(Q_h M_h-Q_1 M_1)/d=-4(h-p^2)$. On the other hand $B$ is the sum of the changes on $A$ and on split then agreement, since these are exactly the histories with posterior against vote one.

## A single quadratic

If $z\le s_S$ the [agreement estimate](agreement.md) suffices. For $z>s_S$, take a supporting line to the plus-sign gain at $s_S$. By (1), the scaled $S$ contribution is bounded below by
$$
 -X_S(1/2-3s_S/(8z)).
$$
Here we discarded the excess new mass. For $A$, retain $\phi$ on both histories and bound the correction difference by $-X_A/20$. If $z<r_A$, evaluating this joint lower bound at $r_A$ only decreases it. Indeed $S$ and the old $A$ term decrease in $z$, while the new $\phi$ stays zero. Thus we only need positivity of the ordinary quadratic for $z\ge r_A$. Multiplication by $4z$ and (2) give
$$
 H_A n_A z^2
 -2\left[4(h-p^2)-B+X_A/10-n_S\alpha_S\right]z
 +\frac{n_A\alpha_A^2+X_A(\alpha_A+\beta_A)}{H_A}
 +\frac{3X_S\beta_S}{2H_S}. \tag{3}
$$

The following lower bounds have low degree in $p$ at fixed $q$.
$$
\begin{aligned}
 n&=1+h+4p-q(h+h^2/4),&
 m&=1+h-4p+q(h+hp-h^2/4),\\
 a&=(2-h-p)/2+qh^2/6,& b&=(2h-1-p)/2+q/6,\\
 u&=(2-h+p)/2-2qh^2/5,& v&=(2h-1+p)/2-2q/5,\\
 I&=(1+p)[2h-1-p+qh(1-p)],&
 J&=(1-p)[2h-1+p-qh(1+p)],\\
 X&=(3-q)I/2,& Y&=(3+qh)J/2.
\end{aligned}
$$
Then $n_A\ge n>0$, $n_S\ge m\ge0$ by $hp-h^2/4\le p^2\le h^2/4$. Also
$$
 \alpha_A\ge a,\quad\beta_A\ge b,\quad
 \alpha_S\ge u,\quad\beta_S\ge v .
$$
Use $D_b\le9/4$, $E_b\ge5/4$ and $b^2-p^2\ge3b^2/4$ for either ability $b\in\{h,1\}$. All factors used below are nonnegative, including $a+b$. We have $X\le X_A\le3I/2$ and $Y\le X_S$ by
$$
 \frac{1-q}2\le\kappa_p\le\frac12,\qquad
 \kappa_{-p}\ge\frac{1+qh}2.
$$
For the lower bounds substitute $2+q(1-p)$ for both positive-sign denominators and $2-q(h+p)$ for both negative-sign denominators. The remaining inequalities follow by squaring out and using $(1+qh)(h+p)\le4h$.

Finally $H_A/H_S\ge1-q$. Indeed let $U=U_h$, $M=M_h$. Then
$$
 U-M=\frac{2p(1-thM)}{D_h},\quad U+M-h=\frac{q^2 h(h^2-p^2)}{D_h E_h}.
$$
Hence
$$
 (D_h/2)H_S-(1-thM)(1+U+M)
 =d[1-tM(1+M)]+thMU+q(h-p)H_S/2-(U+M-h)\ge0
$$
by $M\le1/2$, $H_S/2\ge5/8$, $qh(h+p)/(D_h E_h)\le3/10$. This proves the ratio bound.

By the baseline estimate in [the agreement case](agreement.md),
$$
 B\ge 3h-1-h^2-3p^2+qp[9/16+h(1+h)/2].
$$
Define
$$
 \begin{aligned}
 P&=1+h+h^2-p^2-qp[9/16+h(1+h)/2]+3I/20-mu,\\
 R&=n a^2+X(a+b)+3(1-q)Yv/2.
 \end{aligned}
$$
Thus (3) is at least $H_A n z^2-2Pz+R/H_A$. It suffices to show
$$
 R-P_+^2/n>0,\qquad \tfrac12\le h\le1,\quad 0\le q\le p\le h/2. \tag{4}
$$
This also proves the stated theorem since $K(M_1,h)\le(h+M_1)/2\le3/4$ and the old suffix gain on split then agreement vanishes there.

## Concavity in the first ability

Hold $q,h$ fixed. The perspective $P_+^2/n$ is convex since $n$ is affine and $P_{pp}=(17-13hq)/10>0$. Also $R$ is concave. To see this put $G=120R_{pp}$. Then
$$
 G_p=90[3h^2q^2(1-q)+hq(18-10q)+5q+11]>0.
$$
At $p=h/2$ the second derivative in $h$ of $G(h/2,h,q)$ equals
$$
 2q[ hq(765-885q)+72q^3+18q^2+575-640q]\ge0.
$$
The values at $h=1/2,1$ respectively are
$$
 (144q^4+397q^3-3169q^2-62q-180)/8,\qquad
 72q^4-113q^3-725q^2+1106q-495.
$$
They are negative on $[0,1/2]$ by grouping the first two powers with the quadratic term in the first expression and using the negative discriminant of the last three terms in the second. Only $p=q$ and $p=h/2$ remain.

## Endpoint $p=q$

Substitute $q=p$ throughout this section, with $'$ denoting the resulting $p$ derivative. Set $\ell=3/8+4h/5-p>0$, $D=n\ell-P$, $E=R-\ell P$, $d=1-h$. We have
$$
 mu\le(1+h-11p/4)(2-h+p)/2\le(1+h)(2-h)/2
$$
by monotonicity in $p$ of the middle expression. Hence $P\ge h/2+3h^2/2-41h^2/64-9/80>0$, using $I\ge-3/4$. It suffices to establish $D,E>0$.

Since $D'''=3h(5+16d-8d^2)/10>0$, $D'$ is convex. Its two endpoint values times 160 equal
$$
 76d^3-555d^2+102d-55,\qquad
 32d^5-224d^4+298d^3+283d^2-818d-3.
$$
Both are negative as $0\le d\le1/2$. Therefore
$$
 320D\ge320D(h/2)=30+3d+40d^2+215d^3-192d^4+80d^5-8d^6>0.
$$

We next show $E''>0$. Its derivative $E'''$ is concave and starts positive, since
$$
\begin{aligned}
 E^{(5)}&=-2h(27ph+40d^2-53d+47)<0,\\
 1200E'''(0)&=1045+1013d+8980d^2-6704d^3-3674d^4+500d^5-50d^6>0.
\end{aligned}
$$
Thus $E''$ takes its minimum at an endpoint. Both endpoint values are positive by grouping higher powers in pairs and checking the negative discriminants of the first three terms.
$$
\begin{aligned}
 14400 E''(0)&=13873-89604d+146426d^2+67520d^3+16584d^4-4304d^5,\\
 14400 E''(h/2)&=32758-90726d+90053d^2+183116d^3-157491d^4+121810d^5-29325d^6+300d^7 .
\end{aligned}
$$
Put $v=h-1/2\in[0,1/2]$. Then
$$
\begin{aligned}
 -1843200 E'(h/2)={}&426006+1017179v+5975714v^2-14260996v^3\\
 &+5280040v^4-2048240v^5+641632v^6+486720v^7+9600v^8>0.
\end{aligned}
$$
Indeed the quadratic and cubic together are at least $-577392v$. Thus $E$ decreases and
$$
\begin{aligned}
 115200 E(h/2)={}&12528-8614d+66875d^2+2728d^3+38678d^4\\
 &+50240d^5-12344d^6+18524d^7-3835d^8+100d^9>0 .
\end{aligned}
$$

## Endpoint $p=h/2$

Write $F(q)=nR-P^2$ after this substitution. We prove $F(q)\ge1/9-3q/5+9q^2/10>0$. Again $d=1-h$.
$$
\begin{aligned}
 6400F(0)&=759+2920d-13842d^2+56320d^3-37501d^4,\\
 19200F'(0)&=-9956-40196d+457231d^2-682221d^3+226797d^4+44025d^5 .
\end{aligned}
$$
The first line exceeds $6400/9$ since $2920-13842d+37569d^2>0$. For $d\le1/4$, $1564-40196d+286675d^2>0$ proves $F'(0)>-3/5$. For $d\ge1/4$ use $d(457231-682221d)>40196$ by concavity on $[1/4,1/2]$.

Put $L(q)=230400[F(q)-F(0)-qF'(0)]/q^2$, extended by continuity. We claim
$$
 L(q)\ge L(0)+(h/2)L'(0)-74769h^4.
$$
Indeed $L'(0)/(4h)$ equals
$$
 -15295-608814d+796819d^2-74528d^3-158565d^4+32078d^5+1425d^6<0,
$$
and
$$
\begin{aligned}
 \frac{L(q)-L(0)-qL'(0)}{4h^2q^2}
 ={}&56640-80880h-49320h^2+1440h^3+4414h^4-733h^5-476h^6\\
 &+1080h(2-h)(h+2)(h+4)q\ge-74769 .
\end{aligned}
$$
Finally set $u=2h-1\in[0,1]$. Direct substitution gives
$$
\begin{aligned}
 128[L(0)+(h/2)L'(0)-74769h^4]={}&29030633+98933296u+15769164u^2\\
 &-49930528u^3-15613602u^4+4240848u^5\\
 &-98340u^6-69856u^7+1425u^8 .
\end{aligned}
$$
The linear term covers all negative terms and $29030633>128\cdot230400\cdot9/10$. This completes the endpoint comparison.
