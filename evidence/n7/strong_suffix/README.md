# Three high voters after the strongest

Fix any first three voters, followed by the strongest $M$. Let $M/2<a_0<b_0<c_0<M$ remain. The smallest-first suffix $A=a_0c_0b_0$ loses strictly to $B=b_0c_0a_0$ or $E=c_0b_0a_0$. No order depends on any observed ballot.

Use [the suffix notation](../q4credit/README.md) in units of $c_0$, with $t=c_0^2,\ a=a_0/c_0,\ b=b_0/c_0,\ k=M/c_0$. Thus $1<k<2a<2$. Assume $15(b-a)<8(1-a)$ by [spacing](../suffix_all/README.md). On each live history set
$$
 U=\frac{V(B)-V(A)}{b-a},\qquad W=\frac{V(E)-V(A)}{1-a},\qquad
 S_l=U+\left(\frac{5(1-a)}{4(a-l)}-1\right)_+W
$$
where $V$ is conditional reliability divided by $c_0$ and $0\le l<a$.

## A single mixture

Use [the path labels and masses](../suffix_half/paths.md) and omit absent histories. The trailer history $+++-$ always exists. Fourth dissent gives
$$
 h\le r\le R\le k/2<a,\qquad p_h\ge p_r\ge p_R.
$$
Each split tie that exists thus has an informative fifth voter. Define $G(l)=(1-l)C(l)$, using heights $1000C=80,61,58,55,0$ on the successive intervals with left endpoints $1/16,3/16,6/16,7/16,1/2$.

* The trailer satisfies $S_h(h)>G(h)$. Any informative tie $l<a$ satisfies $S_l(l)>-G(l)/2$.
* If $r$ exists use $S_r$ throughout. This only increases the trailer estimate because $W(h)\ge0$. On the other split tie interpolate between $U(R)>0$ and $S_R(R)$, since the coefficient of $W$ increases in $l$. The combined loss on both ties is at most $p_hG(h)$. If $r$ is absent both split histories are absent, so use $S_h$ throughout.
* The other possible tie $J$ follows $++--$ and has $J\ge k/2$. If $J<a$, interpolate as before to obtain a positive contribution because $G(J)=0$. If $J\ge1$ all copy. For $a\le J<1$ use the paired estimate below. Every remaining 3–1 history favors the leader, with $U,W\ge0$ by [leader dominance](../suffix_all/README.md) and [sorting](../suffix/README.md).

The total mixture is strictly positive, proving the claim.

## Pairing when $a\le J<1$

On $++--$, [forcing the middle voter to copy](../q4suffix/copy.md) gives $U(J)\ge-P_1(-J)/4$. Only the first inequality there is needed. The ability derivative of the last-vote gain is at most $1/4$ and the convexity argument works for every $t\le1$. Sorting gives $W(J)\ge0$.

For the pair $++-+$ and $++--$ use units of $M$, $T=M^2$ and $a',b',C=(a_0,b_0,c_0)/M$. Write $d$ for the magnitude after $++-$ and put
$$
 p=P(-d,1),\quad \ell=K(-d,1),\quad J_*=K(d,1),\quad q=P(-J_*,C).
$$
Here $P(u,z)$ denotes the probability of a specified vote with prior bias $u$ toward it, and $K$ the resulting magnitude. The divided differences are invariant under this common change of units. On the leader history $\ell\le1/2<a'\le J_*<C$, $J_*\le3/4$ and $K(-\ell,b')\le b'/2$. Thus the [active leader bound](../t4leader/README.md) applies with $k=\ell$. The calculation through its bound for $U$ needs no restriction on the first three abilities. The [extended check](leader.cpp) proves $pU(\ell)>(1-p)q/4$. Since $W(\ell)\ge0$, this pays for the entire loss.

## Verification

* [Trailer](trailer.cpp). Use both [rearrangements of the secants](../q4credit/joint.md#trailer-contribution) with $u=(a-h)/(1-h),v=(b-h)/(1-h)$, $\theta=5/4$. Subtract $C(h)$ from the lower bound for $S_h(h)/(1-h)$.
* [Informative tie](tie.cpp). Use [the tie secants](../q4suffix/bounds.md) with $u=(a-l)/(1-l),v=(b-a)/(1-a)$ and $w=(\theta(1-u)-u)_+$. Only $G(l)/2$ is available per tie. No copying split tie is possible. These secants use the actual $t$, with no truncation at $tb^2=1/4$. Where $w=0$ and $l\ge1/2$, invoke the strict informative comparison $U>0$. The denominator guard subdivides inconclusive boxes before division.
* By [prefix geometry](../q4suffix/README.md), $h\ge(1/16)/(1-105t/128)$ and $r,R\ge(1/8)/(1-21t/32)$. The latter bound also holds for $J\ge1/2$. Moreover $th^2\le1/4$ and $tl^2\le4/9$ since $c_0 J\le3M/(4+M^2/2)\le2/3$. Use closed slabs of width $1/32$ starting at $2/32$ for $h$ and $4/32$ for $l$, up to 1. Intersect with $a\ge1/2$ and $15(b-a)\le8(1-a)$. The remaining coordinates $u,v,t$ start in the unit cube. For the leader test start with $[0,1/2]\times[0,1]\times[1/2,1]\times[1/4,3/4]\times[1/2,1]$ and impose the above comparisons.
* Run `sh n7/strong_suffix/run.sh` from the project root. The verifiers round out on a $2^{-24}$ grid with signed overflow trapping. Bisect the largest weighted width. The [rational diagnostics](check.py) test 420 prefixes separately, including copying boundaries.

| Calculation | Coordinate order | Weights | Visits | Accepted leaves | Max depth |
|---|---|---|---:|---:|---:|
| Leader | $d,T,C,a',b'$ | 7,2,5,5,5 | 19,331 | 9,666 | 23 |
| Trailer | $h,u,v,t$ | 4,3,2,6 | 345,932 | 172,031 | 21 |
| Tie | $l,u,v,t$ | 7,7,4,2 | 35,827,664 | 17,913,486 | 30 |
