# Conditional checks

Use the [main notation](README.md) and the loss allowance [$L$](copy.md). Set $G(l)=(1-l)C(l)$, with decreasing step heights as follows.

| Left endpoint | $1/8$ | $3/8$ | $1/2$ | $9/16$ | $5/8$ | $11/16$ |
|---|---|---|---|---|---|---|
| $C$ | $5/64$ | $1/16$ | $13/256$ | $5/128$ | $1/64$ | $0$ |

1. At the 3–1 trailer history $h<a$ the [trailer secant](../thirdlast/README.md#4-the-two-31-histories) gives $U+\lambda_h W>G(h)$. The verifier uses its expression (3) with $6/5$ replacing $11/10$ and subtracts $C(h)$. The algebra there needs only $0<h<a<b<1$. Since $W\ge0$ and $\lambda_r\ge\lambda_h$, this suffices. At a 3–1 leader history use [leader dominance](../suffix_all/README.md).
2. For an informative tie $r<a$, prove $U>0$ and $U+\lambda_r W+G(r)>L(r)$. For $r\ge1/2$ also check $U+\lambda_r W>0$. This last pair of sign tests also covers informative $R$, which satisfies the same lower magnitude and scale bounds.

The [integer verifier](verify.cpp) uses $k=(a-r)/(1-r),\ v=(b-a)/(1-a)$ for ties. It evaluates the [shared secants](../suffix_ordered/verify.cpp) with the [positive-part correction](../suffix_close/README.md#5-finite-inequalities) on both signs if $r<3/8$. Above that cutoff dissent following a confirmation leaves magnitude at most $K_1(-3/8)<3/8$ in the active case. For $a\ge1/2$ a last vote following dissent always observes except at equality. Multiplication by $k$ eliminates division in $k\lambda_r=[6(1-k)/5-k]_+$. If this multiplier vanishes use the direct $U$ bound.

For $E=(1,b,a)$ and $r<3/8$, unit dissent may leave $J=K_1(-r)\ge b$. Then $b$ copies and the remaining gain is zero. In `tied_score` the dissent branch retains $L=b-J\le0$ and $V=a[2-tJ(b+J)]>0$. The correction $(L-V)_+^2/V$ vanishes, so the extrapolated contribution $F=(L/b)(V+L)^2/V\le0$ lower-bounds the true zero. Its coefficient in $W$ is $P_1(-r)/[16(1-a)]\ge0$, and $k\lambda_r\ge0$. This preserves the required lower bound, with equality at $J=b$.

## Small $k$

When $r\le3/8,\ k\le1/4,\ a<1/2$, a second lower bound handles $k\downarrow0$. Define $D(u)=2-tu(1+u)$, $j=K_a(r)$, $j_-=K_a(-r)$ and
$$
 N(u)=P_1(-u)g(b,K_1(-u))
 =\frac{(1-u)[bD(u)-1+u]_+^2}{16bD(u)} .
$$
Relative to observing the unit voter alone, $A$ gains
$$
 \frac{(a^2-r^2)(1-tr^2)^2}{4D_a(r)D_a(-r)}
 +P_a(r)N(j)+P_a(-r)N(j_-).
$$
This is the [one-step moment identity](../moment/README.md) followed by the final live observation. On unit dissent $E$ gains at least $N(r)$ in expectation plus the next dissent term. Set $s=K_1(-r)$ and
$$
 Y=\frac{P_1(-r)(b-s)_+[aD_b(-s)-b+s]_+^2}{16abD_b(-s)(1-a)}.
$$
The factor $(1-u)/D(u)$ decreases and $0\le j-r\le(a-r)/2$. Hence
$$
 \frac{N(j)-N(r)}{a-r}\le\frac{(1-r)(2b-1+j)_+}{16bD(j)}.
$$
Also $P_a(-r)\le(a-r)/(2a)$. Consequently $W\ge Y-kX$ for
$$
 X=\frac{1-r}{1-a}\left[
 \frac{(a+r)(1-tr^2)^2}{4D_a(r)D_a(-r)}
 +\frac{(1-r)(2b-1+j)_+}{16bD(j)}
 +\frac{(2b-1+j_-)_+^2}{32ab(2-2t)}
 \right].
$$
The checker may discard $Y\ge0$ and cancel $k$ when comparing to zero or the crude loss $(1-3t/8)\ell/8$.

## Coverage

Use consecutive closed slabs of width $1/32$ for $h\ge1/8$ or $r\ge1/4$, applying the [scale bounds](paths.md) with $0\le t\le1/4$. On the trailer take $0\le(a-h)/(1-h)\le(b-h)/(1-h)\le1$. On ties take $0\le k\le1,\ 0\le v\le8/15$. Both slab formulas are tested at a shared step boundary. The interval unit is $2^{-24}$, with trapped overflow and both children retained. Each unresolved depth or visit guard aborts. The [record](runs.tsv) gives 187,754 trailer visits (depth 28) and 329,903,588 tie visits (depth 46). A second traversal reproduced all counts. The [rational checks](check.py) test all six completions of 1,088 prefixes, including 268 copying equalities.
