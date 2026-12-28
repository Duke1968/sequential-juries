# A strong second voter and an informative smallest-first suffix

Use units of $M=a_7$ and write $t=M^2$. Consider
$$
 (x,y,z,1,a,w,b),\qquad
 0<x,z\le1/2<y,w,\qquad0<a<b\le1/2,\qquad\max(y,w)\ge8/13.
$$
The [suffix comparison](../q4suffix/README.md) excludes this informative fifth voter unless $++--$ exists with magnitude $J<w$ and $+--+$ exists with magnitude $r<a$. We treat this remaining case.

Put $K(v,h)=(h+v)/(2+tv(h-v))$, $v=K(x/2,y)$ and $m=K(-x/2,y)$. The two histories give
$$
 z>v\ge1/4,\qquad J=K(K(-v,z),1),\qquad r=K(-K(m,z),1)\ge1/4,
$$
since $m\le v$ and $K(m,z)\le z\le1/2$. The following fixed order wins strictly even when truncated after six votes.
$$
 (x,\min(y,w),\max(y,w),1,\max(z,b),\min(z,b),a).
$$

Apply the [opening moment comparison](../q4y/README.md#gain-through-four) unchanged. In the [tail test](../q4y/README.md#tail-comparison) the incumbent now has the actual three intervals $a,w,b$ after the strongest. For each live branch use [the unstopped upper bound less the first stopping loss](../seven_deep/README.md#local-comparison). The rival has a decreasing final pair through six and can use the same lower estimate as before. No monotonicity of the fifth ability is assumed.

The [verifier](verify.cpp) starts $(x,y,z,w,b,t,a)$ in $[0,1/2]\times[1/2,1]\times[1/4,1/2]\times[1/2,1]\times[1/4,1/2]\times[0,1]\times[1/4,1/2]$. It propagates the closed inequalities above, bisects with weights $(3,5,6,5,3,2,3)$, and uses integer intervals of mesh $2^{-26}$ with overflow traps.

| Sector | Visits | Leaves | Depth |
|---|---:|---:|---:|
| $y\ge w$ | 14,912,000 | 7,444,500 | 40 |
| $w\ge y$ | 1,989,976 | 994,694 | 36 |

Run `sh n7/t4y/run.sh`. The [rational test](check.py) independently checks the six-vote comparison on 360 profiles.
