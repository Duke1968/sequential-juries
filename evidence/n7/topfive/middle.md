# Swapping two informative middle voters

Use the [notation and continuation](README.md) of the five-vote theorem. Fix $x<y$, and suppose $K(x/2,y)<z<y$. Conditional on $v=x/2$ after vote one, observing $z,y$ gives a strictly larger expectation of $f$ than $y,z$.

For this comparison only, divide the abilities and magnitudes by $y$, and replace $t$ by $ty^2$. Write $v=x/(2y)$ and $z$ for the rescaled weaker ability. Then
$$
 0\le v\le1/2,\quad 1/2\le K(v,1)<z<1,\quad 0<t\le1/4.
$$
All votes in the two pairs are informative. The rescaled objective $f(yu)/y^2=u^2+g(u)$ has $0\le dg/d(u^2)\le1/4$ by the derivative bound.

Write $M(a,b)$ for the expected squared magnitude after $a,b$ and $L(a,b,r)=P(r,a)P(K(r,a),b)$. We use
$$
 M(z,1)-M(1,z)>\frac{1-z^2}{24},\qquad
 L(1,z,r)-L(z,1,r)\le\frac{1-z^2}{8z}\quad (r=\pm v). \tag{1}
$$
These are the only coefficient checks and are detailed below.

## The perturbation cost

On each path match the same first vote and the same relative second vote. Each resulting magnitude in the new order $z,1$ is larger. For a second dissent this follows from monotonicity of $K$ in both arguments. For a confirmation, increase the variable $a$ from $z$ to one in $K(K(r,a),1)$ and $K(K(r,1),a)$. The two functions finish equal. The first has derivative at most $(5/8)(512/841)$, strictly below the second's lower bound $440/1089$. Indeed
$$
 K_v(v,b)=\frac{2-tb^2+2tbv+tv^2}{D(v,b)^2},\qquad
 K_b(v,b)=\frac{2(1-tv^2)}{D(v,b)^2}.
$$
The outer first derivative uses $0\le v\le b\le1$, the inner ability derivative uses $D(r,a)\ge2-3/16$, and the outer ability derivative uses $v\le3/4$, $D\le2+1/16$.

Therefore the only possible loss in $g$ comes from changing probabilities at the **new** magnitudes. Write $u=K(v,z)$, $w=K(-v,z)$, and $S(h)=K(-h,1)$. Within each first-vote branch with sign $r=\pm v$, the old minus new weight on confirmation is bounded above by (1). The corresponding difference in $g$ between confirmation and dissent is at most $h/4$ for $h=u,w$. Indeed for $0\le d<b$,
$$
 K(d,b)^2-K(-d,b)^2\le bd .
$$
To see this, the quotient by $bd$ for $d>0$ equals $(1-A)/(1-td^2 A/2)^2$, with $A=t(b^2-d^2)/(2(1-td^2))$.

It remains to change the first-vote probabilities, using the two dissent payoffs as baselines. The new probability of the favorable first vote exceeds the old by $v(1-z)[2-t(v^2+z)]/(4z)$. Thus the total possible loss is at most
$$
 \frac14\left[\frac{1-z^2}{8z}(u+w)+
 \frac{v(1-z)}{2z}\left(S(w)^2-S(u)^2\right)\right]. \tag{2}
$$
Here
$$
 z\le u+w=\frac{z}{1-t^2v^2(z^2-v^2)/(4(1-tv^2))}\le\frac{240}{239}z,\qquad u-w\le v.
$$
Furthermore $-(S^2)'(h)\le1/2-h/3$ on $[0,3/4]$. Indeed the derivative with reversed sign is
$$
 \frac{2(1-h)[2-t(1+2h-h^2)]}{[2-th(1+h)]^3}.
$$
Using the denominator lower bound $8-12th(1+h)$ reduces the claim to
$$
 h/3+(t/2)(1-2h-4h^2+3h^3)\ge0.
$$
Check $t=0,1/4$. At $1/4$ multiply by 24 to obtain $3+2h-12h^2+9h^3>0$, whose minimum on this interval is at an endpoint by differentiation. Integration gives $S(w)^2-S(u)^2\le v(1/2-z/6)$.

Finally $z>K(v,1)\ge 1/2+2v/5$. Thus (2) divided by $(1-z^2)/4$ is at most
$$
 \frac{30}{239}+\frac{v^2(1/2-z/6)}{2z(1+z)}
 \le\frac{30}{239}+\frac{(1/2)^2(1/2-7/60)}{2(7/10)(17/10)}<\frac16.
$$
For the middle inequality lower $z$ to $1/2+2v/5$ and increase $v$ to $1/2$. Both $v/z$ and $v(1/2-z/6)/(1+z)$ increase along that line. The loss is strictly below the second-moment gain (1), proving the comparison.

## Global polynomial checks for (1)

For $r=\pm v$ put $H=2+tr(a-r)$, $s=a+r$. The contribution of this first vote to $M(a,b)$ is
$$
 \frac{sH\,[b^2 H^4+(3-2tb^2)s^2H^2-2ts^4]}
 {4a[(2H^2-ts^2)^2-t^2 b^2 s^2H^2]}.
$$
Also
$$
 ab L(a,b,r)=\frac{s(bH+s)[2H^2+ts(bH-s)]}{16H^2}.
$$
Both formulas follow by the posterior update and second moment formula. Denominators are positive by the informative conditions.

For each comparison form the difference with no cancellation using common denominators $n/d$. For each signed $r$ take $zL(1,z,r)-zL(z,1,r)$ and check positivity of $[(1-z^2)d-8n]/[t(1-z)]$. For the moment compare $M(z,1)-M(1,z)$, first differencing separately at each sign, then adding the fractions. Check $[24n-(1-z^2)d]/(1-z)$. These divisions are exact in the polynomial ring.

The [integer verifier](coefficients.py) checks all three on the whole box $[0,1/2]\times[1/2,1]\times[0,1/4]$. On each axis with degree $n$ and bounds $[a/d,(a+1)/d]$ substitute $x=(a+(a+1)w)/(d(1+w))$ and multiply by $d^n(1+w)^n$. Thus every power $x^k$ becomes $d^{n-k}(a+(a+1)w)^k(1+w)^{n-k}$. The multidegrees in $(v,z,t)$ are $(11,3,4)$ twice and $(32,15,17)$ once. All $240+240+9504$ coefficients are strictly positive, including the corner coefficients covering upper endpoints by the leading terms. No subdivision or numerical rounding is involved.
