# A uniform constant on the proposed strip

For $0\le h\le1/16$ and $z\ge K+h$,
$$
 F\ge\frac{(1+y)(21+17y^2)}{1024},\qquad y=\frac23+h.
$$
For $h=1/16$ this gives $F\ge5744347/113246208>1/20$. The proof below minimizes the [certified polynomial](README.md).

First,
$$
 K-\tfrac12\ge \frac{x(2+x)}{2(8+2x-x^2)}\ge X/6,
$$
where the second inequality reduces to $x(1-x)(6+x-x^2)\ge0$. By [monotonicity](interval.md), lower $z$ to $s=1/2+h+X/6\le3/4$. Here
$$
 A-2B=18-28s^2+(12-22s^2)X\ge15/8,
$$
so $t=1$ minimizes the polynomial. Then
$$
 1024L=(1+s)[47-26X+(6+11X)s^2].
$$
Its derivative in $X$ is
$$
 (1+s)(-26+11s^2)
 +\frac{47-26X+(6+11X)(2s+3s^2)}6
 \le \frac32(-26+99/16)+\frac{47+17(51/16)}6<0.
$$
Substitute $X=1$.
