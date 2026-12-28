# Promoting the sixth voter to third

Normalize by the maximum $M$, put $t=M^2$ and write $K_t(s,b)=(b+s)/(2+ts(b-s))$. In the order $(x,y,z,1,c,d,e)$ assume
$$
1/2<x<y<z<d<1,\qquad 1/2<c<1,\qquad 0<e<\min(c,d).
$$
Exchanging $z,d$ increases $4\rho/M$ by more than $(d-z)/1024$. The rival may have $z<e$. No monotonicity of the rival suffix is required.

Condition on the first two votes. The agreement probability is
$p=(1+x/(2y))(2+t(x/2)(y-x/2))/4\ge5/8$.
With lead $m$ relative to the posterior favorite, the outgoing magnitude $v$ satisfies
$$
\begin{array}{c|c|c}
m & v & \text{lower bound on conditional increase divided by } d-z\\
2 & 4/11\le K_t(x/2,y)\le K_t(z/2,z)\le 3z/4 & 1/16\\
0 & 1/8\le K_t(-x/2,y)\le K_t(-1/4,z)\le 4/9 & -13/128
\end{array}
$$
The magnitude bounds follow by monotonicity in both arguments and evaluation at the endpoint scales. The strict score bounds in the last column are certified below. Weighting gives $5/128-39/1024=1/1024$.

## Conditional certificate

Use the [full continuation](../u7xy/verify.cpp) from two votes with lead $m$. Its gain $G=4(P_{\rm correct}-1/2)/M-1-v^2$ omits a common initial term. It follows each live branch through the seventh ballot, including copies. The score is continuous and piecewise smooth. The derivative bounds enclose both one-sided branches on crossing boxes. The last gain extends continuously to $e=0$ and the proof only needs interior parameters.

In [verify.cpp](verify.cpp), $h=d$. For a target $b$ from the last column and $h_U-z_L\le1/6$, enclose $\partial_3G-\partial_6G$ with both exchanged coordinates in $[z_L,h_U]$. A lower endpoint above $b$ suffices by integration along the exchange. Otherwise, on separated boxes evaluate
$F=G_{\rm rival}-G_{\rm old}-b(h-z)$
at the rounded center, then bound each variation by the corresponding interval gradient times the coordinate displacement. In the rival the gradients of coordinates three and six exchange places by the chain rule. Reject the incumbent only if the resulting lower bound is strictly positive.

Use $(v,z,h,c,e,t)$ with the displayed initial magnitude ranges, four eighths for $z$, $h,c\in[1/2,1]$ and $e,t\in[0,1]$. Split by $c\le h$ or $c\ge h$, intersect with the rank and magnitude inequalities, and test from depth four. Bisect the largest adverse variation when available, otherwise the longest weighted side with weights $(5,6,6,5,2,3)$. Both children include the cut. The fixed-point scale is $2^{-26}$, with outward rounding and overflow traps. Unresolved boxes abort.

Run `sh n7/pushsix7/run.sh` for all 16 panels (7,151,367 visits, depth at most 30). To replay a panel append the eighth index $4,\ldots,7$ and $2\mathbf1_{c\ge h}+\mathbf1_{m=2}$. The optional `diagnostics` mode checks 288 conditional secants and gradients against independent exact calculations and 72 complete comparisons. Those finite tests audit the implementation. The subdivision proof supplies the uniform bounds.
