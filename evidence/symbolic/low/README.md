# A weak third voter followed by a stronger fourth voter

Write $V=(\rho-1/2)/c$, $t=c^2$ and use normalized abilities. Consider $(x,1,h,z,w)$ with $z>w$ and suppose the second-largest ability exceeds $1/2$. The only case studied here is
$$
 u<h<1/2,\qquad h<z,\qquad
 D=2[8-tx(2+x)],\qquad N=4(2-x),\qquad u=N/D.
$$
Here $u$ is the posterior magnitude after the two opening votes disagree. Put $b=\max(h,w)$, $\ell=\min(h,w)$, $a=\min(x,z)$ and $y=\max(x,z)$. We prove that
$$
 V(a,y,1,b,\ell)>V(x,1,h,z,w).
$$
The argument has four fixed coefficient tests. It uses neither derivative enclosures nor a search over subdivisions.

## A convex upper bound

Agreement after two votes leaves magnitude at least $1/2$, so $h$ copies and settles the verdict. Disagreement has probability $P=(2-x)D/64$. After that split, the third vote leaves a one-vote majority aligned with the new bias. At magnitude $v$ its continuation value is at most
$$
 W(v)=\frac v2+\frac{(z-v)_+^2}{4z}
       +\frac{(z-v)_+(2b-z+v)_+^2}{32zb}.
$$
Indeed in the last-vote gain replace $w[2-tv(z+v)]$ by $2b$. This increases the correction since $(d-r)_+^2/d$ increases weakly in $d>0$ for $r\ge0$.

The even extension of $W$ is convex. For $0\le v\le z$, put $d=z-v$. The excess over $v/2$ is $d^2/(4z)$ if $d\ge2b$, and $d(d+2b)^2/(32zb)$ otherwise. The two convex functions have equal derivatives at the join. At $v=z$ the slope jumps up by $b/(8z)$. At zero the right slope is zero if $2b\le z$ and $(2b-z)(3z-2b)/(32zb)\ge0$ otherwise.

Increase $h$ to $H=\min(b,1/2)$. This can only increase the expectation of this upper bound. The two possible signed posteriors have mean $u$, and both magnitudes increase with ability since their derivatives are $2(1-tu^2)/D_\pm^2$. The chord on the larger support majorizes the convex function on the smaller one. Next retain $u,H$ but set the scale parameter of this one transition to zero. The two **magnitudes** now bracket their former values, since $v_+\le(H+u)/2$ and $v_-\ge(H-u)/2$. Their mean $(H^2+u^2)/(2H)$ is unchanged. The same chord argument applies to the magnitudes.

Write $v_\pm=(H\pm u)/2$. Both are at most $z$. Dropping the positive-part restriction from the square in the last correction only raises it. Hence
$$
 V_{\rm old}\le \frac14+\frac{x^2}{16}+
 P\left[\frac{(H-u)^2}{4H}+
 \sum_{\pm}\frac{v_\pm}{H}\frac{(z-v_\pm)[8b(z-v_\pm)+(2b-z+v_\pm)^2]}{32zb}\right].
$$

## A tangent lower bound

In the new order the strongest voter sees agreement with probability $(2y+a)L/(32y)$ at magnitude $F/L$, where
$$
 L=8+ta(2y-a),\quad M=8-ta(2y+a),\quad
 F=2(2y+a),\quad J=2L^2-tF(L+F).
$$
Retain only the fourth-vote gain after a dissent on this history. Its conditional dissent probability is $(L-F)J/(4L^3)$ and its new magnitude is $k=L(L-F)/J$. The supporting line $(b-k)_+^2/(4b)\ge(3b-4k)/16$ follows from the square $(b-2k)^2$ on the active piece and nonpositivity of the line on the other. The second moment formula gives
$$
 V_{\rm new}\ge\frac14+\frac{x^2}{16}
 +\frac{C}{16LM}+\frac{E}{2048yL^2},
$$
$$
 C=(a^2-x^2)LM+(4y^2-a^2)(4-ta^2)^2,\qquad
 E=(2y+a)(L-F)[3bJ-4L(L-F)] .
$$

## Four coefficient tests

Put $g=2H$, $r=HD$, $r_\pm=r\pm N$, $d_\pm=2Dz-r_\pm$. Define
$$
 T=128zbD^2(r-N)^2+
 \sum_\pm r_\pm d_\pm[16bD d_\pm+(4bD-d_\pm)^2].
$$
The term after $x^2/16$ in the old bound is $(2-x)T/(16384gzbD^3)$. Clearing positive factors, it suffices to prove
$$
 8gzbD^3(128yLC+ME)-(2-x)TyL^2M>0 .
$$

Let $t$ and $\alpha,\beta,\gamma$ vary independently over the unit cube. The four substitutions are given below in evaluation order. In $u$ use the displayed $x,t$. Since $h<z$, $y>1/2$.

| Conditions | First | Second | Third |
|---|---|---|---|
| $b\le1/2,\ x\le z$ | $z=(1+\alpha)/2$ | $x=z\beta$ | $b=u+(1/2-u)\gamma$ |
| $b\le1/2,\ x\ge z$ | $x=(1+\alpha)/2$ | $b=u+(1/2-u)\gamma$ | $z=b+(x-b)\beta$ |
| $b\ge1/2,\ x\le z$ | $z=(1+\alpha)/2$ | $x=z\beta$ | $b=1/2+(z-1/2)\gamma$ |
| $b\ge1/2,\ x\ge z$ | $x=(1+\alpha)/2$ | $z=1/2+(x-1/2)\beta$ | $b=1/2+(z-1/2)\gamma$ |

After each rational substitution clear the denominator to the polynomial's degree in the substituted variable. Then transform each free parameter by $v=s/(1+s)$ and multiply by $(1+s)^{\deg_v}$. All 203,004 coefficients are strictly positive. The homogeneous expansion, including both endpoints of every coordinate, gives strict positivity. The [checker](verify.py) performs only integer polynomial operations. A separate [derivation](identities.py) checks 38 identities and equates the four polynomials to the cleared differences obtained from the voting formulas.
