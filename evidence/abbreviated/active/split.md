# Active rotation with $x>h$ after an opening split

Suppose $0<h<x<1$, $K(x/2,1)\le h$, $0<w\le z\le3/4$. Compare $(h,x,1,z,w)$ to $(x,1,h,z,w)$. We prove a positive difference through the baseline and histories $A,S$, where vote three opposes vote two. We exclude both suffix gains following two consecutive votes against vote one. In particular the rotation strictly improves the full value if
$$
 z\le K(K(-x/2,1),h) .
$$
Indeed the right side is at most $3/4$, and in this range the remaining old suffix gain vanishes.

Use the [agreement proof](agreement.md), [middle coefficient](center.md), and the [split comparison for $x\le h$](../rotation/split.md) with its suffix slopes. Scale all differences by $f=16h/e$, where $e=1-h$. Put $l=(x-h)/e$, $q=th/2$, $L=(x+h+h^2/x)/2$, so $7/12\le h\le x\le1$, $x/h\le3/2$ and $0\le l\le1$.

## Compression

Take $g=1,-1$ for histories $A,S$, respectively. Write
$$
 V=K(gh/2,x),\quad W=K(gx/2,1),\quad
 \alpha=1-V,\quad\beta=h-W,\quad k=(W-V)/e,
$$
$$
 H=2-tV(1+V),\quad H'=2-tW(h+W),\quad
 D=[V-k(h+W+V)]_+,\qquad \bar H=\max(H,H')=H+teD .
$$
Increase the old denominator $H'$ to $\bar H$ in the mass, decreasing its magnitude by the reciprocal factor. This increases the old suffix gain by monotonicity. With $P_n,P_o$ the respective opening probabilities, let $y=4P_o\beta=I_x,J_x$ for histories $A,S$ as defined in the middle-coefficient proof. The masses and posterior magnitudes are now
$$
 a=P_n\alpha H/4,\quad b=y\bar H/(16h),\qquad
 r=\alpha/H,\quad s=\beta/\bar H .
$$
Two differences simplify to
$$
 f(a-b)=H n_g,\qquad fb(r-s)=X_g=y(1+k+trD),
$$
$$
 n_g=\frac{4hP_n\alpha-y}e-\frac{tyD}H,
 \quad
 \frac{4hP_n\alpha-y}e
 =1+h(1-l)+Ll/2+
 g\left[\frac{h^2(1-l)}x+x-\frac{th}2\left(x-Ll/2+x^2(1-l)/4\right)\right].
$$
In particular $n_{-1}=m>0$ from the middle-coefficient proof. In both histories $r>s$, since $k\ge-1/4$ as proved below. The changes in mass times magnitude sum to
$$
 n_1\alpha_A+X_1+m\alpha_S+X_{-1}=B+N,\qquad
 N=h[4(1-x)+x^2-h^2/x]/e ,
$$
where $B$ is the scaled baseline. Indeed, after an opening with sorted abilities $(a_1,a_2)$, the mean posterior magnitude is $a_2/2+a_1^2/(8a_2)$. Its change in half magnitude is $-N$ in scaled units. The two third-vote dissent histories account exactly for the expected improvement over this baseline.

## Reduction to a quadratic

For $z\le s_S$ use [the agreement estimate](agreement.md). Otherwise use the supporting line to the aligned gain at $s_S$, exactly as in the [split comparison](../rotation/split.md). Its scaled contribution is at least $-X_{-1}(1/2-3s_S/(8z))$. On $A$ retain the fourth-vote gain and use $-X_1/20$ for the correction difference. For $z<r_A$ the resulting bound only decreases when evaluated at $r_A$. This evaluates the algebraic lower bound alone, with the same correction constant. Hence, multiplying by $4z$, we need only prove positivity of
$$
 H_A n_1 z^2-2[N-B+X_1/10-m\alpha_S]z+
 \frac{n_1\alpha_A^2+X_1(\alpha_A+H_A s_A)}{H_A}+\frac32 X_{-1}s_S .
$$
Since $X_1\le3I_x/2$ by the denominator bound (3) of the agreement calculation and $B\ge C$, the bracket is at most
$$
 P=P_0-lh(3/2-t/4)
$$
by [the middle-coefficient estimate](center.md). We next bound the remaining terms.

## History $A$

For $k=(1-l)k_b+l k_a$ first increase the ability $x\to1$ at input $h/2$, then increase the input $h/2\to x/2$ at ability 1. Write $E=2+th(2-h)/4$. The secants satisfy
$$
 k_b\ge2(1-th^2/4)/E^2\ge(1-q)/2,\qquad
 k_a\ge\frac{2-t(1-h-h^2/4)}{2(2+t/4)^2}\ge
 \max\left\{\frac14-\frac q2,\frac{8(1+h+h^2/4)}{81}\right\}.
$$
For $k_b$ multiply out, using $(1-q)(2-h)^2\le4(2-h)$. The displayed rational bound for $k_a$ decreases in $t$. For its affine lower bound use $4/(2+t/4)^2\ge1-t/4$ when $1-h-h^2/4\ge0$ and discard the positive increment to the numerator otherwise.

Moreover $k_b(h+W+V)\ge V$. Indeed $V\le(1+h/2)/E$, $W\ge V$, and
$$
 2(1-th^2/4)[2+hE/(1+h/2)]/E^2
$$
decreases in $t$. At $t=1$ the numerator minus denominator is $h(h+2)(3h^2-18h+16)/16>0$. Therefore
$$
 D\le l c,\qquad c=3/4-8(1+h+h^2/4)(h+3/2)/81\le21/40-3h/20 ,
$$
using $V\le3/4$, $W\ge V$ and $k_a\ge3/20$.

In particular $n_1\ge n$, where
$$
 n=1+3h-qh(1+h/4)-lh(5+t)/4>0.
$$
To see this, the first term of $n_1$ before subtracting $tyD/H$ equals
$$
 1+3h-qh(1+h/4)-
 l\left[\frac hx-e+h-\frac L2-\frac{th}2
 \left(\frac L2-e+\frac{x^2-e(x+h)}4\right)\right].
$$
Use $L\ge3h/2$, $h/x\le1$, $x^2-e(x+h)\ge h^2-2eh$. Also $H\ge8/9$, since $V\le K(1/2,1)$ and $tK(1/2,1)[1+K(1/2,1)]$ increases in $t$. As $I_x\le I$, it suffices that
$$
 \frac{h(3h^2+5h-2)}8-
 \frac98(1+h/2)[3h/2-1+h^2(2-h)/4](21/40-3h/20)\ge0 .
$$
Multiplication by $2560/(3-e)$ gives $235-817e+1473e^2-81e^3-54e^4>0$ by $e<1/2$ and the negative quadratic discriminant after absorbing the last terms.

The remaining bounds are
$$
 \begin{aligned}
 \alpha_A&\ge a_*=1-3h/4+qh^2/6-el(1/2-2th^2/9),\\
 H_A s_A&\ge b_*=3h/4-1/2+q/6-el/4,\\
 X_1&\ge X=(3/2-q/2-l/4)[I-el(5-3h-th/2)/4].
 \end{aligned}
$$
For the first, $\alpha_A\ge1-(x+h/2)/2+th(x^2-h^2/4)/9$ by the denominator bound $9/4$ and $x^2-h^2\ge2h(x-h)$. For the second, $\beta\ge h-1/2-x/4+tx/12$. The loss $\beta-H_A s_A=teDs_A$ is at most $tel/12$. Indeed $s_A\le(h-W_0)/[2-W_0(h+W_0)]$ for $W_0=(4+2h)/9\le W$ by monotonicity, and
$$
 243[2-W_0(h+W_0)-12c(h-W_0)]
 =56e^4-500e^3+1482e^2+153e+27>0 .
$$
Finally $1+k\ge3/2-q/2-l/4$ and $I_x\ge I-el(5-3h-th/2)/4$ by differencing the two cubics, using $x^2+xh+h^2\le3$.

## History $S$

Here $k\ge(1-l)(1/2+th^2/4)-l/4$ and $D\le29l/32$ by the [middle-coefficient calculation](center.md). Thus
$$
 X_{-1}\ge Y=[3/2+qh/2-l(3/4+qh/2)][J-el(5h-3+2th)/4]
$$
by differencing $J_x-J$. We also have
$$
 H_S s_S\ge v=5h/4-1/2-2q/5>0 .
$$
Indeed $\beta\ge h-1/2+x/4-tx(1-x^2/4)/5$, whence
$$
 (\beta-v)/(x-h)\ge (1-t)/4+t(1+1/e)/20
$$
since $x^3/(x-h)\ge1/e$ by $x\le3h/2$. To cover the loss $teDs_S$, note
$$
 s_S\le K(-1/(4-3t/2),h)\big|_{\text{update scale }1}
 \le \frac{h-2/5}{2-(2/5)(h+2/5)}+(1-t)/4.
$$
The first bound uses $W\ge K(-1/2,1)=1/(4-3t/2)$ and then increases the scale in the final update to 1. For the second the input changes by at most $(1-t)/4$ and the input derivative is at most 1 since $2-(2/5)(h+2/5)\ge36/25>\sqrt2$. Finally $29/32$ times the displayed fraction is at most $(1+1/e)/20$ by $3705h^2-5603h+2186>0$.

## Scalar target

We have $H_A/H_S\ge1-q$ by the [denominator comparison](../rotation/split.md), applied to opening abilities $(h,x)$. Since $a_*+b_*>0$ and $v>0$, the product lower bounds remain valid even when $X$ or $Y$ is negative. Thus it suffices to prove
$$
 nR-P^2>0,\qquad R=n a_*^2+X(a_*+b_*)+3(1-q)Yv/2 .
$$
The [quartic calculation](quartic.md) proves this last inequality, completing the argument.
