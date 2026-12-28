# Copying on agreement

Since $1/2<z\le U\le(y+x/2)/2$, one has $y>3/4$ and $z\le5/8$. Use $(\rho-1/2)/M$ and subtract the value through $(x,y,1)$. Write $H_h(B)$ for the [second moment](../moment/README.md) after ability $h$ from squared magnitude $B$.

**Incumbent.** Agreement gives no excess through four. On a split with magnitude $f$, the conditional excess is
$$
 [H_z(f^2)-f^2]/4\le (z^2-f^2)_+/16.
$$

**Rival.** Put $X=x^2/4$. Since $H_z(X)-X=(z^2-X)(1-tX)/(4-ktX)$ with $k=t(z^2-X)/(1-tX)$, the excess through four is at least
$$
 H'_y(0)[H_z(X)-X]/4
 \ \ge\ (3-ty^2+t^2y^4/4)(z^2-X)(1-tX)/64.
$$
Indeed $H_y$ is convex with derivative at least $H'_y(0)$. Apply the supporting line at $X$ to both intermediate squared magnitudes.

Add the [live suffix gains](../q4xy/bounds.md) through seven for the incumbent and through six for the rival. Raise $e$ to $d$ in the incumbent upper bound. Neither comparison requires $c\ge d$.

The [verifier](copy.cpp) takes $(x,y,z,c,d,t)$ in
$$
[0,1/2]\times[3/4,1]\times[1/2,5/8]\times[0,1/2]^2\times[0,1]
$$
with $z\le U$. Accept only strict separation. Otherwise bisect a longest side weighted by $(4,5,5,3,3,1)$.
