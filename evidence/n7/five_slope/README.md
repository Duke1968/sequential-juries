# Sharp two-vote slope ratio

Let abilities and biases be in units of $M\in(0,1)$, $t=M^2$, and
$0<w,e\le1$. Write $G=T_wT_e f_0$ for posterior expectation after the
two votes, $f_0(v)=|v|/2$. Put
$$
 \phi(v)=G'(v)/v,\qquad \beta(T)=(12-4T+T^2)/16.
$$
For $0<u<v$ in the bias domain, with **either one-sided slope** at each input,
$$
 0<\phi(v)\le\frac{\phi(u)}{\beta(tw^2)}
             \le\frac{\phi(u)}{\beta(t)}. \tag{1}
$$
The sharp fixed-scale factor is $1/\beta(t)$. It is strictly below
$4/(3-t)$ for $t>0$ and tends to the sharp uniform factor $16/9$ as
$t\uparrow1$. Distinct abilities suffice in the limit. Multiplying $f_0$
by a positive constant leaves the ratio unchanged.

## 1. Slopes in units of the first ability

Set $T=tw^2$, $E=e/w$, $y=v/w$ and $F(y)=2w\phi(wy)$.
For $0<y<1$ the two posterior magnitudes are
$$
 r=\frac{1+y}{2+Ty(1-y)},\qquad s=\frac{1-y}{2-Ty(1+y)}.
$$
Here $r$ increases from $1/2$ to $1$, and $s$ decreases from $1/2$ to zero.
With $P=(1+y)[2+Ty(1-y)]/4$ the confirmation probability, put
$$
 p=P'=\frac{2+T(1-3y^2)}4,\qquad
 c=-(1-P)s'=\frac{(1-y)[2+T(y^2-2y-1)]}{4[2-Ty(1+y)]}.
$$
Then $p>0$ and $0\le c\le(1-y)/4$.
Let $m(y^2)=Pr^2+(1-P)s^2$. By [one-observation convexity](../moment/README.md#1-one-observation),
$m(X)=h_T(TX)/T$, so
$$
 \beta(T)=m'(0)\le m'(y^2)\le (3+Ty^2)/4,
$$
using $D_T(Ty^2)\ge1-Ty^2$ there. Differentiating the expectation
of $L(z)=z+(E-z)_+^2/(2E)$ at $z=r,s$ gives
$$
 F(y)=
 \begin{cases}
 1 & E\le s,\\
 1+\dfrac{E-s}{Ey}\left[c-p(E-s)/2\right] & s\le E\le r,\\
 m'(y^2)/E & E\ge r .
 \end{cases} \tag{2}
$$
Indeed $Pr+(1-P)s=(1+y^2)/2$. The mixed formula has second
$E$-derivative $-(2cs+ps^2)/(yE^3)\le0$. For $y>1$, set $r(y)=y$.
The first voter copies and $F(y)=1/\max(y,E)$.

## 2. Upper bounds at later inputs

Writing $H(y)=\min(3/2,1/r(y))$, we have
$$
 F(y)\le\min(H(y),1/E),\qquad F(y)\le5/4\quad\text{if } E\le1/2. \tag{3}
$$
For $E\ge r$, $y<1$, use
$(3+Ty^2)[2+Ty(1-y)]\le(3+y^2)(2+y-y^2)\le6(1+y)$.
On the mixed piece, $s\ge(1-y)/2$ and $E\le r\le(1+y)/2$ give
$$
 F(y)\le1+\frac{1-y}{4y}(1-s/E)
 \le\frac{3+y}{2(1+y)}\le\min(3/2,1/r).
$$
For $E\le1/2$ use $1-s/E\le y$ instead. The other pieces are immediate.
All upper bounds in (3) are nonincreasing in $y$ for fixed $E$.

## 3. A lower bound at the mixed endpoint

At $E=1/2$, $0<y<1$, write $\beta=\beta(T)$. We claim
$$
 F(y)\ge\beta+\frac12-\frac{3y}{8}\ge\beta H(y). \tag{4}
$$
For the first inequality set $D=2-Ty(1+y)$ and $h=1-T$.
Substitution of $E-s=y[2-T(1+y)]/(2D)$ in (2) gives the identity
$$
\begin{aligned}
 16D^2(F-\beta-1/2+3y/8)=Ty\big[&
 9(1-y)^2(1+3y+y^2)\\
 &+y(1-y)(19+29y+12y^2)h\\
 &+(3+3y+4y^2+7y^3+3y^4)h^2\\
 &+y(1+y)^2h^3\big]\ge0 .
\end{aligned}
$$
For $y\le1/3$ use $\beta\le3/4$. For $y\ge1/3$ compare the middle
quantity in (4) to $\beta/r$. Multiplying the difference by $1+y$ gives
$$
 f(y)=\frac{4+y-3y^2}{8}-\beta(1-y)(1+Ty).
$$
Here $f(1/3)\ge0$ since $(12-4T+T^2)(3+T)=36-T^2(1-T)$, and
$$
 f(y)-f(1/3)=(y-1/3)\left[-3y/8+\beta(1-2T/3+Ty)\right]\ge0
$$
by $1-2T/3+Ty\ge y$ and $\beta\ge9/16$.

## 4. Comparison at fixed abilities

Let $y$ be the earlier normalized input and $z>y$ the later one.
For $y<1$ there are three cases.

* If $E\ge r(y)$, then $F(y)\ge\beta/E\ge\beta F(z)$.
* If $1/2\le E\le r(y)$, concavity between $1/2$ and $r(y)$,
  (4) and the first case give $F(y)\ge\beta H(y)\ge\beta F(z)$.
* If $E\le1/2$, concavity between $s(y)$ and $r(y)$ and the copying
  formula give $F(y)\ge\min(1,\beta/r(y))$. Both entries bound
  $\beta F(z)$ from above by (3), since $5\beta/4<1$.

For $y>1$ use monotonicity of $1/\max(y,E)$. Taking independent limits
at the two distinct inputs proves (1) for every choice of one-sided slopes.
For sharpness take $w,e\uparrow1$ with $e<w$ and $u\downarrow0$.
Then $E>r(u/w)$ eventually, so $2w\phi(u)\to\beta(t)$, while
$2w\phi(1)=w\to1$ on the copying piece. Continuity gives the same
constant at the zero-scale limit.

The proof uses only the displayed algebra and the one-observation
identity. Run `python3 n7/five_slope/check.py` for independent rational
diagnostics, including both slopes at the copying threshold.
