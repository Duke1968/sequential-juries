# Fifth derivatives after a split at unrestricted scale

Use the assumptions of the [agreement bound](agreement-all.md), and put $W=w/z\le1/2$. On a split let $I_+,I_-$ denote the two conditional fifth derivatives, each including its third-vote probability. The notation of [the split calculation](split-endpoints.md) will be used with $M$ in place of the magnitude called $m$ there. In particular $s=n_+$, $v=n_-$ and $T=tz^2$. Put
$$
 E_n=W[2-Tn(1+n)],\quad h=1-n,\qquad g=(1-h/E_n)_+ .
$$
Then
$$
 I_\sigma=R(1-\nu)E_n g(3g-2)+(\eta-R)hE_n g^2
 -RWT(n+\nu+2n\nu)hg(2-g).
$$

**Lemma.** Put $d=1/z$, $m=(1-\delta)M/z$, $S=(d-m)/2$, $V=(d+m)/2$, $p=\min(V,1)$, $H=1-p$, $E=1-.266t$. If $I_++I_->0$ then $H<E/3$ and
$$
 (1-\delta)(I_++I_-)\le \tfrac78 l^2(3l-2)_+
 +p(1-H/E)[(1.25+.30t)(E-3H)-H(E-H)/4],
 \quad l=S+.3tm . \tag{1}
$$

## Dissent

We show that the last two terms of $I_+$ have nonpositive sum. Let $\ell=M_y$ and $D=2-tM(1+M)$. For $g>0$ the needed inequality, after division by $RhE_s g^2$, is
$$
 \frac{z\ell[2+t(1-3M^2)]}{(1-M)D}
 \le 1+T[1+(2+1/s)\nu]\frac{2-g}{2-T(1+s)}
$$
or its weaker version with the actual $W$. Indeed the exact last denominator after writing out $g$ gives a larger right side when $W$ decreases, since $(2-g)/g$ increases. The displayed expression uses $W=1/2$ on the right, i.e. $g=1-(1-s)/(1-Ts(1+s)/2)$ there.

Use $M\le1/(2+a)\le40/87<.46$ by $a\ge.175$, $y,t\le1$, and
$$
 \nu/\ell\ge 1/(2+M)^2\ge.165,\qquad
 \ell=\frac{(1+txM/2)^2}{2(1-tx^2/4)}\le\frac{(1+2tz/9)^2}{2-T/2}.
$$
For the first inequality, $e/D^2$ decreases with $t$ at fixed $M$ by differentiation. For the second, $a\ge x/2$ gives $xM\le2x/(4+x)\le 4z/9$. The ratio $[2+t(1-3M^2)]/(1-M)$ increases with $M\le.46$ and $D$ decreases. Also $1/s\ge2z$ and $g\le s\le1/(2z)$. Thus it suffices to show
$$
 [rY+TX(r+.33(1+z)P)]B-zAPY\ge0,
$$
$$
 P=(1+2tz/9)^2,\quad r=2-T/2,\quad A=2+.366t,\quad B=.54(2-.672t),
$$
for $(X,Y)=(2,2-T)$ and $(2-1/(2z),2-T(1+1/(2z)))$. Indeed $(2-s)/(2-T(1+s))$ lies between these two endpoint ratios, and the inequality after division by $\ell$ is weakest at the upper bound on $\ell$.

For the arithmetic put $u=(1-t)/t$, $x=z-.67\in[-.17,.33]$. Multiply the left side by $(1+u)^4$. The five coefficients in ascending powers of $u$ are bounded below by
$$
\begin{array}{c|cc}
 &X=2&X=2-1/(2z)\\ \hline
 0&.34-.91|x|+6x^2&.014-.073|x|+9x^2\\
 1&2.81-7.13|x|+17x^2&.96-6.42|x|+23x^2\\
 2&6.27-15.29|x|+16x^2&3.55-16.78|x|+20x^2\\
 3&5.44-13.06|x|+5x^2&4.24-14.30|x|+5.8x^2\\
 4&1.64-4x&1.64-4x .
