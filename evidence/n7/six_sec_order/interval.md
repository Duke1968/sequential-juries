# Interval details

Use the [theorem notation](README.md). For $T=tX$ and $k_h=t(h^2-X)/(1-T)$,
$$
 L(X)=\frac{4(1-T)}{(4-k_1T)(4-k_zT)},\qquad
 H_z'=1-\frac{(1-T)(1+k_z)}{4-k_zT}+
 \frac{k_z(1-T)(k_z-T)}{(4-k_zT)^2}.
$$
$L$ increases in $z$, decreases in $X$ and decreases in $t$. For $X$, both $k_h$ decrease and $\sum_h k_h/(4-k_hT)\le2/(4-T)$. For $t$, logarithmic differentiation uses
$(2-T)\sum_h k_h/(4-k_hT)\le1$.
The partial derivatives of $H_z'$ in $T,k=k_z$, multiplied by $(4-kT)^3$, are
$$
 2[2Tk(1-k)+k^3+4k(1-k)+8],\qquad
 -4(1-T)(T+2)(2-k).
$$

## Path secants

Bars average endpoints. At ballot two
$$
 \dot u_i=\frac{-2(1-ta^2)}{D(ia,1)D(ia,z)},\qquad
 \dot p_i=\frac{ia(2-ta^2-tz)}{4z}.
$$
For ballot three write $u=u_i,v=v_i$, changing $h$ from $z$ to $1$, sign $j$, output $r=K(ju,h)$ and branch probability $b=P(ju,h)$. Differencing $rD=h+ju$ and $P$ gives
$$
 \dot r=\frac{1-\bar r\,t j\bar u+j[1-\bar r\,t(\bar h-2j\bar u)]\dot u}{\bar D},
$$
$$
 4j\dot b=
 [t+(2-t(u^2+uv+v^2))/z]\bar h\,\dot u
 +t\bar u-\overline{u(2-tu^2)}/z .
$$
At path mass $m=p_i b$ use $\dot m=\dot p_i b+q_i\dot b$. For the fourth correction $m(r-w)_+^2$, difference the mass against the new square and the square against the old mass. Its slope in $r$ lies between twice the endpoint positive parts.

## Last branches

Clip $r$ at $w$, including zero in the slope hull if clipping is possible. For sign $e$ let $y=K(er,w)$ and $Q=P(er,w)$, with primed inputs new. Then
$$
 \dot y=\frac{e[1-\bar y t(w-2e\bar r)]\dot r}{\bar D},\qquad
 \dot Q=\frac{e[2+t(w^2-r^2-rr'-r'^2)]\dot r}{4w}.
$$
Skip unanimity. The new signed margin is $1+e$ if $i=-1$, otherwise $1+e(1+2j)$. For remaining gains $F$, add
$mQ\dot F+(\dot m Q+m'\dot Q)F'$.
The [weighted recursion](../six_front/README.md#2-propagating-weighted-secants) starts with ratio $mD(er,w)^2/(4w)$ since $mQ$ equals that ratio times $y$.

## Reproduction

Run `sh n7/six_sec_order/run.sh`. The [integer verifier](verify.cpp) uses outward rounding at $2^{24}$ and signed overflow trapping. Start with the unit cube $(x,z,t,w,c,d)$ restricted by $z,w\ge3/4$. Bisect a longest side weighted by $(2,4,3,3,2,1)$ with shared endpoints unless either strict lower bound succeeds. The full traversal visits 47,132,353 nodes, reaching depth 34.

[Independent diagnostics](check.py) use direct rational state likelihoods. They test the two analytical bounds and the final comparison on 216 profiles, including 26 with fourth-vote copying and 91 with positive reversal bounds.

With SymPy installed, run `python3 -B n7/six_sec_order/symbolic.py` from the project root to check 16 polynomial and rational identities independently of the traversal.
