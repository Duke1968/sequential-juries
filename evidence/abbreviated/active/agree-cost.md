# Agreement cost in the first–fifth exchange for 02431

Take $0<X,W\le y\le z\le1$, $z\ge.59$, $0\le t\le1$, with $X+W$ fixed. Write $P=P(X/2,y)$, $U=K(X/2,y)$, $M=K(-X/2,y)$ and
$$
 c=W/z,\qquad B=1/c,\qquad v=(1-K(M,1)/z)_+.
$$
The cost of the opening-agreement fifth gain, defined as minus its derivative in $X$ divided by $W$, is at most
$$
 P(2-B)_+(.050-.055v). \tag{1}
$$
In particular no restriction on the sum $X+W$ is needed for this history.

## Weights and posterior magnitudes

Use the [agreement formula](../exchange/small-z.md) with
$$
\begin{aligned}
 T&=tz^2,\quad k=K(-U,1),\quad n=k/z,\quad
 L=tU(1+U)/2,\quad H=T(1-n)/2,\\
 \alpha&=1-L,\quad \beta=1+nH,\quad l=(1+n)/(2c\beta),\\
 N&=2cl-1=n(1-H)/\beta,\qquad m=n\alpha^2\beta^2 .
\end{aligned}
$$
Here $k\le1/2<z$. The gain is $Pk\alpha^2(z+k)\beta W(1-l)_+^2/(8z)$, zero for $l\ge1$. Hence assume $l<1$, which implies $c>1/2$. Put $r=1-l$,
$$
 a=l(1-l^2)/4,\qquad d=l(1-l)^2/4,\qquad \lambda=2-B.
$$
In particular $\lambda\ge2r$ and $N=c(\lambda-2r)$. The change of $k$ in the factor following $Pk\alpha^2$ helps by the [same sign test](../exchange/agree-cost.md), using $U\le3/4$. Since $-(k\alpha^2)_U=V=(2+t-3tU^2)/4$, differentiation therefore bounds the cost divided by $P$ by
$$
 ma+c\beta^2 [VU'-k\alpha^2P'/P]d\le ma+Jcd . \tag{2}
$$
Indeed $P/U$ is increasing, $0\le U'\le1/4$ and
$$
 V-k\alpha^2/U=1-1/(2U)+t(1-2U^2)/2 .
$$
Thus one may take $J=.100$. The last expression is at most $(1-t)/3+.31t$ by maximizing at $t=0,1$ separately, and multiplication by $(1+t/8)^2/4$ gives less than $.100$. If $U\le.42$ one may take $J=.043$ by substitution of $U=.42,t=1$.

For $v>0$, since $U+M\ge y\ge cz$,
$$
 .055v\le .055(1-c/2.25)-pm,\qquad
 p\le\frac{.055}{(1+t/8)\alpha\beta^2}, \tag{3}
$$
using $(1-U)/z=2m/(\alpha\beta^2)$. We will use the following constants in (2), (3) and $m\le RN$.

| Range | $J$ | $p$ | $R$ |
|---|---|---|---|
| $U\ge.42$ or $c\ge.81$ | $.100$ | $.052$ | $1.09$ |
| $U\le.42$ and $c\le.81$ | $.043$ | $.032+.025c$ | $2.18-1.35c$ |

In the second range $N\ge.26$, so $c\ge.63$ and $r\le2/9$. Indeed $N$ increases in $n$ and decreases in $T$. Set $z=1$ and $U=.42$ to lower-bound it, giving $n=.58/(2-.5964t)$. Clearing denominators, the claim follows from
$$
 .12-.244524t+.125444t^2>0.
$$

## Bounding $R$

We have
$$
 m/N=(1-L)^2(1+nH)^3/(1-H),\qquad
 (1+nH)^3/(1-H)\le 1+2T/3+D T^2 ,
$$
where $D=.46$, or $.43$ if $n\ge.26$. Indeed the constant and linear terms are $1$ and $(1+3n)(1-n)T/2\le2T/3$. To justify the displayed quadratic upper bound, after multiplying by $1-H$ and subtracting $(1+nH)^3$, divide by $T$. This gives a concave quadratic, so check $T=0,1$. At one the [earlier bound](direct.md) $1+9/8$ suffices for $.46$. For $.43$ use
$$
 (1+n(1-n)/2)^3\le(1+2/3+.43)(1+n)/2
$$
at $n=.26$ and then compare derivatives, using $3(1-2n)(1+n(1-n)/2)^2/2\le .72(9/8)^2$.

Put $F(h,D,T)=(1-hT)^2(1+2T/3+DT^2)$. If $U\ge.42$ use $L\ge.298T$, giving $R\le\max_T F(.298,.46,T)<1.09$ for the required multiplier. Otherwise $n\ge N\ge.26$ and
$$
 L\ge T c(2+c)/8\ge T(7c/16-9/128)
$$
by $U\ge cz/2$. At $c=.63,.81$ the last coefficient is at least $.205,.284$ respectively. Thus the bounds
$$
 F(.205,.43,T)<1.326,\qquad F(.284,.43,T)<1.086
$$
give the table by convexity in $c$ using the affine coefficient, then monotonicity above $.81$.

For these three elementary maxima, $F_T/(1-hT)=2/3-2h+(2D-2h)T-4DhT^2$ is concave. For $(.205,.43)$ it stays positive through one. For $(.298,.46)$ and $(.284,.43)$ it stays positive through $.75,.8$ respectively, then decreases from a value below $.020$. At these two points $F$ is below $1.061,1.081$ respectively, giving the claims.

## Bounding $p$

It suffices to prove
$$
 f=(.032+.025c)(1+t/8)(1+tz^2/8)^2[1-tcz(2+cz)/8]<.055
 \quad(.63\le c\le.81). \tag{4}
