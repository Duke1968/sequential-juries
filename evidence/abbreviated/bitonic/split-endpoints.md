# Split endpoints at small physical scale

This lemma supplies the split bound in [the exchange proof](fullw.md). Retain $z>K(M,1)$ and $1/2\le W\le1$. For $\sigma=+1,-1$ (dissent and confirmation) let $F_\sigma$ be the derivative of the suffix gain on a split, including its third-vote probability, under $(16/z)(\partial_z-\partial_y)$. Put
$$
 \bar F_+=(1-\delta)F_++1.25\delta,\qquad \bar F_-=(1-\delta)F_-.
$$
**Lemma.** Each function is convex in $W$ with the following upper bounds at $E=2W$.

| $E$ | $1$ | $3/2$ | $2$ |
|---|---:|---:|---:|
| $\bar F_+$ | $1.23$ | $1.295$ | $1.54$ |
| $\bar F_-$ | $1.74$ | $1.985$ | $2.50$ |

Here and below all decimals stand for exact rationals. The sum interpolates to the bound $H$ in the exchange proof.

## A secant estimate

Use the [split notation](halfw.md) with $m=M$, $\ell=M_y$, and set
$$
 D=2-\sigma tm(1+\sigma m),\quad k=(1-\sigma m)/D,\quad n=k/z,\quad h=1-n,\quad R=nD^2/4,
$$
$$
 e=2-t(1+2\sigma m-m^2),\quad
 \nu=\sigma\ell e/D^2,\quad \eta=\sigma\ell[2+t(1-3m^2)]/4,
 \quad \beta=1-tk(z+k)/2.
$$
We have
$$
 z/8\le x/4\le m=\frac{(1-a)y}{2(1-\delta)}\le\min(.46,y/2),\qquad
 1/2\le\ell=\frac{(1+txm/2)^2}{2(1-tx^2/4)}\le.572.
$$
Indeed $m$ decreases in $a\ge1/8$, and $xm\le1/[2(2-3/16)]$ since $x(y-x/2)\le1/2$. Furthermore
$$
 3tz^2/32\le\delta=tx(y+x/2)/4\le.375t,\quad
 1/2\le(1-\delta)\ell=1/2+txm/4\le.526,\qquad |\nu|\le.286.
$$
For the upper bound use $txm/4\le\delta m/y\le ta(1-a^2)/[4(1-\delta)]$, maximized at $a=1/2,t=1/4$. For $\nu$ use $2e\le D^2$. On dissent $n\ge.27$, $k\le1/2$, $\beta\ge29/32$. On confirmation $n\ge1/[z(2-z/8)]\ge.52$, $k\le.73$, $\beta\ge.835$. Both $n<1$, and both fifth terms are active since $h< E\beta$.

Use the polynomials
$$
 A=nE+4h-2h^2+(3-h)h^2/E,\quad B=hE+2h^2+h^3/E,\quad C=E+4h+3h^2/E,
$$
$$
 L(E)=RA+\eta B-R\nu C,\qquad L^0(E)=nA+\sigma(B-nC)/4 .
$$
Adding the derivative of the weighted fourth gain $z^2Rh^2/4$ to the fifth derivative in the [half-ability proof](halfw.md) gives
$$
 F_\sigma=L(E\beta)-Rt z^2(E/2)(n+\nu+2n\nu)h[1-h^2/(E\beta)^2] .
$$
It is convex in $E$, since the coefficient of $h^2/(E\beta)$ is
$$
 3R(1-\nu)+(\eta-R)h+Rtz^2(n+\nu+2n\nu)h/(2\beta)>0 .
$$
For dissent use $\eta,\nu>0$. On confirmation use $R\ge.52$, $\eta\ge-.322$ and $h\le.48$.

The decrease from $(1-\delta)L(E)$ to $(1-\delta)F_\sigma$ equals $tz^2 E n(1+n)/2$ times
$$
 (1-\delta)\left[RA'+\eta B'-R\nu C'
 +\frac{Rh(n+\nu+2n\nu)}{n(1+n)}(1-h^2/(E\beta)^2)\right], \tag{1}
