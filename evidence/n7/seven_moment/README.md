# Uniform lower bound for the third-vote moment exchange

Use normalized abilities and posterior magnitudes, with $t=M^2$. Let $F$ be the difference of second moments after $(x,z,1)$ and $(x,1,z)$, divided by $1-z$. For $x,t\in[0,1]$, set $v=x/2$ and $K=(1+v)/(2+tv(1-v))$. Take $K\le z\le1$, using the continuous limit at $z=1$. This includes the proposed strip $z\ge K+1/16$.

Write $X=x^2,\ Z=z^2$ and
$$
 A=16+16Z+40X,\qquad B=-1+22Z+14X+11XZ,
 \qquad L=\frac{1+z}{1024}(64-At+Bt^2).
$$
Then
$$
 0\le F-L\le \frac{1+z}{1024}\min\{10t^2,2t,5/3\}
 \le\frac{5}{1536}<0.003256 .
$$

On $z\ge K+1/16$ the [uniform corollary](uniform.md) gives $F\ge5744347/113246208>1/20$.

The [proof](proof.md) uses exact Bernstein coefficients on a single box. Run `python3 -B n7/seven_moment/verify_moment.py` with the standard library. The [interval helper](moment.hpp) gives a lower bound within two fixed-point units of the minimum of $L$ on the input box. See [details](interval.md).

**Extension.** For $1/2\le z<K$, subtract
$$
 C=\frac{(1+v)(2+tv(1-v))}{4(1-z)}
 \frac{(K^2-z^2)(1-tK^2)^2}{(2-tK^2)^2-t^2K^2z^2}
$$
from $L$. This replaces only the second-ordering confirmation branch by copying, using $K^2-H_z(K^2)$ from the proof. The error estimate is unchanged.
