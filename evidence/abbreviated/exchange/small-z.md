# First–fifth exchange with a weak fourth voter

Let $0<x<w\le\min(y,z)$, $z\le1/2$, $z/2\le y\le1$. We show that $(w,y,1,z,x)$ improves on $(x,y,1,z,w)$. Along the exchange write $X\in[x,w]$, $W=x+w-X$. Primes denote derivatives in $X$ unless an argument is specified. The first two votes have agreement mass $P$, disagreement mass $Q$, and magnitudes $U,M$ respectively. The common formulas give
$$
 0\le U',-M'\le1/4,\quad U-M\le X/2,\quad 0<P'\le3/(8y),\quad Q\le1/2 .
$$
For the first two bounds put $a=X/(2y)\le1/2$. On clearing the squares of $2\pm ty^2a(1\mp a)$, the difference in each derivative bound has sign $2ty^2(1-3a^2)+t^2 y^4a^2(1\mp a)^2\ge0$. Integrate from zero to bound $U-M$.

## Value through four votes

The third voter can only leave a fourth-vote gain on dissent from the public bias. Indeed an agreeing third vote leaves magnitude at least $1/2$. For either second magnitude $v$ write
$$
 D=2-tv(1+v),\quad k=(1-v)/D,\quad q=(1-v)D/4,\qquad
 f(v)=(1+v^2)/4+q(z-k)_+^2/(4z).
$$
Then the value through four votes is $F=P f(U)+Q f(M)$. We claim
$$
 f'(v)\ge12v/25,\qquad f''(v)\ge5/16\qquad (0\le v\le3/4).
$$
For the second use the supporting-line argument of the opening lemma for the continuation $L(j)=|j|/2+g(z,|j|)$. The slope at $-k$ is $-\min(1,k/z)/2\le-1/8$ since $k\ge1/8$. Thus each supporting minorant has second derivative at least $5/16$.

On $z\ge k$ the first derivative in $v$ is concave as a function of $z$, since the coefficient of $1/z$ is $(qk^2)'/4\le0$. Only $z=1/2$ needs checking, since $z\le k$ gives $v/2$. Put $L=2-t(1+v)$. At $z=1/2$ we have $qg(z,k)=(1-v)v^2L^2/(32D)$. Its derivative multiplied by $32/v$ is
$$
 (2-3v)L^2/D+v(1-v)tL[L-4(1-v)]/D^2.
$$
Here $L^2/D\le2$, and $tL/D^2\le1/[4(1-v^2)]$ by $D^2-4tL(1-v^2)=(2-t(1+v)(2-v))^2$. For $v\le2/3$ the expression is at least $-v(1-v)/(1+v)\ge-1/4$. For $2/3\le v\le3/4$ it is at least $-1/2-2/15>-16/25$. This proves the claim.

Put $B=(PU^2+QM^2)/4$, $i=tX^2$, $j=ty^2$. We have $B'\ge X(3-j+j^2/4)/32$. Indeed
$$
 64B=4y^2+X^2\left[c+\frac{i(16-8j+j^3-ci)}{64-(16+4j)i+i^2}\right],\qquad c=3-j+j^2/4 .
$$
The fraction increases with $i$ since its numerator increases and denominator decreases. The identity $PU+QM=y/2+X^2/(8y)$ and the formula $U-M\le X/2$ give $P U'+Q M'=X/(4y)-P'(U-M)\ge0$. Thus, using $a=12/25$, $b=5/16$,
$$
 F'\ge 2aB'-(a-b)Q|M'|(U-M)\ge X[ac/16-(a-b)/16].
$$
Indeed use $f'(M)\le f'(U)-b(U-M)$, $f'(U)\ge aU$, and $f(U)-f(M)\ge a(U^2-M^2)/2$. The final bound exceeds $57X/1000$ for $y\ge z$ and $7X/100$ for $y<z$, using $c\ge9/4$ and $c\ge11/4$, respectively.

## Cost of the fifth vote

Only third-vote dissents with $k<z$ matter. Put $A=W/z$, $n=k/z$, and take sign $s=-1$ on opening agreement and $s=1$ on disagreement. Define
$$
 \beta=1-stk(z+sk)/2,\quad l=(z-sk)/(2\beta W),\quad
 H=\frac{(z-sk)\beta W}{8z}(1-l)_+^2.
$$
Thus the two fifth gains are $P q(U)H$ and $Q q(M)H$ with their respective signs. We bound **minus** their summed derivative divided by $W$. At $l\ge1$ use zero. All formulas for the gains are continuous across the switches.

For later use we give two local derivative estimates. Put $l=(1-sn)/(2A\beta)$. On disagreement, $q(M)$ increases in $X$ and $0\le k'\le1/8$, by $|\partial_M k|\le1/2$. At $l<1$, differentiation gives
$$
 -(QqH)'/W\le \frac Q4\left[n\beta^2 l(1-l^2)(1-W\beta'/\beta)
 +n(1-l)(1-3l)_+/16\right]+\frac{WP'}4\beta^2 n l(1-l)^2 .
$$
Here $q=k(D/2)^2\le k$. For $A\ge1/2$, the factor $\beta^2 n$ is bounded by maximizing $b^2(1-2bAl)$ over $0\le b\le1$. The result is $1-2Al$ through $Al=1/3$ and $1/(27A^2l^2)$ thereafter. Thus $\beta^2 n l(1-l)^2\le1/9$ and for $A\ge3/4$ even $\le1/10$. Indeed set $A=1/2,3/4$ respectively and use $l(1-l)^3\le27/256$ or $l(1-7l/6)^3\le81/896$ on the first piece by arithmetic and geometric means on the last three factors. The second piece decreases in $l$.

On agreement write $\alpha=D/2$. The derivative of $H$ with respect to $k$ at fixed $W$ has the sign of $1-3l+l(1+l)Wt(z-2k)$ on an active piece, by differentiating $(z+k)(2\beta W-z-k)^2/(2\beta W)$. If that sign is nonpositive then decreasing $k$ helps. Since $P$ increases, $U'\le1/4$, $-q'(U)\le3/4$ and $q=k\alpha^2$, we have
$$
 -(PqH)'/(PW)\le n\alpha^2\beta^2 l(1-l^2)/4+3\beta^2 l(1-l)^2/64 .
$$
Both estimates extend to $z>1/2$ when $k<z$, with the same sign condition for agreement. We apply them in [the common cost bound](inactive.md). That bound is less than $.055$ for $z\le1/2$ and $y\ge z/2$, so integration of the baseline estimate above proves the exchange, using $\int X\,dX=\int W\,dX$.
