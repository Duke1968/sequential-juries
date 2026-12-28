# Two moment inequalities for the unrestricted large fourth ability

Continue [the unrestricted reduction](general.md), with $q=tp$, $\theta=U(1+U)$, $\eta=M(1+M)$, $w_A=W_A/t$, $w_S=W/t$. Define
$$
 A_1=n\alpha^2+X(\alpha+\beta),\quad
 S_1=m\mu^2+3Y(\mu+\nu)/4,\quad
 R=n\theta+m\eta/2-w_A-3w_S/4 .
$$
Subscript $0$ indicates formal substitution $t=0$. We prove
$$
 (A_1+S_1)\ge(A_1+S_1)_0,\qquad
 R\le R_0-4hpq,\tag{1}
$$
where
$$
 16 R_0=6h^3+10h^2p+4h^2+61hp^2+24hp+5h+8p^3+61p^2+6p+7 .
$$

## A divided difference

For $j=\pm p$ set $D_b=2+tj(b-j)$, $v_b=(b+j)/D_b$, with $j$ suppressed on both symbols. For a function of the second and third ability use
$$
 [F]=[F(b,c)]=\frac{F(h,1)-F(1,h)}{1-h},\qquad
 \langle f\rangle=\frac{1}{1-h}\int_h^1 f(b)\,db .
$$
The common-denominator calculation gives
$$
\begin{array}{rlrl}
 A_1&=L_p,& S_1&=3L_{-p}/4+m\mu^2/4,\\
 n\theta-w_A&=N_p,& m\eta-w_S&=N_{-p},\\
 L_j&=[(b+j)D_b(c-v_b)^3],&
 N_j&=[(b+j)^2(c^2-v_b^2)] .
\end{array}
$$
Indeed the old and new numerators of the second moment in the common denominator are the two terms of $L_j$. For $N_j$, multiply $c-v_b$ by $v_b(c+v_b)$ instead of squaring it.

Define two derivatives
$$
 P_j(b)=\frac{d}{db}
 \left[(b+j)^4(b-j)\frac{4+tj(b-j)}{4D_b^2}\right],\qquad
 B_j(b)=\frac{d}{db}\frac{(b+j)^3(b-j)}{bD_b}.
$$
Set $P=P_p-3P_{-p}/4$ and $B=B_p-3B_{-p}/4$. Subtracting the zero-scale values gives
$$
\begin{aligned}
 (R_0-R)/q&=\langle P\rangle+[m\eta-m_0\eta_0]/(4q),\\
 \frac{A_1+S_1-(A_1+S_1)_0}{q}
 &=\frac{h^2-(1+h+h^2)p^2}{4}
 +\frac{m\mu^2-m_0\mu_0^2}{4q}
 +\langle3hB/2-P\rangle .
\end{aligned} \tag{2}
$$
To see the first identity use $1/4-1/D_b^2=tj(b-j)(4+tj(b-j))/(4D_b^2)$. For the second expand $(c-v_b)^3$ and additionally use $1/2-1/D_b=tj(b-j)/(2D_b)$.

## Scalar derivative bounds

For $h\le b\le1$, put $r=p/b$, $u=qb$, so $0\le u\le r\le1/2$. We claim
$$
 \frac5{16}+\left(\frac{14}3-\frac{17}{12}b^2\right)r
 \le P/b^4\le \frac5{16}+\frac{16}3r,
 \qquad \frac{3B}{2b^2}-\frac{P}{b^4}\ge\frac1{16}.\tag{3}
