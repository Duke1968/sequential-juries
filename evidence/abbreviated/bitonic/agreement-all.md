# Agreement and the baseline at unrestricted scale

Consider the [straight second–fourth exchange](inactive.md), on a segment where $K(M,1)<z$. Assume $q\ge.35Y$ and $2q+r\ge1.5Y$. Here $x=q$, $y,z$ vary between $r$ and $Y$ and $w\le x$. The scale $0<t\le1$ is arbitrary. Set
$$
 a=x/(2y),\quad b=y/z,\quad a_*=7/32,\qquad
 g(a)=-.108+\begin{cases}
 1.4(a-a_*),&a\le a_*,\\
 .84(a-a_*),&a\ge a_* .
 \end{cases}
$$
**Lemma.** Write $B$ for the value through vote three, $P$ for the agreement probability, and $F$ for the conditional fourth derivative after opening agreement as in (2) of the copying proof. Then
$$
 F+\frac{2y-16B_y}{zP}\le1.25+t g(a). \tag{1}
$$
The estimate excludes the effect of differentiating the opening probabilities on suffix gains.

## A relation among the variables

We have $.175\le a\le.5$, $b\ge.5$. Put
$$
 R=(1+a)b/2,\qquad r_0=\max\left(\frac{.0875(1+a)}a,\frac{.75(1+a)}{1+4a}\right).
$$
Then $R\ge r_0$ by $x\ge.35z$ and $2x+y\ge1.5z$. Write $u=U=y(1+a)/[2+ty^2a(1-a)]$, $n=K(-u,1)/z$. Since $K(M,1)-K(-u,1)\ge(1-7t/11)y/2$ as in the [small-scale exchange](fullw.md), $1/8\le n\le10/11$. Now
$$
 R(1-u)=nu[2-tu(1+u)](1+ty^2a(1-a)/2)
 \le2nu-tnu^2(1+3u/8).
 \tag{2}
$$
Indeed $y\le(2-a)u$, and $a(1-a)(2-a)^2\le5/8$ by differentiation.

Let $J$ denote the left side of (1) minus $1.25$, divided by $t$. Set
$$
 K=4n(1+2n),\quad k=1-(1-a)^4,\quad C=3-n+8n(1+n)-k(6n-2)_+,\quad p=32a^2/(1+a)^4 .
$$
Then
$$
 J\le -(1+4n)(n-.5)^2+\frac{1-n}{2}(1+n-Ku-Cu^2)
       +pR u^2+t n(1-n^2)u^2(1+u)^2. \tag{3}
$$
In fact the baseline cost divided by $tP$ is at most
$$
 x^2 b(1-3ty^2/8)/(1+a)\le16 a^2 b u^2/(1+a)^3=pRu^2
$$
by $(1-3j/8)(1+j/8)^2\le1$ for $j=ty^2$. In the [agreement derivative](inactive.md) retain $4-tu(1+u)$ in the term from the squared denominator. The coefficient multiplying $(1-2U_y)/t$ inside the bracket is
$$
 6n-2-t[1-3u^2+n(1+4u+u^2)]\le(6n-2)_+.
$$
Indeed for $n\le1/3$ the square bracket exceeds $6n-2$ by $(1-u)[3+3u-n(5+u)]$. Above $1/3$ it is positive by $u\le.75$. Moreover
$$
 0\le(1-2U_y)/t=u^2-(u-x/2)^2/(1-tx^2/4)\le k u^2
$$
since $(u-x/2)/u=(1-a)(1-ty^2a^2)/(1+a)\ge(1-a)^2$. Using $1/t\ge1$ in the negative square proves (3).

## Smaller agreement magnitude

Let $u\le.5$ and $\lambda=1.75-n$. Add $\lambda[2nu-tnu^2(1+3u/8)-R(1-u)]\ge0$ to the right of (3). Now the coefficient of $R$ is nonpositive since $p\le128/81$ and $\lambda\ge1.75-10/11$. Replace $R$ by $r_0$. The remaining coefficient of $tu^2$ is
$$
 n[(1-n^2)(1+u)^2-\lambda(1+3u/8)]\le.116
$$
by convexity in $u$, checking $0$ and $.5$. At $.5$ maximize the cubic $n[2.25(1-n^2)-19\lambda/16]$ by differentiation.

Put $v=a-a_*$ and $s=v_+$. Use the bounds
$$
 r_0\ge r=.4875-.64s-1.82\min(v,0),\quad
 p r_0\le.34+1.6s,\qquad k\le k_0=.63+1.95s .
$$
The two fractions in $r_0$ cross at $a_*$. Use their tangents there for the lower bound. The products with $p$ are $2.8a/(1+a)^3$ on the left and $24a^2/[(1+a)^3(1+4a)]$ on the right. The first increases and the second is concave on its indicated range with slope below $1.6$ at $a_*$. The last bound follows by concavity of $k$.

Thus it suffices to prove
$$
 g(a)+(1+4n)(n-.5)^2-
 \frac{1-n}2[1+n-Ku-C_0u^2]-(.456+1.6s)u^2
 -\lambda[(2n+r)u-r]\ge0, \tag{4}
$$
where $C_0=3-n+8n(1+n)-k_0(6n-2)_+$. This is piecewise affine in $a$, so take $.175,a_*,.5$.

