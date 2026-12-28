# Interval proof of the two inequalities

Use the [main notation](README.md) and the [one-vote formulas](copy.md). For $h$ use the [trailer secant](../suffix_half/bounds.md) unchanged, subtracting our step $C(h)$. Its algebra requires only $0<h<a<b<1$. The remaining tests concern a generic informative tie denoted by $r<a$.

## Informative ties

Put $k=(a-r)/(1-r)$, $v=(b-a)/(1-a)$, $w=[6(1-k)/5-k]_+=k\lambda_r$. For $d=a,b$ let $j^\pm_d=K_d(\pm r)$, $p_d=P_d(-r)$,
$$
 N_e(j)=\frac{(1-j)[eD_1(-j)-1+j]_+^2}{16eD_1(-j)},\quad
 F_d=\frac{(d^2-r^2)(1-tr^2)^2}{4D_d(r)D_d(-r)}.
$$
Relative to using only the unit voter, suffix $d,1,e$ gains
$$
 F_d+(1-p_d)N_e(j^+_d)+p_d N_e(j^-_d).
$$
Indeed the unit voter's conditional value above the prior baseline is $(1+j^2)/4$ at input magnitude $j$. Its expectation changes by $F_d$ by the [one-step moment identity](../moment/README.md), and $N_e(j)$ is the final gain after unit dissent.

The secant from $(d,e)=(a,b)$ to $(b,a)$ gives $U$. With $H=1-tr^2$ the divided differences are
$$
 [F]=\frac{(a+b)H^3}{D_a(r)D_a(-r)D_b(r)D_b(-r)},\quad
 [p]=\frac r4\left(\frac{2-tr^2}{ab}-t\right),\quad
 [j^\pm]=\frac{2H}{D_a(\pm r)D_b(\pm r)}.
$$
Use the [shared secant arithmetic](../thirdlast/README.md#5-reproducing-the-two-certificates), including the positive part. For $[z_+^2]$ multiply $[z]$ by the sum of the two positive parts when both endpoints are nonnegative and by an interval from zero to that sum otherwise.

For $W$ the comparison with $E$ also starts from the unit voter. Put $j=j_a^+$ and
$$
 X=\frac{F_a}{a-r}+\frac{N_b(j)-N_b(r)}{a-r}
       +\frac{D_a(-r)}{4a}(N_b(j_a^-)-N_b(j)).
$$
The gain of $A$ over the unit voter is exactly $N_b(r)+(a-r)X$. Evaluate the middle quotient by secants with $(j-r)/(a-r)=H/D_a(r)$. At $s_\pm=K_1(\pm r)$ put
$$
 Y_\pm=\frac{P_1(\pm r)(b-s_\pm)_+[aD_b(-s_\pm)-b+s_\pm]_+^2}{16abD_b(-s_\pm)}.
$$
In $E$ unit dissent gives the same $N_b(r)$ plus $Y_-$, and confirmation gives $P_1(r)g(b,s_+)+Y_+$. Thus
$$
 W=-\frac{kX}{1-k}+\frac{Y_-+P_1(r)g(b,s_+)+Y_+}{1-a}.
$$
The verifier can first drop the nonnegative fraction. With $w>0$ it compares $k(U+G-\max(L,G/2))+wW$ with zero, cancelling $k$ in the test that drops the fraction. When the upper endpoint for $a$ exceeds $7/8$, instead use the [direct descending secant](../thirdlast/README.md#5-reproducing-the-two-certificates) with $a\ge1/2$, enough to ensure a final observation after dissent. If $w=0$ throughout, use $U$ alone.

## Reproduction

Run `sh n7/q4suffix/run.sh` from the project root. The [verifier](verify.cpp) uses scale $2^{24}$ with outward rounding and trapped signed overflow. Cover $h\in[2/32,1]$ and $r\in[4/32,1]$ by closed slabs of width $1/32$. Use the [scale restrictions](README.md#history-constraints), $0\le t\le1,\ tb^2\le1/4$. For the trailer take $0\le(a-h)/(1-h)\le(b-h)/(1-h)\le1$ with weights $(4,3,2,6)$ including $h$ first and $t$ last. For ties take $0\le k\le1,\ 0\le v\le8/15$ with weights $(7,7,4,1)$ in $(r,k,v,t)$. Bisect a longest weighted side retaining both endpoints. At a credit step use each slab's constant separately, so the slab to the right verifies the assigned value. Depth and node guard failures abort.

| Check | Visits | Accepted | Depth |
|---|---:|---:|---:|
| Trailer | 970,725 | 481,652 | 39 |
| Ties | 38,776,990 | 19,387,482 | 29 |

The [rational diagnostic](check.py) checked 2,128 profiles, including 1,177 informative cases and 322 constructed copying thresholds. It also samples cases outside the theorem's hypotheses. See [the omitted tie](obstruction.py) for the separate negative history calculation.
