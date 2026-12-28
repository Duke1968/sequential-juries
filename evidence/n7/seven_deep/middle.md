# The strongest second requires a strong third or fourth voter

**Theorem.** In any maximizing seven-voter order with the strongest second, divide the abilities by $M=a_7$ and write the result $(x,1,z,w,c,d,e)$. Let $H=\max(w,c,d,e)$ and $t=M^2$. Then
$$
 \max(z,w)>5/6,\qquad H>3/8,\qquad
 (x\ge5/6,\ z\le5/6)\ \Longrightarrow\ H>7/8 .
$$
In particular $a_5>3M/8$. If $a_5\le5M/6$ then $a_6$ acts third or fourth. This leaves at most 120 orders with the strongest second, since there are two positions for $a_6$, five choices for the opener, four choices for the remaining voter in the first four, and three decreasing-last-pair completions. If $a_5\le9M/16$ then $a_6$ must be third, leaving at most 60.

**Proof.** The [six-vote theorem](../six_second/README.md#transfer-to-seven-and-ties) implies that every voter in the order is informative. Thus $d>e$ by the [last-pair comparison](../suffix/README.md). By [the previous exclusion](README.md) and the [ratio theorem](../early_lower/sixths.md),
$$
 C=M/a_6<6/5,\qquad z>U+1/16\ge9/16,\qquad w>K(-U,z),
 \quad U=K(x/2,1),\quad K(v,h)=\frac{h+v}{2+tv(h-v)}.
$$
If $z,w\le5/6$, at least one of $x,c,d$ exceeds $5/6$. If $x$ does not, we need only consider $c$ and $d$. The first three rows below exclude these cases. The last row excludes $x\ge5/6,\ z\le5/6,\ H\le7/8$ with no additional upper bound on $w$. Each row uses the [same four truncated comparisons](README.md#local-comparison).

| Restrictions beyond $9/16\le z\le5/6$ | Nonempty visits | Depth |
|---|---:|---:|
| $w\le5/6,\ x\ge5/6$ | 16,015,531 | 41 |
| $w,x\le5/6,\ d\ge5/6$ | 8,087,097 | 39 |
| $w,x\le5/6,\ c\ge5/6$ | 20,207,268 | 40 |
| $x\ge5/6,\ H\le7/8$ | 61,392,824 | 44 |

For $z\ge5/6$ the [tail insertion](../seven_highz/README.md) forces $H>3/8$. For $z<5/6$ we just proved $w>5/6$. Hence at least two abilities besides $M$ exceed $3M/8$, namely $Mz$ and $MH$.

**Calculation.** The [driver](middle.cpp) takes initial boxes in $[0,1]^7$ with the indicated restrictions. Intersect each with $d\ge e$, raise $z_L$ to at least $K_{t_H}(x_L/2,1)+1/16$, then raise $w_L$ to at least $K_{t_L}(-K_{t_L}(x_H/2,1),z_L)$, using zero if the inner magnitude reaches $z_L$. The monotone update signs justify both tightenings. All upper and lower score bounds are from [the shared checker](verify.cpp). Bisect a longest weighted side in $(x,z,w,c,d,e,t)$ with shared midpoint, weights $(5,6,5,3,3,1,2)$ for the first three rows and $(7,6,4,2,2,1,1)$ for the last. The integer traversals are part of the proof. Reproduce with `sh n7/seven_deep/run.sh`. The [rational tests](cuts.py) separately check the filtering logic around the cut surfaces.
