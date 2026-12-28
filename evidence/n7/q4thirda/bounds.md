# Three interval bounds

Use the [theorem notation](README.md). Set $F(h)=(1-h)C(h)$ and $G(l)=(1-l)D(l)$ with these right-continuous steps.

| $16h$ from | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1000C$ | 120 | 116 | 102 | 91 | 80 | 66 | 57 | 51 | 46 | 43 | 30 | 25 | 15 |

| $32l$ from | 4 | 5 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1000D$ | 68 | 64 | 62 | 54 | 48 | 43 | 34 | 20 | 0 |

## Mass bound

Use variables $(x,y,w,T,l)$ in $[0,1/2]\times[1/2,1]\times[7/8,1]\times[0,1]\times[1/8,1]$, where $l=r$. A second chart takes $w\in[27/32,7/8]$ and intersects $y\le w+1/32$ at every box. Obtain the [path magnitudes](README.md#histories) in units of $M$ by monotone endpoint substitution. At active votes $K_d$ increases in signed input and ability. It decreases in $T$ for positive input and increases for negative input. $P_d$ increases in signed input. It decreases in ability and increases in $T$ at positive input, with both directions reversed at negative input. Discard boxes where $l<2K_w(-s)$ throughout.

Put $k=K_w(-u)/K_w(-s)=h/r<1$ and $j=K_w(-d)/K_w(-s)=R/r>1$. The desired bound after dividing by $1-l$ is
$$
 p_h C(kl)\frac{1-kl}{1-l}\ge
 p_r D(l)+(p_R-p_r)_+\frac{(1-jl)_+}{8(1-l)}.
$$
The first ratio increases and the second decreases in $l$. Use the lower endpoint $L$ in both. Enclose $D$ by its value at $L$, and lower-bound $C$ by its value at the upper endpoint of $kl$. When the upper endpoint for $k$ is one, $kl<l$ permits the left limit of $C$ at the upper endpoint of $l$. Multiply through by $1-L$. Use weights $(3,3,7,1,4)$.

## Trailer and informative ties

Use the [conditional secants](../q4suffix/bounds.md) with $F$ at the trailer, $G$ at the ties and $0\le t\le1/4$. Apply the [lower magnitude bounds](README.md#histories) to cap $t$ on each box. At the trailer, for $u=(a-h)/(1-h)$ and $v=(b-h)/(1-h)$ also intersect with $15v\le7u+8$ by spacing. The [copy loss](../q4suffix/copy.md) is used with twelve bins, taking $s_j=j(1-a)/24$ for $0\le j<12$ and divisor 96 in the final expression. These changes preserve all inequalities in the cited derivations. Use weights $(4,3,2,6)$ and $(7,7,4,1)$ respectively in the cited coordinates.

## Replay

From the project root run `sh n7/q4thirda/run.sh`. The [verifier](verify.cpp) uses consecutive closed slabs of width $1/32$ in $l$, $h$ and tied magnitude, respectively. It checks each step value from the right-hand slab. Arithmetic uses scale $2^{24}$, outward rounding and trapped overflow. On unresolved boxes bisect a longest weighted side retaining the midpoint twice. Guards abort on unresolved depth or visit limits.

| Test | Visits | Accepted | Depth |
|---|---:|---:|---:|
| Mass for $w\ge7/8$ | 2,139,274 | 1,069,651 | 38 |
| Mass for $27/32\le w\le7/8$, $y-w\le1/32$ | 5,644,820 | 2,822,424 | 47 |
| Trailer | 505,550 | 251,676 | 29 |
| Ties | 62,669,404 | 31,334,716 | 31 |

The [separate rational checks](check.py) passed on 4,513 profiles with 3,285 informative cases and 1,342 copying equalities. They also certify the lower-$w$ obstruction in the theorem.
