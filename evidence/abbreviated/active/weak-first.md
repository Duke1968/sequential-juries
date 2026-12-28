# Direct ADO comparison when the first voter is weak

**Lemma.** For $0<x\le w\le y\le z\le1$, $z\ge.59$, $y\ge z/2$, $x\le z/4$, ADO $(y,z,1,w,x)$ strictly improves on $(x,y,1,z,w)$ at every scale.

Use Appendix R for $2w+y\le1.5z$. Otherwise write
$$
 a=x/z\le1/4,\quad b=y/z\ge1/2,\quad c=w/z\in[1/4,b],
 \quad d=1/z=1+e,\quad 0\le e\le.7,\quad I=t/d^2 .
$$
Use units $z^2/64$. We extend the full-square method in AR and AY. The extra contribution retained here is ADO's fourth-vote gain following a split and then dissent. The gain from confirmation may be omitted.

## Baseline and the rival's split fifth gain

Use $D(b)$ of AY for ADO's baseline advantage over the rival through four with the full fourth square credited on all histories. This remains a lower bound for $d>4/3$ since the moment calculation uses only $a\le b$, $a\le.43$, $d\ge1$. At a copying threshold we overestimate the gain by extending the square. The entire square on unanimity will be restored separately.

Set
$$
 \chi=1-t(1-21t/64)(1/(2d)+1/4),\qquad
 L=\tfrac34 d a^2[3-I+I^2/4+4Ia^2/15].
$$
The rival's fifth gain after an opening split is at most $(16/27)(2-a)dc^2\chi$ by AR. Indeed when the fourth voter copies, the fifth gain is zero, so the bound by a positive multiple of $\beta^2$ still holds. The conditional moments used to average this square do not involve the fourth voter.

By the difference formula in AY,
$$
 D(b)\ge D(1)-.01(1-c^2).
$$
In fact the two brackets multiplying $t,t^2$ in $[D(b)-D(1)]/(1-b^2)$ have derivatives in $d$ at least $-43/16$ and zero. The remaining lower bound at $d=1$, with the last negative term replaced by $-3t/64$, is $5t^2/64-3t/64>-.01$. Also
$$
 D(1)+L\ge e+4e^2-4e^3+t[(1.875-e)e-1/16].
$$
Both sides agree at $t=0$ and the left side is concave in $t$. At $t=1$ the difference multiplied by $16d^4$ is $e(1+e+5e^2+37e^3+46e^4+16e^5)$.

Finally $L+(16/27)(1/4-a)dc^2\chi\le.149d-.01t$ by convexity in $a$. At zero use $\chi\le1-.35t$. At $1/4$ the bracket in $L$ is bounded by $3-.73I$. Thus, including the split fifth gain, the difference so far is at least
$$
 D-\tfrac{28}{27}dc^2\chi,\qquad
 D=e+4e^2-4e^3+t[(1.875-e)e-1/16]-.149d+.01t-.01(1-c^2). \tag{1}
$$

## The rival's agreement histories

To restore the full square on unanimity let $U=K(x/2,y)$, $U_1=K(x/2,z)$, $h_1=1-dK(U_1,1)$. The restoration is at least
$$
 16dP(x/2,z)P(U_1,1)(h_1)_+^2.
$$
Indeed if $h_1>0$ the tangent comparison in AY applies. For the sign of the bracket in that comparison use the lower bound $e+3/8-(1-7/(16d^2))/2\ge3/32+9e/16>0$, by $(1+e)^{-2}\ge1-2e$.

We have $z/2+ x/8\le U_1\le9z/16$, so $U_1(1-U_1)\ge1/5$. Also
$$
 h_1\ge H=1/4-e/2-a/8+t(1/12+a/36).
$$
In AR's two improvements over $1/4-e/2-a/8$, use $dU_1(1-U_1^2)\ge(1-z^2/4)/2$ by concavity and the endpoint bounds on $U_1$. The improvements thus total at least $t[az^2(1-a^2/4)/18+(1-z^2/4)/9]$, minimized at $z=1$.

Consequently the restoration is at least
$$
 4(1+a/2)(d+.5+a/8)(1+.10t)H_+^2.
$$
This decreases with $a$ because when $H>0$ the positive logarithmic slopes sum to at most $7/12$, while $2H_a/H\le-7/12$ by $H\le1/3$. Set $a=1/4$ and take the tangent to the positive-part square at $h=.28-.40e\ge0$. Using $\sqrt{1+.10t}\ge1+.048t$ and $.00432t^2\ge.004t-.0011$ yields the lower bound
$$
 O=(6.88+4.5e)h\left[2((.21875-e/2)(1+.048t)+.094t-.0011)-h\right]. \tag{2}
$$

For the rival's fifth gain after agreement use AY's ratio $R$. Its logarithmic derivative proof with $L_0=.35$ is independent of the scale lower bound and of $d$. Thus
$$
 R\le \left(\frac{1-I(b/4+b^2/8)}{1-.35I}\right)^2
 \le [1+.77(1-b)]^2.
