# Swapping ballots three and four

Put $t=M^2$. At active signed input $v$ and ability $h$, write
$$
D(v,h)=2+tv(h-v),\quad P(v,h)=\frac{(h+v)D(v,h)}{4h},\quad K(v,h)=\frac{h+v}{D(v,h)}.
$$
The magnitude $a$ after the opening pair is $K(x/2,y)\le1/2$ on agreement (margin $m=2$) or $K(-x/2,y)\le y/2\le1/3$ on a split ($m=0$). Both orders $(1,z)$ and $(z,1)$ are active throughout since $(1+a)/2\le3/4<13/16\le z$.

Use expected posterior magnitude. Let $G_m(a)$ be the conditional improvement divided by $\delta=1-z>0$, retaining $(c,d)$. With $X=a^2$ define
$$
B_h=(2-tX)^2-t^2Xh^2,\quad H_h=X+(h^2-X)(1-tX)^2/B_h,\quad
L=4(1-tX)^3/(B_1B_z).
$$
Since $H_1-H_z=(1-z^2)L$, the vote-four contribution is
$$
\frac{1+H_z-z-H_1/z}{2\delta}=\frac{1-H_1/z-(1+z)L}2.
$$
Bound $H_1$ at upper $a$ by [monotonicity](../moment/README.md), also using $H_1\le(1+3X)/4$. As $B_h\ge4(1-tX)(1-tX/4)$, $L\le(1-tX/2)/4$. Add [continuation secants](secants.md).

**Joint comparison.** The [verifier](swap.cpp) certifies $G_0>0$ throughout and $G_2>0$ through $a=15/32$. For agreement magnitude $a\ge15/32$ one has $u=x/2$, $u+y\ge15/16$, $u\ge13/48$, $y\ge29/48$. Thus
$$
1/8<13/96\le a'=K(-u,y)\le19/80<1/4,\qquad P(-u,y)\ge(13/29)(5/12)>2/11.
$$
The split-to-agreement probability ratio exceeds $2/9$. Hence $G_2(a)+(2/9)G_0(a')>0$ suffices. Indeed $G_2$ alone can be negative at
$$
(x,y,z,c,d,t)=(.66666,.66665,13/16,10^{-6},.11,10^{-6})
$$
by [exact arithmetic](check.py).

**Coverage.** Use outward arithmetic at $2^{24}$, bisecting closed boxes in $(a,z,t,c,d)$ with weights $(5,6,2,3,3)$. Other than $a$, use $[13/16,1]\times[0,1]^2\times[0,7/8]$.

| Test | $a$ | Visits | Depth |
|---|---|---:|---:|
| $G_0$ | $[0,5/16]$ | 4,692,741 | 30 |
| $G_0$ | $[5/16,1/3]$ | 693,715 | 23 |
| $G_2$ | $[0,15/32]$ | 3,378,713 | 30 |
| Joint | $[15/32,1/2]$ | 1,287,247 | 26 |

For the joint test accept a positive lower bound $U$ for $G_2$, or when $-1/80\le U\le0$, prove $G_0>-9U/2$ on $[1/8,1/4]$ by at most four levels of bisection in $a'$. Otherwise subdivide.
