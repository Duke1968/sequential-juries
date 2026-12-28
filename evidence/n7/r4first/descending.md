# A first–sixth exchange with two high voters before the strongest

Use units of $M=a_7$ and $t=M^2$. Suppose
$$
 0<x<b<c\le1/2,\quad 0<a<b,\quad 1/2<y<H<1,\quad H\ge8/13.
$$
We do not need $a<x$.

**Descending suffix.** The promotion is strict,
$$
 \rho(b,y,H,1,c,x,a)>\rho(x,y,H,1,c,b,a).
$$

Keep $a$ last in the comparison. One may sort the last pair afterward. Use
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=\frac{h+v}{D(v,h)},\quad
 P(v,h)=\frac{(h+v)D(v,h)}{4h}
$$
for active updates. Write $F=4(\rho-1/2)/M$.

## Proof of the descending comparison

Follow the [first–sixth proof](../half_firstd/README.md#gain-through-five), with its $d,e$ here denoted by $b,a$. After two ballots the magnitude $v$ satisfies $v\le K(1/4,H)\le5/8$ and $v<H$. After three the magnitude $u$ is at most $13/16$. The first four voters always use their signals. Fourth confirmation makes the weak suffix copy. Fourth dissent leaves magnitude at least $3/32$. For $c<3/32$ the [moment comparison](../half_firstd/README.md#first-reductions) through four therefore proves strict gain.

For $3/32\le c\le1/2$ use the same conditional fifth gain $F_5(v)$ as in the linked proof, but add $v^2/8$. The [curvature test](descending.cpp) checks $F_5''\ge-1/4$ on $0\le v\le K(1/4,H)$ by the linked derivative formula on every smooth piece. It includes zero for an uncertain copying branch. Thus $B(v)=F_5(v)+v^2/8$ is even convex. Take $\alpha_h=(3-th^2+t^2h^4/4)/4$ and write $X=x/b$, $A=K(x/2,y)$, $A_-=K(-x/2,y)$, $A_1=K(b/2,y)$. Put
$$
 L=\frac{1+X}{8y},\qquad T=P(b/2,y)\frac{A_1-A}{b(b-x)}.
$$
Applying the [moment slope and tangent argument](../half_firstd/README.md#gain-through-five) gives this lower bound on the gain through five divided by $b(b-x)$:
$$
 \frac{1+X}{4}\alpha_y(\alpha_H-1/8)
  + \min(L,T)B'(A)+(L-T)_+ B'(A_-).
$$
In the verifier this changes the three parameters to curvature allowance $1/4$, subtraction $1/2$ inside $4\alpha_H$, and addition $v/4$ inside $B'$.

Apply the [same last-pair bounds](../half_firstd/README.md#last-two-gains) on fourth dissent. The only derivative changes are as follows.

* At $y$, $|v_{\rm in}|\le y/2$ gives $0\le K_v\le1/2$ by the [derivative identity](../half_firstb/bounds.md).
* At $H$ and at fourth dissent, $0\le K_v\le1$. For positive inputs use $K_v\le(1+th^2)/2$. For $-z$ with $0\le z\le13/16$ the numerator of $K_v$ is $D-t(h+2z)(h-z)$. If $D<1$, then $tz(h+z)>1$. Hence $t(h+2z)(h-z)>(h+2z)(h-z)/(z(h+z))$. For $h=1$ we have $h-z\ge3/16$. At $h=H$ we have $z\le5/8$ and $h>1/z-z\ge39/40$, so again $h-z\ge3/16$. Hence the last ratio is at least $(3/16)(16/13+16/29)>1/4\ge D(1-D)$, proving the claim.
* At a weak active voter use $0\le K_v\le2/3$ as before. Thus the clipped fifth secant in the descending argument has absolute value at most $(1/2)(1/2)(1)(1)(2/3)=1/6<(11/16)^2/2$. The inherited sixth output and seventh-loss tests are valid, including at copying thresholds.

[The traversal](descending.cpp) takes $(v,t,H,c)$ in $[0,5/8]\times[0,1]\times[8/13,1]\times[3/32,1/2]$ for curvature and tightens by $v\le K(1/4,H)$. The cost traversal uses $(X,y,c,b/c,t,H)$ in $[0,1]\times[1/2,1]\times[3/32,1/2]\times[0,1]^2\times[8/13,1]$, intersecting $y\le H$. The initial $c$ slabs have width $1/32$. Split a longest side, with equal weights for curvature and weights $(3,6,8,5,2,4)$ for costs. Both checks use closed boxes, scale $2^{24}$, outward rounding and overflow traps.

| Test | Visits | Accepted | Depth |
|---|---:|---:|---:|
| Curvature | 2,409 | 1,205 | 22 |
| Descending exchange | 13,702,361 | 6,851,187 | 36 |