$$
Indeed $U\ge cz/2$ and $\beta\le1+T/8$. For $c\ge.81$ use $c=.81$ in (4). For $U\ge.42$ use $c=.81,z=1$ there since $L\ge.298t$. Both give $p=.052$.

At fixed $T$ put $s=1/z$. The factors depending on $s$ are $(1+Ts^2/8)[1-Tc(2s+c)/8]$. Their product is convex since $Tc(6s+c)\le c(6+c)<8$. Thus only $z=1$, $z=.59$ and $t=1$ need checking.

* At $z=1$ put $h=c(2+c)/8$. The maximum of $(1+t/8)^3(1-ht)$ occurs at $t=1$ or $3/(4h)-2$. At one the concave cubic $f$ in $c$ is below $.054$ by its tangent at $.64$ (value below $.05391$, slope between zero and $.00006$). The interior critical value is
$$
 \frac{27(.032+.025c)(1+c)^8}{256c^3(2+c)^3}.
$$
It is log-convex since $3/c^2-8/(1+c)^2-(.025/.04775)^2>0$ throughout this interval, by checking $.81$ as the expression decreases. Both endpoint values are below $.055$.
* For $z\le.85$ the product increases in $c$ by differentiation at $.81$, using $t\le1$. At $z=.59,c=.81$ it increases in $t$ by the positive logarithmic derivative at one. At $t=1,c=.81$ it decreases in $z$, since its derivative has sign
$$
 D(z,c)=(2-c^2)z-c-z^2c(5+3cz)/8
$$
and the concave polynomial's tangent at $.8$ is negative. Thus on these faces up to $.85$ use $f(.81,.59,1)<.0546$ in argument order $c,z,t$.
* For $t=1$, $.85\le z\le1$, if $c\le.75$ then $D(1,c)>0$. Concavity of $D$ shows that $f$ has no interior maximum in $z$. If $c\ge.75$, use
$$
 D\le(2-.75^2)z-.75-z^2\cdot.75(5+3\cdot.75\cdot.85)/8<.05 .
$$
Hence $f_z\le.05225(9/8)^2\cdot.05/4<.001$, and $f(.81,.85,1)<.054$ suffices.

## The final scalar comparisons

After division by $P\lambda$, (2) gives $(ma+Jcd)/\lambda$. When $v=0$ use $m=RN$ in this expression. For fixed $r,R,J$ it increases in $c$ since the derivative has sign
$$
 Ra-2(2lRa+Jd)c(1-c)\ge Rar-Jd/2\ge0 .
$$
Take $(c,R,J)=(1,1.09,.100)$ or $(.81,1.33,.043)$ for the respective rows, increasing $.100$ to $.106$ for convenience in the first. With $u=r-.2$ the resulting quartics are bounded above respectively by
$$
 .04794+.00088u-.44u^2,\qquad .0374-.08119u-.40u^2 .
$$
These follow by dropping negative fourth powers and using $u^3\le.3u^2$ in the positive cubics. Both bounds are below $.050$.

For $v>0$ add (3). The expression is affine in $m$, so test $0$ and $RN$. Zero suffices immediately since $Jcd/\lambda\le J/32$ by $\lambda\ge2r$. At $RN$, after multiplying the slack by $\lambda/c$ and rounding $.055/2.25-.010$ down to $f_0=.01444$, it remains to show
$$
 G=.005\lambda^2+f_0\lambda+R(\lambda-2r)(p\lambda-a)-Jd>0 .
$$

**First row.** This is quadratic in $\lambda$. Its constant term is positive and the linear coefficient is positive for $r\le.02$, using $a\le r/2$. For $r\ge.02$ the discriminant
$$
 [f_0-R(a+2pr)]^2-4(.005+pR)(2rRa-Jd)
$$
is negative. To check, write $u=r-.215\in[-.195,.285]$. The constant is below $-.000016$, the linear coefficient between $0$ and $.000183$, and the terms from degree two up are at most
$$
 u^2[-.04319+.11059|u|+.46519u^2+.34975|u|^3+.07426u^4]
$$
for negative $u$. This bracket stays negative at $|u|=.195$. For positive $u$ the corresponding bracket is at most $-.04319-.11057u+.46519u^2+.07426u^4<-.035$ by convexity at the endpoints. Completing the square suffices.

**Second row.** Fix $r\le2/9$. The minimum allowed $\lambda$ from $N\ge.26$ is $\lambda_0=(2r+.52)/1.26$, at $c_0=.63/(1-r)$. If $p\lambda\ge a$ the result is immediate from $f_0\lambda\ge2f_0r>Jd$. Otherwise $R$ decreasing and $p$ increasing in $\lambda$ give
$$
 G_\lambda\ge g=.01\lambda+f_0+R[2p(\lambda-r)-a].
$$
It suffices to check $g$ at $\lambda_0$, since whenever the bracket is negative, $g$ increases. With $w=2/9-r$, substitution of $\lambda_0,c_0$ gives $(1-r)^2g$ with all coefficients positive. In ascending order the coefficients exceed
$$
 .00018,\quad .048,\quad .67,\quad 1.99,\quad 1.90,\quad .54 .
$$
Finally evaluate $G$ at the same endpoint. With $u=r-.18$, the polynomial $(1-r)G$ has constant above $.000079$, linear coefficient of magnitude below $.00105$, quadratic coefficient above $.336$ and higher terms
$$
 -\frac{2.18\cdot.52}{4\cdot1.26}u^5 + b_4 u^4-b_3u^3,\qquad
 b_4>0,\quad 0<b_3<.953.
$$
Since $u<.043$ these leave a lower bound $.000079-.00105|u|+.29u^2>0$. This proves (1).