$$
where primes denote secants between $E\beta$ and $E$,
$$
 A'=n-(3-h)h^2/(\beta E^2),\quad B'=h(1-h^2/(\beta E^2)),\quad C'=1-3h^2/(\beta E^2).
$$

On **confirmation**, (1) is at least
$$
 c_-=.9n(n+.24)-4.04nh^2/E^2-.30h-.03 .
$$
Indeed $.9n\le(1-\delta)R\le1.064n$, $-(1-\delta)R\nu\ge7n/32$, $(1-\delta)\eta\ge-.30$. This gives $(1-\delta)RA'\ge.9n(n-3.6h^2/E^2)$ even for $A'<0$, when $h>.4$ and one uses $1.064n$ instead. Use $C'\ge0$ and $3.24+21/(32\cdot.835)<4.04$. The possible negative last term costs at most $1.064h(.286-.428n)_+/(1+n)<.03$.

On **dissent**, (1) is at least
$$
 c_+=.75n^2-.263n+.25h-(2.75-1.1h)nh^2/E^2-.28h^3/E^2
 +\frac{.75h[n+.19(1+2n)]}{1+n}(1-1.22h^2/E^2).
$$
Use $.75n\le(1-\delta)R\le n$, $.195n\le(1-\delta)R\nu\le.263n$, $(1-\delta)\eta\ge.25$. In particular $\nu\ge.19$. For the coefficient of $nh^2/E^2$ use $(3-h)/\beta-3\cdot.195\le2.75-1.1h$.

## Reduction to univariate bounds

For each sign we shall obtain
$$
 \bar F_\sigma\le L^0(E)+t[X+\zeta J],\qquad \zeta=z^2,\qquad
 J=-En(1+n)c_\sigma/2+J_0. \tag{2}
$$

On **confirmation** take
$$
 X=m(1-.93m)nA-(1-3m^2)B/8-(1-2m-m^2)nC/8+.003,\quad
 J_0=\tfrac3{32}[-nA+(nC-B)/4].
$$
To see this, expand $(1-\delta)L(E)$. We have $D^2/4\le1+tm(1-.93m)$, $B\le nC\le3$ and $4A\ge C$. The part independent of the explicit $t$ terms in $D^2,e,\eta$ is bounded above by
$$
 L^0-\delta nA+\delta(nC-B)/4\le L^0+t\zeta J_0
$$
since $(1-\delta)\ell-1/2\le\delta/2$. In the terms linear in $t$ from $\eta,R\nu$, replacing $(1-\delta)\ell$ by $1/2$ costs at most $.026\cdot.132\cdot3/4<.003$ after division by $t$, since $1-2m-m^2\ge-.132$.

Take the larger of the two results at $\zeta=1,(1+1.5m)/(4n^2)$, because $k\ge(1+.85m)/2$. At either endpoint $X+\zeta J$ increases in $m$, so substitute $.46$. In fact
$$
 J\ge-3nA/32-.45En^2(1+n)(n+.24)
$$
and $X_m\ge.1444nA+.365nC$ by checking its affine derivative at $m=0,.46$ (use $4A\ge C$). Hence the derivative along either endpoint divided by $E$ is at least
$$
 .5094n-.03516/n-.16875(1+n)(n+.24)>0
$$
using $A,C\ge E$, $.1444>.03516/n^2$ and concavity on $[.52,1]$.

On **dissent** take $J_0=0$ and
$$
 X=(.00765-1.053r)nA+.132(B+nC+2rnC)+\Lambda,
$$
$$
 (r,\Lambda)=
 \begin{cases}
 (.03+.16h,\ .04+.1(1-2h)^2),&0\le h\le.6,\\
 (2h-1,\ .05+1.85(h-.6)),&.6<h\le.73 .
 \end{cases}
