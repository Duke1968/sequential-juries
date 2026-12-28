# Rotation with an active fourth voter at unrestricted scale

**Theorem.** For $0<x\le h<1$, $h\ge K(x/2,1)$, $0<w\le z\le1$ and $0<t<1$, we have
$$
 V(x,h,1,z,w)>V(x,1,h,z,w).
$$
The split estimate proves this for $z\le K(K(-x/2,1),h)$. Use [the large fourth ability notation](large.md) and the [unrestricted lower quadratic](general.md), with $z\ge o$. Write $A_1,S_1,R,\theta,\eta,w_A,w_S$ as in [the two moment inequalities](moments.md). Set
$$
\begin{aligned}
 D_1&=\frac{A_1+S_1-(A_1+S_1)_0}{2t},\\
 E&=\frac{A_1\theta}{2A}+\frac{S_1\eta}{2S},\\
 W_*&=\frac{w_A\beta^2}{A^0 A}
 +w_S\left[\frac{3\nu^2}{4SS^0}+\frac{1-\mu^2/S^2}{4}\right].
\end{aligned}
$$
## The constant term

We use the estimate
$$
 D_1+E-W_*\ge 2h^3(1+t)/5-(11-8t)hp^2/10 .\tag{1}
$$
Write $J_*$ for the polynomial $J$ at the end of the [moment argument](moments.md). There $q=tp$ gives $D_1\ge pJ_*/2$. Set $F=E-W_*$ and write $\operatorname{rem} F=F-F(0)-tF'(0)-t^2F''(0)/2$ at fixed $p,h$. The [three Taylor inequalities](taylor.md) give (1) provided
$$
 \operatorname{rem} F\ge -t^3[.002+.003(2p/h)^2].\tag{2}
$$

For $j=\pm p$, put $v=(b+j)/(2+tj(b-j))$ and
$$
 \Gamma_j=\frac{(b+j)^2(c-v)^3(c+v)}{2-tv(c+v)},\qquad
 [f]=\frac{f(h,1)-f(1,h)}{1-h}.
$$
Then
$$
 F=\frac12[\Gamma_p]+\frac38[\Gamma_{-p}]
 +\frac14\left[\frac{m\mu^2\eta}{2S}-w_S(1-\mu^2/S^2)\right].
$$
Indeed $A_1=L_p$, $S_1=3L_{-p}/4+m\mu^2/4$ in the moment notation. Multiplying the two divided differences by the corresponding new $\theta/(2A)$ or $\eta/(2S)$ and correcting the old factors gives this identity. The [agreement Taylor remainder](positive-tail.md) for the first term is nonnegative. The [last term](../active/remainder.md) costs at most $t^3[.00065+.00138(2p/h)^2]$. Thus (2) follows if
$$
 \operatorname{rem}[\Gamma_{-p}]
 \ge -t^3[.0036+.0043(2p/h)^2].\tag{3}
$$

This is [the split Taylor remainder](negative-tail.md). Indeed $.00065+3(.0036)/8=.002$ and $.00138+3(.0043)/8=.0029925\le.003$.

## Combining the bounds

Let $\Phi$ be the [final quadratic](final.md) and define
$$
 H'=(H-H_0)/t+(9h+41p)/8-6tp^2,\quad
 L'=(L_*-L_{*0})/t-3hp/2+h/8 .
$$
Both are nonnegative by [the unrestricted reduction](general.md). Therefore
$$
 \frac{Hz^2+L_*z+C_*-\Phi}{t}
 \ge H'o^2+\frac34 L'o+\frac{C_*-C_0}t-\frac25th^3.
$$
The factor $3o/4$ cancels the term containing $T-T_0$. In detail, by $D=2G-2tp\lambda-tm\eta$ and $2G o_0-T_0=g(2+g)/2$,
$$
\begin{aligned}
 \frac{C_*-C_0}t={}&D_1+E-W_*+
 o^2[w_A+3w_S/4-3m\eta/4-3p\lambda/2]\\
 &+\frac{3}{4t}[2G(o-o_0)^2+g(2+g)(o-o_0)-2(T-T_0)o].
\end{aligned}
$$
Use $(H-H_0)/t=5p\lambda/2-n\theta+m\eta/4$ and
$$
 (L_*-L_{*0})/t
 =2(B-B_0+T-T_0)/t-(X-X_0)/(4t)-Y/16-2O_-/(3t).
$$
After adding, the resulting lower bound is
$$
\begin{aligned}
 &D_1+E-W_*-\tfrac25th^3+
 \frac{3}{4t}[2G(o-o_0)^2+g(2+g)(o-o_0)]\\
 &+o^2[(9h+41p)/8+p\lambda-R-6tp^2]\\
 &+\frac34o\left[2(B-B_0)/t-(X-X_0)/(4t)-Y/16-2O_-/(3t)-3hp/2+h/8\right].
\end{aligned}
$$
Now $R\le R_0-4htp^2$ by [the moment inequalities](moments.md). The bounds of [the unrestricted reduction](general.md) give
$$
 \frac{X-X_0}{4t}\le3ph(1-p^2)/8-4pGI/81,\qquad
 Y\le3h(1-p^2)/2,\qquad 2O_-/(3t)\le8p^2/27.
$$
Use the extra term in that reduction's baseline estimate together with $I=(1+p)[2h-1-p+tph(1-p)]\ge0$. Then
$$
 \frac{B-B_0}t+\frac{2pGI}{81}
 \ge B_1+\frac{3hGtp^2(1-h^2)}{16}+\frac{2pGI}{81}
 \ge B_1+\frac{t^2p^4hG}{16}.
$$
Indeed for $h\le.95$ use $3(1-h^2)\ge1/4\ge tp^2$. For $h\ge.95$ use $I\ge2h-1-p\ge.4>81hp^3/32$.
In the last bound the coefficient of $t^2p^4$ is $3(1-p^2)/16+3hG/8$. Decreasing $t^2$ to $2t-1$ gives the local $B$ of [the scalar remainder](residual.md). Drop $2G(o-o_0)^2$ and use $(o-o_0)/t\ge k_0$ from that lemma. With (1), the remaining expression is bounded below by the lemma's $C+Lo+Do^2>0$ in its local notation. Thus (1) implies the desired rotation by positivity of $\Phi$.
