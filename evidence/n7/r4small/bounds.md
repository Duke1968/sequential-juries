# Excluding two weak opening voters

Use $M=a_7$, $t=M^2$ and write $(x,y,z,1,c,d,e)$ for the normalized order. Assume $x,y,d\le1/2<z,c$, $x\le2y$, $0<e\le d$. Put $H=\max(z,c)$, $w=\min(z,c)$, $A=9/64$, $B=3/16$.

In each row a rival wins strictly. Columns give interval visits for $z\ge c$ and $z\le c$.

| Panel | Additional restrictions | $z\ge c$ | $z\le c$ |
|---|---|---:|---:|
| 0 | $y\le A$ | 1,040,433 | 1,195,019 |
| 1 | $A\le y,\ x,d\le A$ | 2,399,199 | 1,156,233 |
| 2 | $A\le y,\ H\le13/16,\ x,d\le B$ | 503,261 | 187,009 |
| 3 | $A\le y\le B,\ H\le13/16,\ d\le B$ | 58,719 | 31,527 |
| 4 | $A\le y\le B,\ H\le13/16,\ x\le B$ | 58,777 | 47,301 |

Use [monotonicity of decreasing triples](../sorted_three/README.md) to raise the incumbent suffix alone to $(c_U,d_U,d_U)$ at its upper endpoints. Apply the [unstopped upper bound minus first-majority loss](../seven_deep/README.md#local-comparison) with this same suffix.

Panels 1–2 compare against $(y,w,H,1)$ through four. Elsewhere choose any of $x,y,d$ first, then $w,H,1$, then the other two in descending order. Compare through four or six by the [lower bound](../six_positions/bounds.cpp). Completing each prefix only adds nonnegative gains. The choice is fixed before voting.

The [driver](verify.cpp) starts with $0\le t\le1$, intersects closed boxes with $x\le2y$ and the sector, and bisects a longest weighted side in $(x,y,z,c,d,t)$ with weights $(4,5,6,6,4,1)$, setting the $d$ weight to zero on panels 1–2. It uses outward rounding on $2^{-26}$, overflow traps and fatal limits. All 6,677,478 visits resolved, maximum depth 43.
