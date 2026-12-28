# Second–fourth exchange while a fourth vote copies

Let $x\le y<z\le1$ and $w\le x$, with $2y\ge z$. Write $V(x,y,z,w)$ for the scaled value of $(x,y,1,z,w)$. If
$$
 z\le K(M,1), \qquad M=K(-x/2,y),
$$
then $V(x,z,y,w)>V(x,y,z,w)$. This applies to 12430 outside the [triangular region](reserve.md) whenever the fourth voter copies the majority after a split opening and a third vote agreeing with the public favorite.

## Reduction to two branches

Keep $x,w$ fixed. The straight path exchanging $y,z$ increases $M$ and decreases the fourth ability. Thus the copying hypothesis persists. We prove on each smooth piece of that path
$$
 \frac{16}z(V_z-V_y)+2y/z <2. \tag{1}
$$
Here $y,z$ denote the current abilities, in either relative order, and $y/z\ge1/2$. Integrating $V_y-V_z>(y-z)/8$ proves the comparison, since the integral of $y-z$ vanishes and all values are continuous and piecewise rational.

Use the [opening notation](small.md), with $P$ the agreement probability and $U$ its magnitude. Set $a=x/(2y)$, $C=-P_y$, $j=ty^2$, $i=tx^2$. Then
$$
 0\le C\le a/(2y),\quad U-M\le ay,\quad P\ge(1+a)/2,\qquad
 z\le\frac{1+M}{2+tM(1-M)}\le\frac{3/4}{1+t/8}.
$$
As in the [baseline slope estimate](straddling.md), $B_y/y\ge1/8-i/32+i(4j-i)/256$. Hence the part of (1) through vote three is at most
$$
 \frac{iy}{2z}(1-3j/8)\le\frac38 ty(1-3ty^2/8)\le\sqrt2/6
$$
by $x\le z\le3/4$ and maximizing the last cubic.

Only third-vote dissent can leave suffix gains. Let $u=U$ or $M$, $\ell=u_y$, and set
$$
 D=2-tu(1+u),\quad k=(1-u)/D,\quad q=(1-u)D/4,
 \quad n=k/z,\quad R=q/z=nD^2/4,
$$
$$
 e=2-t(1+2u-u^2),\qquad \nu=-k_y=\ell e/D^2,\qquad
 \eta=-q_y=\ell[2+t(1-3u^2)]/4.
