# Exchange at positions two and three

Set $v=x/2$, $X=v^2$, $\delta=1-z$ and $D(r,h)=2+tr(h-r)$. On an active vote let
$$
 K(r,h)=\frac{h+r}{D(r,h)},\quad P(r,h)=\frac{(h+r)D(r,h)}{4h}.
$$
Here $r$ has the sign of the vote relative to the previous favorite. All differences below are new minus old, divided by $\delta$.

## Aggregate gain before the common suffix

With $D_h=(2-tX)^2-t^2h^2 X$ the conditional second moment after an active vote is
$$
 M_h=X+(h^2-X)(1-tX)^2/D_h.
$$
The conditional first moment is $(h^2+X)/(2h)$. Therefore through three votes the difference of mean magnitudes is
$$
 \frac{1-M_1/z-(1+z)L}{2},\qquad
 L=\frac{M_1-M_z}{1-z^2}=\frac{4(1-tX)^3}{D_1 D_z}.
$$
For a lower bound take $t$ minimal in both terms, $X$ maximal in $M_1$ and minimal in $L$. Indeed $M_1$ increases with $X$ by the [active derivative](../moment/README.md) after scaling, and decreases with $t$ since $2-tX-th^2\ge0$. For $y=tX$, $B=th^2$, the logarithmic derivatives of $L$ have the required signs because
$$
 3D_h-4(1-y)(2-y+B)=4-y^2-B(4-y)\ge0,
$$
$$
 3D_h-2(1-y)(4-2y+B)=4-y^2-B(2+y)\ge0.
$$
The sum $M_1/z+(1+z)L$ with these substitutions is convex in $z$ by the geometric series for $1/D_z$. Test both endpoints.

When $w\ge5/8$, instead include the *unclipped* fourth vote in the aggregate. The difference is $F/(2w)$, where the [moment lemma](../seven_moment/README.md) supplies a positive lower bound for $F$. Subtract the difference of the clipping terms $(r-w)_+^2/(2w)$ path by path for the two input magnitudes $r$. No majority can stop the tally through three.

## Initializing the path differences

Let $i,j=\pm1$ refer to votes two and three. Write $u=K(iv,1)$, $r=K(iv,z)$, $a=P(iv,1)$, $b=P(iv,z)$. Direct subtraction gives
$$
 \dot u=(r-u)/\delta=\frac{-2(1-tX)}{D(iv,z)D(iv,1)},\quad
 \dot a=(b-a)/\delta=\tfrac{iv}4((2-tX)/z-t).
$$
Write $g=K(ju,z)$, $h=K(jr,1)$, $A=P(ju,z)$, $B=P(jr,1)$, and use bars for endpoint means. Put $Z=j(u+r)/2$, $H=(z+1)/2$, $G=(g+h)/2$, $f(q)=q(2-tq^2)$. The product difference identity applied to $KD$ and to $4P$ gives
$$
 \frac{h-g}{\delta}=\frac{1-tGZ+j(1-tG(H-2Z))\dot u}{(D(ju,z)+D(jr,1))/2},
$$
$$
 \dot A=\frac{B-A}{\delta}=\frac j4\left[
 \left(tH+\frac{H(2-t(u^2+ur+r^2))}{z}\right)\dot u+
 t\frac{u+r}2-\frac{f(u)+f(r)}{2z}\right].
$$
The mass difference is $a\dot A+B\dot a=b\dot A+A\dot a$. The mass-to-magnitude ratios are $aD(ju,z)^2/(4z)$ and $bD(jr,1)^2/4$ by cancellation. The signed margin toward the favorite is $1$ on an opening split, otherwise $3$ for confirmation and $-1$ for dissent. Apply the [common suffix recursion](../seven_first/paths.md) from vote four with these values. It includes the fourth gain exactly once, with the clipping convention above, and stops at majority.
