# Bounding the loss on the second split tie

Use the notation of the [proof](README.md) and the [path formulas](paths.md), now in units of $c$, with $t=c^2\le1/4$. Write $g(b,u)=(b-u)_+^2/(4b)$. Assume $r<a\le R<1$. Put
$$
 s=K_1(-R),\quad q=P_1(-R),\quad D=D_b(-s).
$$
Then $s\le 2(1-R)/3\le2r/3<a$. The [copying comparison](../thirdlast/README.md#3-tied-histories) gives
$$
 U(R)\ge-\frac q4(1-s^2/(ab)),\qquad
 (1-a)W(R)\ge q P_b(-s)g(a,K_b(-s)).
$$
Indeed the convex continuation after the first vote in $B$ has supporting functions
$v/2+\alpha(1-v)^2/4+\beta P_1(-v)$, for $0\le\alpha\le1$ and $0\le\beta\le1/4$. This includes the linear piece of $j+g(a,j)$ at $j\ge a$. Each support increases above $1/2$ since its derivative is at least $v/2-(2+t)/16$. Jensen at mean magnitude at least $R$ thus permits forcing that vote to copy for a lower bound. The losses relative to $A$ are then $q[g(b,s)-g(a,s)]$.

As $a(b+s)\le R(2-R)\le1$,
$$
 P_b(-s)g(a,K_b(-s))
 =\frac{(b-s)(aD-b+s)_+^2}{16abD}
 \ge \frac{3(2a-b)_+^2}{128a}.
$$
Use $aD-b+s\ge2a-b+3s/4$ and $(1-u)(1+3u/4)^2\ge3/4$ for $0\le u=s/b\le2/3$.

Set
$$
 \ell=\min(1-a,1/2,r),\quad v_*=\ell^2/(4ab),\quad
 F=\left(1-\frac{3\lambda_r(2a-b)_+^2}{32a(1-a)}\right)_+ .
$$
Then $1-R\le\ell$, $s\ge(1-R)/2$ and $q\le(1-R)(1-3t/8)/2$. Thus $U(R)+\lambda_r W(R)\ge-L(r)$ with
$$
 L(r)=\frac{(1-3t/8)\ell}8\min(F,\max(F-v_*,2v_*)).
$$
Indeed $x(F-v_*x^2)\le\max(F-v_*,2v_*)$ by $x^3\ge3x-2$ for $x=(1-R)/\ell$. For $R\ge1$ all three copy.
