# Direct ADO comparison for 02431 with small outside voters

Suppose $0<x\le w\le y\le z\le1$, $z\ge59/100$, $y\ge z/2$. Then ADO strictly improves on $(x,y,1,z,w)$ whenever
$$
x+w\le12(2z-y)/25,\quad\text{or}\quad
 y\le24z/37\ \text{ and }\ 10x+16y\le13z .
$$

Use $a=x/z,\ b=y/z,\ c=w/z,\ d=1/z,\ T=tz^2$. Write
$$
 s=12(2-b)/25,\quad
 c\le24/37,\quad d\le17/10 .
$$
Work in units $z^2/64$ as in the [baseline comparison](../bitonic/small.md). ADO's first two abilities are $y,z$. Its baseline advantage is at least
$$
 4-(1+T-T^2/4)b^2-3a^2 .
$$

## Suffix bounds

In both cases $a\le c\le\min(b,s)$ since $b\le s$ for $b\le24/37$. After a split opening the total extra gain is bounded by
$$
 G=4-(b-a/2)^2+\kappa,\qquad \kappa=64c^2/27<1.
$$
In fact the fifth vote adds at most $\kappa d$. For $d\le4/3$ the fourth vote adds at most $4-(b-a/2)^2-(d-1)$ by the baseline comparison. Otherwise it adds at most $64/27$, and $b^2+7\kappa/10<44/27$ by $c\le s$ and convexity in $b$ after setting $c=s$.

After agreement the fourth gain is bounded by
$$
 A=64/27-(16T/9-T^2/3)b^2<G .
$$
For the fifth gain put $k=K(-U,1)$, $n=k/z$, $\alpha=1-tU(1+U)/2$ and $\beta=1+Tn(1-n)/2$. The probability of third-vote dissent is $k\alpha^2$. Write $l=(1+n)/(2c\beta)$. The conditional fifth gain weighted by third-vote dissent is
$$
 16c^2 n\alpha^2\beta^2 l(1-l)_+^2 .
$$
Here $\alpha\beta\le1$ since $U\ge y/2\ge z/4\ge z^2/4$, and $cl\ge1/(2-n)$ by $T\le1$. This gain is therefore at most
$$
 16c(2cl-1)(1-l)_+^2\le16(2c-1)_+^3/(27c).
$$
The maximum on the active piece occurs at $1-l=(2c-1)/(3c)$. The opening agreement probability is at most $27/32$ by $x\le y$ and $tx(2y-x)\le1$. Thus the unconditional fifth gain on this opening is at most $(2c-1)_+^3$ by $c>1/2$ whenever it is positive.

## Endpoint comparison

Put $p=a/b$, $P=(2+p)/4$, $Q=1-P$. Since $P$ is a lower bound on the true agreement probability and $A<G$, the remaining margin is at least
$$
 \frac{44P}{27}-b^2-3a^2+Q[(b-a/2)^2-64c^2/27]-(2c-1)_+^3
 +b^2\left[\frac{4p-1}9 T+\frac{1-p}{12}T^2\right].
$$
Substitute $c=\min(b,s-a)$ in the first case and $c=b$ in the second. At fixed $T,b$ the expression is concave in $a$ on each piece. The term $Q(b-a/2)^2$ has second derivative $3(1-p/2)/4$, while $Qc^2$ and $(2c-1)_+^3$ are convex. Check $a=0,s/2$ and $s-b$ when nonnegative in the first case, and $a=0,(13-16b)/10$ in the second. The scale bracket is at least $-(1-4p)_+/27$ by completing the square.

* At $a=0$ one obtains
$$
 22/27-(1/2+1/27)b^2-32c^2/27-(2c-1)_+^3 .
$$
On the two pieces of $c=\min(b,s)$ this is concave. It exceeds $.38,.06,.004$ at $b=1/2,24/37,1$ respectively.
* For $a=s-b$ and $1/2\le b\le24/37$, use $c=b$ and the scale bracket bound $-1/27$. The lower bound is
$$
 \frac{-47496019b^3+46668264b^2-13173328b+2266752}{6750000b}
 -(2b-1)^3.
$$
This is concave since $47496019b^3>2266752$ and exceeds $.41,.06$ at the endpoints.
* For $a=c=s/2$ we have $p\ge6/25$, so the scale bracket is at least $-1/675$. Substitution yields the lower bound
$$
 \frac{4(26808-26237b+59256b^2-57826b^3)}{421875b}>0.
$$
* At $a=(13-16b)/10,\ c=b$, the bracket is nonnegative. Substitution leaves
$$
 \frac{-3456000b^4+1772352b^3+1767472b^2-1195036b+169481}{432000b}.
$$
This is concave since $10368000b^4>1772352b^3+169481$ for $b\ge1/2$, and exceeds $.03$ at $1/2$ and $24/37$.

This proves strict dominance.