\end{array}
$$
These follow by multiplication, absorbing terms of degree three and higher in $x$ by $x\ge-.17$ in the quadratic factor. For example the coefficient in the right column at degree two begins $3.5527\ldots-16.7738\ldots x+x^2(22.2111\ldots+11.0734\ldots x+.6656\ldots x^2)$. The first three rows are positive by completing squares, the last two by $|x|\le.33$.

Now $R(1-\nu)\le(7/8)s$ since $D^2/4\le1-tM$, $\ell\ge1/2$ and $e\ge2-t(1+2M)$. Hence
$$
 I_+\le(7/8)s^2(3s-2)_+\le(7/8)l^2(3l-2)_+ .
$$
Indeed $g\le s$, $E_s\le1$ and
$$
 K(-M,1)-(1-M)/2\le tM(1+M)/(2(2+M))\le.3tM
$$
give $s\le d/2-(.5-.3t)M/z\le l$.

## Confirmation

Here $-\nu\le.385$. To verify this, $e/D^2$ increases in $M$ by differentiating. When $x\le7/8$ use $M\le.5$ in this quotient and $xM\le2x/(4+x)$ in $\ell$. The result is bounded by
$$
 (1+7t/39)^2/[2(1-49t/256)(2+t/4)]\le.385 .
$$
When $x\ge7/8$ use $M\le16/39$ in $e/D^2$ and $\ell\le(1+.2t)^2/(2-t/2)\le.5+.46t$ by convexity. This gives $(1+.92t)/(2+.24t)^2<.385$. Both bounds increase in $t$.

Thus the possible positive last contribution after division by $RhE_v g$ is at most $.27(2-g)$. Indeed
$$
 \frac{T[-v-(1+2v)\nu]_+}{2-Tv(1+v)}
 \le\frac{.385-.23v}{2-Tv(1+v)}\le.27.
$$
For $v\le2/3$ insert $T\le1$ and check the quadratic on $[.5,2/3]$. For $v\ge2/3$ use $\sqrt{t}K(M,1)\le2/3$ from the [posterior bounds](../common/README.md), hence $Tv(1+v)\le10/9$.

For $g\le.5$ this possible gain cannot overcome the negative first term since $h\le.5$. For $g\ge.5$ absorb it in $.81RhE_v g^2$. This leaves a negative term of size at least $vhE_v g^2/4$ even after weighting by $1-\delta$, since $R\ge v$, $-\eta\ge.25$ and $1-\delta\ge5/8$. Moreover
$$
 (1-\delta)R(1-\nu)/v=(1-\delta)D^2/4+(1+txM/2)e/8\le1.25+.30t.
$$
Use $D^2/4\le1+17t/64$, $e\le2+t/4$ and $\delta\ge txM/2$.

If $I_++I_->0$ then $h<E_v/3$ on confirmation. This follows immediately if $I_->0$. Otherwise $I_+>0$ implies $1-s<E_s/3$ and
$$
 1-v<E_v/3-(v-s)/2
$$
because $E_s-E_v=WT(v-s)(1+s+v)\le1.5(v-s)$. Therefore the confirming derivative after weighting is bounded by
$$
 v(1-h/E_v)[(1.25+.30t)(E_v-3h)-h(E_v-h)/4].
$$
This expression is nonnegative: in the second case use $v-s\ge(1-t/2)M/z\ge1/16$ from the difference of the two third magnitudes. On the nonnegative part it increases with $v$ and $E_v$ by inspection.

Finally $v\le V$ holds since $2\delta/t\le(1-M)(1+zm)$. Both sides are worst at $y=t=1$, where this is $a(1+a)\le(1+a)(3-a)/(2(2+a))$, true by $a\le1/2$. Also $M\ge y/4\ge z/8$, so $k=K(M,1)\ge1/(2-M)\ge1/(2-k/8)$ gives $k^2>.266$. Hence $E_v\le1-tk^2\le E$. Substitution proves (1).