$$
Write $v=u(1-r)$ and
$$
\begin{aligned}
 f(v)&=(4+v)/(4(2+v)^2),\\
 a(r,u)&=(1+r)^3[(5-3r)f(v)+(1+r)vf'(v)],\\
 b_1(r,u)&=(1+r)^2[(3-2r+r^2)(2+v)-u(1-r^2)]/(2+v)^2 .
\end{aligned}
$$
By differentiation, $P/b^4=a(r,u)-3a(-r,-u)/4$ and $B/b^2=b_1(r,u)-3b_1(-r,-u)/4$.

The function $a$ decreases and is convex in its second argument at both signs. Indeed
$$
 a_{uu}=\frac{2(1-r)^2(1+r)^3}{(2+v)^5}
 [(1-r)^3u^2+10(1-r)^2u+28-4r]>0
$$
for $|u|,|r|\le1/2$. Also $f'<0$ and $f'+vf''<0$ for $-3/4\le v\le1/2$, proving the slope assertion for the needed signs. Hence the upper bound on $P/b^4$ follows by setting $u=0$ and using
$$
 a(r,0)-3a(-r,0)/4=(5+84r+6r^2-28r^3-3r^4)/16 .
$$
For the lower bound it suffices to show
$$
 a(r,u)-3a(-r,-u)/4\ge5/16+14r/3-17u/12
$$
since $u\le rb^2$. Replace $a(r,u)$ by its tangent at $u=r$. The difference is now concave in $u$. At $u=r$ it is
$$
 \frac{r(32+128r-248r^2-84r^3+356r^4+41r^5-32r^6-4r^7)}{16(4-r^2)^3}\ge0.
$$
At $u=0$, write $x=1/2-r$. The difference is
$$
 \frac{r[2187+51414x+103932x^2+59640x^3-35056x^4-46560x^5-20160x^6-3456x^7]}{6144(2-r)^4}\ge0.
$$
The cubic covers the higher powers since $x\le1/2$.

For the final inequality in (3) put $g(r,u)=3b_1(r,u)/2-a(r,u)$. Then
$$
 \frac{2(2+v)^4g_u}{(1-r^2)^2}
 =-(1-r)^2(4-5r)u^2-(28r^2-24r+20)u+24r-12 .
$$
This is nonpositive at $(r,u)$ and $(-r,-u)$. For the latter use $u\le1/2$ and $14r^2-12r-2<0$. Thus $g(r,u)-3g(-r,-u)/4$ is smallest at $u=r$. For $y=r-1/3$ the difference from $1/16$, multiplied by $104976(4-r^2)^3$, equals
$$
\begin{aligned}
 &137701-682806y+12391389y^2+10475784y^3-10052343y^4\\
 &\hspace{20mm}-7041654y^5+748683y^6+726084y^7+65610y^8>0 .
\end{aligned}
$$
Indeed $|y|\le1/3$ leaves a quadratic lower bound with coefficient $6000000$ on $y^2$ and negative discriminant.

## Integration

Write $G_j=\langle b^j\rangle=(1+h+\cdots+h^j)/(j+1)$. Since $M\ge(h-p)/2\ge h/4$, the first line of (2), less $4hp$, is at least
$$
 \frac5{16}G_4+p\left(\frac{14}3G_3-\frac{17}{12}G_5-4h\right)
 +\frac{h^2}{16}(1+h/4).
$$
Only $p=h/2$ needs checking, by affinity and positivity at zero. At this endpoint the bound times 576 equals
$$
 9-87d+251d^2+511d^3-1056d^4+476d^5-68d^6>0.
$$
The quadratic has negative discriminant and $511-1056d+442d^2>0$ for $0\le d\le1/2$.

For the second line of (2) write $3h B/2-P\ge hb^2/16+(h-b^2)P/b^2$. By (3), splitting the integral at $\sqrt h$, its mean is at least
$$
 I=\frac h{16}G_2+\frac5{16}(hG_2-G_4)+\frac{p(1-h)}{48}[(56-17h)h^2-64].
$$
Indeed the positive and negative parts of $b(h-b^2)$ have means $h^2(1-h)/4$ and $(1-h)/4$. Use
$$
 \mu\ge1-h/2+(5-4h^2)p/10,\qquad
 \mu_0-\mu\le2qh^2/5
$$
since $2-q(h+p)\ge5/4$. The second line is therefore at least
$$
\begin{aligned}
 J={}&I+\tfrac14\{h^2-(1+h+h^2)p^2+(h+p^2)(1-h/2)^2\\
 &+h(1-h/2)(5-4h^2)p/5-2(1+h-4p)h^2(2-h+p)/5\}.
\end{aligned}
$$
This is concave in $p$, since $J_{pp}=h(17h-40)/40$. The activity condition gives $p\le3h-29/20$ by
$$
 1+p-(29/60+p/3)[2+p(1-p)]=(1+p)(20p^2-11p+2)/60>0 .
$$
It remains to check three endpoints.

* $80J(0)=3h^4+2h^3-11h^2+25h-5>0$.
* For $h\ge29/50$,
$$
 960J(h/2)=218h^5-979h^4+740h^3+628h^2-340h-60 .
$$
The right side exceeds 1 at $29/50$ and increases. Indeed its derivative is $h^2(1090h^2-3916h+2220)+1256h-340$. The parentheses are at least $-606$, so the derivative is positive by concavity of $-606h^2+1256h-340$.
* For $1/2\le h\le29/50$, put $y=h-1/2\le2/25$. The total derivative of $96000J(3h-29/20)$ with respect to $h$ is
$$
 654000y^4-754480y^3-1501740y^2+712822y-78659<0 .
$$
This endpoint therefore decreases toward the preceding positive endpoint.
