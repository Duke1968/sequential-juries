# A maximizing fourth ability exceeds the split threshold

**Theorem.** Let $(x,y,z,b)$ maximize expected posterior-favorite correctness after four observations with $0<x<y<z<1$. Write
$$
 K(v,h)=\frac{h+v}{2+v(h-v)},\quad
 r=K(-x/2,y),\quad q=K(x/2,y),\quad H=K(r,z),\quad U=K(q,z).
$$
Then
$$
 b>\max(11z/16,H+5z/64).
$$
Consequently $b=H$ cannot occur for a maximizing tuple. The [local exchange](nonunanimous.md) at this threshold applies independently of optimality.

**Proof.** The [insertion lemma](../weak_search/insertion.md) excludes $b\le K(-r,z)$. On the remaining closed band
$$
 K(-r,z)\le b\le\max(11z/16,H+5z/64)
$$
the [integer certificate](separation.cpp) gives strictly greater correctness for increasing order, even allowing $x=y$ or $y=z$.

Normalize by $z$, using variables $(X,Y,t,B)=(x/z,y/z,z^2,b/z)$ and replacing $K$ by $K_t(v,h)=(h+v)/(2+tv(h-v))$. Since $r\le y/2$, start with $0\le X\le Y\le1$, $0\le t\le1$, $1/4\le B\le53/64$. On every box use
$$
 R=K_{t_{\rm hi}}(-X_{\rm lo}/2,Y_{\rm hi})\ge r/z.
$$
The band permits intersecting the $B$ range with
$$
 [K_{t_{\rm lo}}(-R,1),\ \max(11/16,K_{t_{\rm lo}}(R,1)+5/64)].
$$
For the disputed order take upper ability endpoints and low $t$. For the rival sort the lower ability endpoints and use high $t$. The [convex observation bounds](../early_two/README.md) justify both. Compare strictly, rounding outwards with denominator $2^{26}$. Otherwise bisect the longest side weighted by $(5,7,1,4)$, retaining both endpoints. Run `sh n7/weak_threshold/separation.sh` to reproduce 9,904,324 visits, 4,952,162 strict leaves and depth 43. Unresolved limits abort.

**Corollary.** If $b\le U$ then $x>5z/16$ and $y>z/2$. Indeed $11z/16<U\le(z+3y/4)/2$. Also $q-r\le x/2$ since $K_v(v,y)\le1/2$ on $|v|\le y/2$. Adding the two fractions gives $q+r=y(1+x^2qr/4)$, so
$$
 q^2+qr+r^2=y^2+qr[y^2(x^2/2+x^4qr/16)-1]\le z^2.
$$
This gives $U-H\le(q-r)/2$ by clearing denominators, with slack proportional to
$2(z^2-q^2-qr-r^2)+qr(z-q)(z-r)\ge0$.
Hence $5z/64<b-H\le x/4$.