$$
Here $K(-U,1)\le1/2<z$ and $U\ge bz/2$ as required. Also $P\le1/2+3/(32b)\le.594+.188(1-b)$. For $c>1/2$, multiplying these bounds gives $PR(2c-1)\le.60$ by $c\le b$ and expansion in $1-b$. Thus the two fifth gains together are bounded by
$$
 B=\tfrac{28}{27}dc^2\chi+.36(2c-1)_+^2
$$
where the first term includes the allowance in (1).

## ADO's two dissent histories

For $u=K(\pm y/2,z)$, put $N=d(1-u)$, $D_*=2-tu(1+u)$. The fourth gain after this opening and third dissent is
$$
 4P(\pm y/2,z)N\frac{(cD_*-N)_+^2}{cD_*}.
$$
We use lower bounds $J_i,D_i$ on the prefactor and denominator parameter $D_*$, and an upper bound $N_i$ on $N$, with $i=1,2$ for the respective signs.
$$
\begin{aligned}
 J_1&=.75+2.5e+.375t(1-e),& D_1&=1.89-1.02t+.70te,& N_1&=.25+e+(1-c)/4+3t/32,\\
 J_2&=(1-.375t)(.5+e),& D_2&=2-.75t,& N_2&=d-.25 .
\end{aligned}
$$
For $J_1$ the exact prefactor is $(2+b)d-(2+b)^2/4+tzb(4-b^2)/8$. Use concavity in $b$ and the endpoints $1/2,1$. For $N_1$ use AY's bound and $b\ge c$. For $D_1$ we have $u\le j=.75d/(d^2+t/8)$ by setting $y=z$. The function $j(1+j)$ is convex in $d$ by differentiation. At $d=1$ it is at most $21/16-.20t$ since the decrease divided by $t$ is $(.75-j)(1.75+j)/t\ge29/144$. Thus $2-tj(1+j)\ge1.89-1.02t$ by completing the square. At $d=1.7$, $j(1+j)\le(.75/1.7)(1+.75/1.7)<.636$, which also suffices. For $i=2$ use $z/4\le u\le z/2$ and $4P(-y/2,z)\ge1-.375t$.

For either sign take the tangent at a nonnegative $\lambda$ to obtain a lower bound for the gain
$$
 G_i(\lambda)=J_i[(2\lambda-\lambda^2)cD_i-2\lambda N_i]\qquad(0\le\lambda\le1).
$$
If the bracket is negative this follows from nonnegativity.

## Three pairs of tangents

We show $D+O-B+G_1(g)+G_2(k)>0$. Choose
$$
 \begin{array}{c|cc}
 c&g&k\\ \hline
 {}[.25,.40]&.23-.32e&0\\
 {}[.40,.64]&.48-.68e&0\\
 {}[.64,1]&.72-.52e&.45-.53e
 \end{array}
$$
For fixed $e,t$ the proposed difference is concave in $c$ since $(28/27)d\chi>.01$. It is also concave in $t$. Indeed $G_1$ is concave, and the positive quadratic term from $G_2$ arises only in the last row, with coefficient at most $(9/16)(.5+e)kc<.14c$ since $(.5+e)k<.242$. The term from $-B$ has coefficient at most $-.25c^2$. Thus use only the endpoints in $c,t$.

For transparency write $f(e)$ for this difference. The table gives triples $(u,v,w)$ such that $f(e)\ge u+ve+we^2$ for $0\le e\le.7$ apart from the first entry, which uses $e\le.3$. They follow by substituting the two affine tangents and taking
$$
 u\le f(0),\quad v\le f'(0),\quad
 w\le f''(0)/2+E\min(0,f'''(0)/6+E\min(0,f^{(4)}/24))
$$
with $E=.7$ or $.3$ as indicated. These are quartics at most.

| Row | $c$ | $t=0$ | $t=1$ |
|---|---|---|---|
| 1 | $.25$ | $.069,-.934,3.59$ | $.28,.37,2.35$ |
| 1 | $.40$ | $.0686,-.826,2.536$ | $.31,.38,2.06$ |
| 2 | $.40$ | $.101,-.997,2.72$ | $.16,-.044,3$ |
| 2 | $.64$ | $.108,-.586,1.19$ | $.24,.06,2.07$ |
| 3 | $.64$ | $.269,-.686,.746$ | $.093,-.739,1.789$ |
| 3 | $1$ | $.149,.667,-1.106$ | $.032,-.192,1.094$ |

For instance the last entry follows by multiplying out to get a constant above $.0324$, slope above $-.1914$ and the remaining three coefficients above $2.2197,-1.3266,-.4023$. For the first entry the same rule at $E=.7$ gives $w=3.018$, sufficient above $.3$ by monotonicity of the quadratic there. All listed quadratics are positive by completing squares or taking their endpoints. This proves the lemma.
