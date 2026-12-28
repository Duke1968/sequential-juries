# Independent audit of the third–sixth exchange

**Finding.** The checkers cover the stated strict inversion $z<d<c$ when $x<y$ and $z\ge K(x/2,y)$. No gap found. This review checked the equations and clipping logic, reran the exact tests and did not repeat the full interval traversals.

* **Coverage.** The largest input after two votes is $K(x/2,y)\le3/4$. The small chart uses $y\le2z$ and the [separated exclusion](../single/README.md) for $\max(y,c)\le8/13$. Its three rivals match the code. The large charts overlap at all cuts and permit $u=z$.
* **Weights.** Subtracting the posterior second moments after $z,d$ gives $4(1-tu^2)^3(d+z)/(DF)$ per unit gap through the strongest, in doubled magnitude. Agreement has probability above $1/2$, so conditional lower bounds $1/24,-1/24$ yield a strict improvement. The likelihood tests use ordinary magnitude and the equivalent threshold $1/48$.
* **Clipping.** Put $A=(1-a/d)_+$, $B=(1-b/z)_+$, $k=1+(b-a)/(d-z)$. Differentiating the gain along the segment gives $r^2-2kr$ with $r$ between $A,B$. The alternative bound uses
$$
 \frac{zB^2-dA^2}{d-z}=(A+B)\frac{zB-dA}{d-z}+AB
 \ge(A+B)\min(0,-k)+AB.
$$
The inequality follows from monotonicity and unit Lipschitz continuity of positive part. Both estimates passed 9,295 exact grid cases. Skipping a branch with zero old continuation is safe because the new continuation is nonnegative.
