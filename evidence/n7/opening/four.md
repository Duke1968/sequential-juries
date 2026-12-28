# Sorting the first two in a four-vote Bayesian observation

Use [the posterior operator](README.md). Without early stopping, observe four voters, then choose the posterior favorite. For $0<x<1$, $0<Y,z,w<1$,
$$
 B(xY,Y,z,w)>B(Y,xY,z,w).
$$
The posterior calculation is independent of the majority tally until the fourth observation.

## 1. A two-vote derivative bound

Set $L(v)=T_w f_0(v)$, $G(u)=T_z L(u)$, and
$$
 R(u)=\begin{cases}r(u,z),&u<z,\\u,&u\ge z,\end{cases}
 \qquad H(u)=\max(w,R(u)).
$$
Then $H$ is nondecreasing. On smooth positive pieces,
$$
 \frac{1}{4H(u)}\le\frac{G'(u)}u\le\frac{1}{2H(u)}. \tag{1}
$$
For $u\ge z$ this follows from $L'(u)=\min(u/w,1)/2$. For $u<z$ use $P,Q,r,s$ from the posterior operator with $h=z$. Put $\alpha=(L(r)-L(s))/(r-s)$. Differentiating $Pr+Qs=(z^2+u^2)/(2z)$ gives
$$
 G'=\frac{u\alpha}{z}+Pr'[L'(r)-\alpha]+Q(-s')[\alpha-L'(s)].
$$
The last two terms are nonnegative by convexity. On $[s,r]$, $L'(v)\ge v/(2H)$, so $\alpha\ge(r+s)/(4H)\ge z/(4H)$ by
$$
 r+s-z=\frac{zu^2(z^2-u^2)}{[2+u(z-u)][2-u(z+u)]}.
$$

For the upper bound suppose $w\ge r$. Then $4wG=w^2+Pr^2+Qs^2$. With $v=u^2$, $A=z^2-v$, $C=1-v$, the posterior variance is
$$
 Pr^2+Qs^2-u^2=\frac{AC^2}{4C-vA}.
$$
It decreases in $v$ because the reciprocal has derivative
$$
 \frac{4(A+C)}{A^2 C^2}-\frac{1+v}{C^3}>0
$$
by $0<A\le C$. This gives $G'\le u/(2w)$.

Suppose $w<r$. Then
$$
 G=\frac{z^2+u^2}{4z}+Q g(w,s),\qquad
 4zQ(-s')=(z-u)\frac{2-z^2-2zu+u^2}{2-u(z+u)}\le z-u .
$$
Using $Q'\le0$, $r\le(z+u)/2$ and $s\ge(z-u)/2$ gives
$$
 G'\le\frac{u}{2z}+\frac{z-u}{8z}(1-s/r)
 \le\frac{u}{2z}+\frac{u(z-u)}{4z(z+u)}
 \le\frac{u}{z+u}\le\frac{u}{2r}.
$$
This proves (1).

## 2. Opening weights

For $x\le1/2$ the descending pair leaves deterministic magnitude $Y/2$, whereas the ascending pair has mean magnitude $Y/2+x^2Y/8$. The conclusion follows from the strict increase and convexity of $G$.

Take $x>1/2$. Measure magnitudes after the ascending opening in units of $Y$, writing $U,m$ for agreement and disagreement and $P$ for the agreement mass. Use $v,d,P_d$ for the descending opening. Write
$$
 t=Y^2,\quad E=8-t(1+x^2),\quad F=8-tx(2+x),\quad D=8-t(2x+1).
$$
Substitution gives
$$
 U=\frac{2(2+x)}{8+tx(2-x)},\quad v=\frac{2(2x+1)}{8+t(2x-1)},
 \quad m=\frac{2(2-x)}F,\quad d=\frac{2(2x-1)}D,
$$
$$
 \delta=P_d-P=\frac{(1-x^2)E}{32x},\quad
 a=\frac{P_d v-PU}{\delta}=\frac{2(x^2+x+1)}{(1+x)E},\quad
 R_0=\frac{1-P_d}{\delta}=\frac{(2x-1)D}{(1-x^2)E}.
$$
In particular $0<a\le1/2$, $\delta>0$. Since $P_dv=PU+\delta a$, Jensen on the agreeing part gives
$$
 \frac{B(xY,Y,z,w)-B(Y,xY,z,w)}{\delta}
 \ge G(Ym)-G(Ya)+R_0[G(Ym)-G(Yd)].
$$
Here $m>d$ by the difference below. If $m\ge a$ we are done. Otherwise (1) and monotonicity of $H$ bound this expression from below by
$$
 \frac{Y^2}{8H(Ym)}[R_0(m^2-d^2)-2(a^2-m^2)] .
$$

## 3. The scalar inequality

Assume $a>m$. Put $J=(a-m)(1+x)EF/2$. Direct algebra gives
$$
 0<J=(8-5t)(2x^2-1)+t(1-x)(2x^3+4x^2-4x-3)
 \le(8-5t)(2x^2-1)
$$
since $x\le1$. Moreover,
$$
 m-d=\frac{2(1-x)[24-t(2x^2+7x+2)]}{FD},
 \quad m+d=\frac{2(1+x)}F+\frac{2t(2x-1)(1-x^2)}{FD}.
$$
Consequently
$$
 \frac{R_0(m^2-d^2)}{m(a-m)}\ge
 \frac{(1+x)(2x-1)(24-11t)}{(2-x)J}
 \ge \frac{2(24-11t)}{8-5t}\ge6,
$$
where $(1+x)(2x-1)-2(2-x)(2x^2-1)=(1-x)(3+2x-4x^2)\ge0$.
Meanwhile $a=2[x+1/(1+x)]/E$ increases with $x$, and $m$ decreases by posterior monotonicity. Thus
$$
 a/m\le 1+\frac{8-5t}{2(8-2t)}\le3/2.
$$
It follows that $2(a^2-m^2)\le5m(a-m)<R_0(m^2-d^2)$. This proves strict improvement.