$$
The suffix gain after this opening equals $q[(z-k)_+^2/(4z)+H]$, with $H=H(-k)$ for $U$ and $H=H(k)$ for $M$, using the [common suffix formula](../common/README.md#2-the-two-voter-suffix). Both gains vanish when $n\ge1$. For $n<1$ applying $(16/z)(\partial_z-\partial_y)$ to the fourth gain gives
$$
 F=R[4(1-n^2)-8\nu(1-n)]+4\eta(1-n)^2. \tag{2}
$$

The change of the weights $P,1-P$ contributes $16C/z$ times the conditional gain difference. For the fourth gains alone use
$$
 \frac{16}z\partial_u[q(z-k)_+^2/(4z)]
 \le4n(1-n)-\frac{21}{16}(1-n)^2\le64/85
$$
when active, since $e\le2$ and $2+t(1-3u^2)\ge21/16$. Thus their weight change costs at most $64C(U-M)/85\le8/85$. Drop the nonpositive weight term from the fifth gain on split openings. Include the remaining positive term in the agreement calculation below.

## Agreement

We first prove $F\le5/4$. We have $n\ge1/6$, $u\ge(1-n)/(1+n)$ since $z\le(1+u)/2$, and
$$
 0\le1-2\ell=t\left[u^2-\frac{(u-x/2)^2}{1-tx^2/4}\right]\le tu^2.
$$
The expression $1-3u^2+n(1+4u+u^2)$ is nonnegative by $u\le3/4$, $n\ge1/6$. In (2) subtract the value at $D=e=2$, $\ell=1/2$, $\eta=1/4$, holding $n$ fixed. This gives
$$
 F\le\frac54-(1+4n)(n-1/2)^2+\frac t2(1-n)J,
$$
$$
 J=1-3u^2+n(1+4u+u^2)+u^2(6n-2)_+
 -2n(1+n)u(1+u)(4-u-u^2).
$$
Use $(1+u)(4-u-u^2)\ge4+15u/16$. With $v=(1-n)/(1+n)$ the result is
$$
 J\le1+n-4n(1+2n)v-cv^2,
 \qquad c=9/4\ (n\le2/3),\qquad c=7/4\ (n\ge2/3),
$$
by bounding the quadratic coefficient $n-3+(6n-2)_+-15n(1+n)/8$. Only $t=1$ needs checking in the affine upper bound. Put $h=2n-1$. Multiplying the resulting slack from $5/4$ by $64(1+n)^2$ gives respectively
$$
 16h^5+94h^4+151h^3+91h^2-35h+3,
 \qquad
 16h^5+94h^4+153h^3+85h^2-29h+1 .
$$
For $h\le0$ use $91+151h+78h^2>0$ in the first polynomial. For $h\ge0$ use $h^3\ge3h/64-1/256$ there and complete the square. In the second use $h\ge1/3$.

For the fifth gain put $W=w/z$, $T=tz^2$, $K=2+Tn(1-n)$, $E=WK$, $d=(1+n)/E$, $g=(1-d)_+$. Then $16H/z=(1+n)Eg^2$. On $g>0$, $d\ge1/(2-n)$. At fixed $z,w$, $H$ decreases in $k$, since its derivative has the sign of
$$
 1-3d+d(1+d)WT(1-2n)\le0
$$
by $3d-1\ge2d(1+d)/3$ and $T\le9/16$. At fixed $k,w$,
$$
 16H_z=Eg[-n-(2-n)d+Tn(1+n)(1+d)/K]
 \le-Eg(1+n)(1-9n/16).
$$
Also
$$
 \frac{\eta}R=\frac{z\ell[2+t(1-3u^2)]}{(1-u)D}
 \le\frac{1+u}{(1-u)(2+u)}\le28/11.
$$
Indeed insert $\ell\le1/2$, $z\le(3/4)/(1+t/8)$. The remaining quotient in $t$ has affine numerator and positive concave denominator, hence is bounded by its larger endpoint at $t=1$. Since $Cz/P\le2/3$, the total fifth contribution including the weight change, divided by $P$, is at most
$$
 R Eg(1+n)\big[(\eta/R-1+Cz/P)g-1+9n/16\big]
 \le R Eg(1+n)\left[1/9+11n/144-5n^2/8\right]
 \le1/12 .
$$
Here $Eg\le(1-n)(1+9n/16)$, and for the bound on $g$ use $g\le1-(1+n)/K\le(1-n)(1+9n/16)/2$ directly. The last bracket is at most $1/8$ and $R Eg(1+n)\le25n(1-n^2)/16<2/3$. This proves the combined bound $4/3$ on agreement.

## Disagreement

Here $u=M\le1/2$, $n\ge(1-u)/(1+u)\ge1/3$, and
$$
 \ell=\frac{(1+txu/2)^2}{2(1-tx^2/4)}\le49/64,\qquad
 \ell\le3/4+tu/16 .
$$
Indeed $tx\le2/3$, $tx^2\le4/9$ by the bound on $z$. If $tu\le1/4$ use $\ell\le(9/16)(1+3/32)^2<3/4$. Otherwise the first bound suffices. Moreover $2e\le D^2$ by subtraction, so $0\le\nu\le1/2$.

Set $h=1-n\in[0,2/3]$, $E=W[2-Tn(1+n)]$, $g=(1-h/E)_+$. Differentiating $16H/z=hEg^2$, the fifth contribution is at most
$$
 R(1-\nu)Eg(3g-2)+(\eta-R)hEg^2.
$$
The omitted term is $-RWT(n+\nu+2n\nu)hg(2-g)\le0$. On $h\le E\le2$ the upper bound is convex in $E$, as the coefficient of $1/E$ is $h^2[3R(1-\nu)+(\eta-R)h]\ge0$. Thus only the inactive endpoint and $E=2$ need checking.

For the inactive endpoint use $D^2/4\le1-tu$, $e\ge1-2tu$, $\eta\le3\ell/4$ in (2). This gives
$$
 F\le4nh(2-h)+\ell h(5h-2)<2.
$$
For $5h\le2$ use $4n(1-n^2)\le8/(3\sqrt3)$. Otherwise use $\ell\le4/5$ and the increasing cubic $h(32/5-8h+4h^2)$.

At $E=2$ the combined bound equals
$$
 \frac{2+h}{2}\{R[(1+h)(2-h)-\nu(2+3h)]+\eta h(2+h)\}.
$$
With the same substitutions, the braces are at most
$$
 n(1+h)(2-h)+\frac{\ell}{4}(-2+5h+6h^2)-ntu(2-2\ell).
$$
If the middle bracket is negative, dropping both corrections gives $2-(5h^2-h^4)/2\le2$ after restoring the prefactor. Otherwise replace $\ell$ in the middle term by $3/4$, absorbing the excess in the last term since the bracket is at most $4$ and $n(2-2\ell)>1/16$. Subtracting $2$ from the result and multiplying by $32$ gives
$$
 -12+24h-29h^2+18h^3+16h^4<0
$$
by its positive derivative and its value at $2/3$. This proves the combined bound $2$ on disagreement.

## Conclusion

The left side of (1) is at most
$$
 \sqrt2/6+8/85+4P/3+2(1-P)\le\sqrt2/6+8/85+5/3<2,
$$
which proves the exchange.