$$
Here $D^2/4\le1-tm(1+.85m)$. Use $1-\delta\ge.9$ in the negative scale term and $m^2\ge.2m-.01$. The remaining explicit scale terms from $\eta,R\nu$ cost at most $.132(B+nC+2mnC)$ after division by $t$. Replace $m$ by $r$ in the sum, since $1.053A\ge.264C$ by substitution in $A,C$. Indeed $m\ge2h-1$ and $m\ge1/(1+16n)\ge.03+.16h$ since $n\ge(1-m)/(2z)$ and $m\ge z/8$.

The remaining cost after division by $t$ is at most
$$
 .375[1.25-nA+.25(B-nC)_+]_+\le\Lambda.
$$
For the latter inequality, the two quartics $.375[1.25-nA+j(B-nC)/4]$, $j=0,1$, are convex even after subtraction of $\Lambda$ on each piece. Their second derivatives are concave quadratics and at least $1.065$ on $[0,.6]$ and $.675$ on $[.6,.73]$. At $0,.6,.73$ their values are bounded by $.094,.041,.276$ respectively. This proves (2) and leaves $\zeta=1,1/4$ to check by linearity.

## Short polynomial checks

At fixed $E$ in the table let $G$ be the table entry minus the right side of (2), with the endpoint choices just specified. We need $G\ge0$ at $t=0,1/4$ only. The following coefficient bounds detail the arithmetic. In each row use $x=h-c$ and the three centers $c$ in order of increasing $E$. All coefficients can be taken directly by multiplication, using
$$
 nA=E+(4-2E)h+(E-6+3/E)h^2+(2-4/E)h^3+h^4/E,\qquad
 nC=E+(4-E)h+(3/E-4)h^2-3h^3/E.
$$

* For $t=0$ use centers $.50,.27,0$ on dissent and $.31,.16,0$ on confirmation. For $E=1,1.5$ expansion gives $G\ge.0045-.05|x|+.3x^2>0$. Indeed the quadratic coefficient is at least $1.20$ on dissent and $4$ on confirmation, and the cubic coefficients are $-1,-.72$ and $1.76,.906\overline6$, with quartic coefficient $-1/E$. For $E=2$ the slack is $.04+11h^2/8-h^3/2-h^4/2$ and $29h^2/8+h^3/2-h^4/2$ respectively.
* For $t=1/4$ on dissent with $h\le.6$, use centers $.58,.40,.18$ for $\zeta=1$ and $.56,.32,.04$ for $\zeta=1/4$. Then $G\ge.005-.01|x|+.4x^2>0$. To check, the constant exceeds $.005$, the linear coefficient has absolute value below $.01$, and coefficients of degrees $2$ to $6$ respectively satisfy
$$
 g_2\ge.99,\quad -1.56\le g_3\le0,\quad g_4\ge-1.12,
 \quad 0\le g_5\le.30,\quad g_6\ge-.14 .
$$
  For $x\le0$ use $|x|\le.6$. For $x\ge0$ use $x\le.28$ if $c\ge.32$. In the two remaining cases use $x\le.56$ and $g_2\ge1.28,g_3\ge-.91,g_4\ge-.81$.
* On dissent with $h>.6$ put $x=h-.6\le.13$. For $E=1$ direct multiplication gives $G\ge.025-.07x-2.51x^3-.51x^4-.14x^6>0$. For $E=1.5,2$ it gives $G\ge.08-1.5x^2-2.51x^3-.51x^4-.14x^6>0$.
* On confirmation with $\zeta=1$ use centers $.35,.26,.17$. Then
$$
 G\ge.007-.052|x|+x^2(5.79-1.52|x|-2.1x^2-.51|x|^3)>0
$$
  by $|x|\le.35$. For $\zeta=.4225/n^2$ use centers $.35,.21,.07$ and multiply $G$ by $n^2$. Then $n^2G\ge.003-.02|x|+.25x^2>0$. Indeed the constant exceeds $.003$ and the linear coefficient has absolute value below $.02$. Quadratic coefficients are at least $2.19,2.56,3.03$ respectively. The cubic lies in $[-6.5,0]$, quartic is positive, quintic in $[0,3.27]$ and sextic above $-1.07$. Use $x\ge-.35$ for negative $x$ and $x\le.13,.27,.41$ respectively for positive $x$.

These bounds prove the table.
