# Promoting a high fifth voter

Normalize to $(x,y,z,1,c,d,e)$ and $t=M^2$. Suppose
$$
 1/2<x<y<z<c<1,\quad 1/2<d<z,\quad 0<e<\min(x,d).
$$
**The incumbent is strictly suboptimal.** These are $2346510$ if $d<x$, and $1246530,1346520$ if $x<d$.

## Third–fifth secant

Apply the [secant identities](../v3promote/method.md#exchanging-z-and-c) and [code](../v3promote/secant.hpp) to $4(\rho_{\rm swap}-\rho_{\rm old})/[M(c-z)]$ with common ratio $r=e/d$. Both thirds are active. A copied fifth prevents later gain since $d,e\le z<c$.

The earlier terminal proof uses $L=td^2\le1/4$. Its signs persist for $L\le1$. With $u\in[0,1]$, $i=\pm1$, $D=2+iLu(1-iu)$ and $k=(1+iu)/D$,
$$
 A=(2+L(1-3u^2))/4\ge(1-L)/2,\qquad
 D[1-kL(1-2iu)]=2-L(1-2iu-u^2)\ge2-2L.
$$
Thus $B=(1+iu)[1-kL(1-2iu)]/2\ge0$. Real inputs have $D>0$. Monotone endpoint bounds with clipping suffice. The convex terminal estimates follow unchanged.

For $d<x$, [verify.cpp](verify.cpp) uses $(x,y,z,c,d,t)$ with weights $(3,5,9,9,4,3)$. From depth five test the whole ratio interval. From depth 15 try three equal pieces and from depth 25 eight. Every piece must pass. This proves the fixed swap on this class.

## When $x<d$

[combined.cpp](combined.cpp) uses $(x,y,z,t,c,d,e)$ with weights $(4,5,9,3,9,4,2)$. From depth six try the secant with the interval ratio capped at one. From depth seven test four strongest-fourth candidates on midpoint ranks, the third–fifth swap, the first–sixth swap and the placement of $(y,d,x)$ in slots $(1,2,6)$.

Choose the largest [center lower bound](../q1four/value.hpp), then keep that permutation fixed. With $F=4(\rho_{\rm rival}-\rho_{\rm old})/M$ accept if
$$
 F_L(p)+\sum_j\inf(\partial_jF([b])([b_j]-p_j))>0.
$$
The [gradient](../q1four/verify.cpp) returns to original coordinates with $t$ at index 3. The second is active on the enlarged box. The recursion covers a copying third in the rival, includes the seventh and encloses one-sided derivatives across switches. Continuity permits integration along the segment. Split on the largest adverse term if available.

## Replay

Start high abilities in $[1/2,1]$, $e,t$ in $[0,1]$. Intersect with rank inequalities. Bisect a longest weighted side unless the gradient supplies a cut. Include both sides of each cut, round outwards at $2^{-26}$, trap overflow and abort on unresolved boxes.

| Mode | Panels | Visits | Maximum depth |
|---|---:|---:|---:|
| low | 10 | 26,491,372 | 38 |
| high | 8 | 33,027,888 | 42 |

Run `sh n7/pushfive7/run.sh`. Append `low i j` for $z,d$ eighths $4\le j\le i\le7$, or `high i m` for the $z$ eighth and $e$ half $m=0,1$. Centered comparisons closed 6,173,606 leaves. The separate `diagnostics` mode checks 420 exact likelihood comparisons, 1,260 secant bounds, 840 values and 420 gradient enclosures.