Here are details of the three quadratic checks. Write (4) as $Au^2+Bu+D$ and put $h=n-.5$, $X=4AD-B^2$. In all three cases $D>0$ since $D\ge.126-.193|h|+h^2(3.5+4h)$. For $n\le1/3$ write $j=-h\in[1/6,3/8]$. Direct multiplication gives
$$
 X\ge.105-.42j+j^2[10.9-j^2(94-160j+80j^2)]>0.
$$
Indeed the coefficients of $j^2,j^3$ combined after extracting $j^2$ are bounded below by the smaller of $16-11.2j,11.07-.23j$. Also $j^2(94-160j+80j^2)$ increases to less than $6.4$.

For $n\ge1/3$, the constant and linear terms of $X$ and its remaining factor $Z$ in $X=X(0)+X'(0)h+h^2Z$ satisfy
$$
\begin{array}{c|ccc|c}
 a& X(0)\ge&|X'(0)|\le&Z\ge& h\text{ range for the bound}\\ \hline
 .175 & .076 &1.03&7&[-1/6,.25]\\
 a_* & .025 &.52&7&[-1/6,.25]\\
 .5 & .106 &.46&2&[-1/6,.15]
\end{array}
$$
These follow by multiplication. For example the first two $Z$ are at least $15-.77|h|-73h^2-130|h|^3-80h^4$ and the third is at least $7.99-18.27|h|-63h^2-104|h|^3-80h^4$. Thus $X>0$ by completing squares. Beyond each indicated right endpoint, $A+B\le0$ by substituting that endpoint into the decreasing cubic. The quadratic achieves its minimum on $0\le u\le.5$ at an endpoint. At $.5$ its value is at least $.051-.324h+1.59h^2+h^3>0$, and at zero we already have $D>0$. This proves (4).

## Larger agreement magnitude

Let $.5\le u\le.75$. We claim that (3) is at most
$$
 -.35+\frac14 pR\le g(a). \tag{5}
$$
For the second inequality note $pR\le16a^2/[(1+a)^3\max(2a,1.5-4a)]$, since $x\le z$ and $2x+z\ge1.5y$. Up to $a=.25$ this bound is convex, so check $.175,a_*,.25$. Above $.25$ a quarter of the bound has slope at most $.41$ by differentiation.

For the first inequality in (5), use $pR\le32/27$ in $pR(u^2-.25)$ and replace $k$ by $1$ in $C$. Since $n\ge(1-u)/[2-tu(1+u)]$, use
$$
 t\le\min(1,(2n-1+u)/(nu(1+u))).
$$
Subtract the claimed bound. For fixed $n$ the result is convex in $u$ on either piece, so we may check $u=.5,.75$ and the common boundary $n=1/(2+u)$. Indeed the second derivatives increase in $u$ and at $.5$ are
$$
 \frac{-81n^3-189n^2+405n-71}{27},
 \quad\frac{2(54n^3-135n^2+108n+5)}{27}
$$
for the two pieces when $n\ge1/3$. Both are positive on $[1/3,1]$. For $n<1/3$ only the second piece occurs and the corresponding derivative is $4(27n^3-27n^2+16)/27>0$.

At the common boundary the result is
$$
 \frac{(2u-1)(135u^4+430u^3+315u^2-444u-463)}{270(u+2)^2}\le0
$$
by convexity of the quartic and the endpoints. At $u=.5$, the negatives of the results are
$$
 (5n-2)(5n-1)(5n+1)/80,\quad (5n-2)(5n^2-2)/10,\quad (50n^3-35n^2+3)/20
$$
on $n\ge.4$, $1/3\le n\le.4$ and $n\le1/3$ respectively. All are nonnegative. At $u=.75$ their analogues, after dropping positive denominators, are
$$
 16335n^3+33480n^2-46575n+15064,\quad
 11880n^3+5535n^2-19440n+6601,\quad
 11880n^3-9045n^2+1741 .
$$
The first is bounded below by $39000n^2-46575n+15064$ for $n\ge4/11$ using $16335(4/11)+33480>39000$. The other two decrease to positive values at $4/11$ and $1/3$, respectively. This proves (5) and finishes (1).

## A uniform cap on the agreement estimate

One can replace $g(a)$ in (1) by $\min(g(a),.025)$. For $u\ge.5$ use (5) and $pR\le32/27$. For $u\le.5$ repeat the proof of (4) with $r=3/8$, $pr_0\le.594$, $k_0=.94$. Indeed $r_0$ decreases to $3/8$, the two formulas for $pr_0$ increase on their respective ranges (the derivative of the second formula has sign $2+3a-8a^2$), and $k\le15/16$.

In (4) replace $g(a)$ by $.025$ and $.456+1.6s$ by $.710$. Then $D=19/160+h/8+7h^2/2+4h^3>0$. For $h\le-1/6$ put $j=-h$. Then
$$
 X=19907/128000-929j/3200+j^2[22491/1600-4.74j-j^2(92-160j+80j^2)]>0
$$
by $j\le3/8$ and the earlier bound $6.4$ on the last product. For $h\ge-1/6$ we have
$$
 X=5619/128000-4379h/16000+
 h^2(93091/8000-10.77h-67.56h^2-114.88h^3-80h^4).
$$
Through $h=.2$ the bracket exceeds $5.7$ by $|h|\le.2$, giving positivity by completing the square. Above $.2$, $A+B=369/800-313h/200-4.68h^2-8h^3<0$, and the value at $u=.5$ is $87/1600-119h/400+1.83h^2+h^3>0$. Thus the same endpoint argument as in (4) proves the cap.
