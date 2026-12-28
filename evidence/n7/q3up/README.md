# Excluding 0346521 and 1346520

Normalize by $M=a_7$ and put $t=M^2$. Suppose
$$
 0<x<d\le1/2<y<z<c<1,\qquad 0<e<d,\qquad 13c\ge8 .
$$
Then $A=(x,y,z,1,c,d,e)$ loses strictly to at least one of
$$
\begin{array}{ll}
 (y,z,c,1,d,x,e), & (x,z,c,1,y,d,e),\\
 (d,z,c,1,y,x,e), & (d,y,c,1,z,x,e),\\
 (d,y,z,1,c,x,e), & (x,y,c,1,z,d,e).
\end{array}
$$
The rival is fixed before any vote. This removes both stated words in the remaining ratio regime, including when the weakest voter opens. The proof is computer-assisted.

For $d\le1/4$ use [the earlier mode 1 comparison](../v3quarter/README.md#mode-1). Assume $d\ge1/4$ below. The new [first–sixth bound](exchange.md) controls a change of fifth-vote clipping by taking the hypothetical score through five first. It cannot replace all other tests. For the physical chronology $(400,501,502,1000,999,401,285)/10000$, first–sixth exchange loses more than $1/5{,}000{,}000$ whereas another displayed rival gains more than $9/10{,}000$. A [rational likelihood check](check.py) verifies these inequalities.

## Comparisons

For $x\le1/4$ the [lower bands](bands.cpp) use the [earlier mode 1 tests](../v3promote/method.md) unchanged. They include a comparison of $A$ with $(x,y,c,1,z,d,e)$ via the third–fifth secant. Its hypotheses require increasing initial abilities, $z<c$ and $e\le d\le z$. None imposes $d\le1/4$.

For $x\ge1/4$ the [upper bands](upper.cpp) retain that secant and add [first–sixth exchange](exchange.md). In the direct and centered tests, allow the first five rivals above. Use their six-vote scores, with the additional option of stopping the first rival at four votes. Raise the incumbent's seventh ability to $d$. The [direct bounds, derivative tree and permutation rule](../v3promote/method.md#direct-tests-and-centered-derivatives) apply to all five. Each starts with three increasing voters, has the strongest fourth, and has a decreasing fifth and sixth pair. A seventh ability exceeding a rival's sixth is permitted since continuing from six cannot decrease the score.

### Sharpening the centered test

Use $4(\rho-1/2)/M$. At the rounded center choose the best six-vote lower bound. Use the same rival throughout the box. Write $F$ for its through-six score minus the incumbent with seventh ability $d$. Bound $F$ by [centered differentiation](../t4zc/README.md#direct-comparison-and-centered-bound), matching the incumbent's last ability to its sixth in the derivatives.

Let $G_A(h),G_B(h)$ denote the expected seventh gains at last ability $h$ for the two respective prefixes. For $j/12\le e/d\le(j+1)/12$, the full score difference is at least
$$
 F+G_A(d)-G_A((j+1)d/12)+G_B(jd/12).
$$
The correction depends on the box but adds no derivatives. For a given input $v$ and fixed $0\le r\le1$, $g(d,v)-g(rd,v)$ with $g(h,v)=(h-v)_+^2/h$ is nonnegative, nondecreasing in $d$, and nonincreasing in $v$. Where both terms are active its $d$ derivative is $(1-r)(1+v^2/(rd^2))$, and its $v$ derivative is $-2(1-v/d)+2(1-v/(rd))$. Else use the first term alone or zero. Use $g(0,v)=0$. Thus evaluate the difference at the lower endpoint of $d$ and upper endpoint of $v$, rounding the subtracted ability up and its gain up. Use the same endpoints for a lower bound on the rival gain with the ability rounded down. Mix at adverse probability endpoints and take the minimum correction over the twelve pieces. Every omitted path contributes nonnegatively, including a rival's sixth-vote copy followed by an active seventh vote.

## Coverage and replay

Use closed eighths $i\le8x\le i+1$, $j\le8z\le j+1$, $k\le8d\le k+1$. Take $j=4,5,6,7$, $k=2,3$ and $i=0,\ldots,k$. Start $y\in[1/2,1]$, $c\in[8/13,1]$ rounded down at the lower endpoint, $t\in[0,1]$. Intersect with $x\le d$, $y\le z\le c$. These are all 28 products. The two complementary $x$ ranges meet at $1/4$.

For $i=0,1$ use the [mode 1 subdivision rules](../v3promote/method.md#arithmetic-and-traversal). For $i=2,3$ use direct tests below depth 14, the first–sixth bound from depth 10, and the third–fifth bound from depth 8 with the same ratio refinements as mode 1. The centered test can use the seventh correction from depth 12 when $t_L<7/8$. Bisect the longest weighted side with weights $(3,4,8,8,3,3)$ for $(x,y,z,c,d,t)$, or the largest adverse centered term when available. Endpoints are shared. Both drivers use outward integer intervals at scale $2^{-26}$ with overflow traps and abort on unresolved limits.

| $i$ | Visits | Centered | Direct | Third–fifth | First–sixth | Depth |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 513,600 | 246,270 | 33 | 10,501 | 0 | 28 |
| 1 | 6,052,272 | 1,641,254 | 11 | 1,384,875 | 0 | 33 |
| 2 | 4,667,330 | 1,033,723 | 3 | 82,484 | 1,217,459 | 31 |
| 3 | 1,514,258 | 289,625 | 0 | 52,360 | 415,146 | 28 |
| **Total** | **12,747,460** | **3,210,872** | **47** | **1,530,220** | **1,632,605** | **33** |

Run `sh n7/q3up/run.sh` at the repository root. Append `i j k` for one product or `diagnostics` for the independent likelihood checks alone. These covered 320 rational profiles including 151 weakest openers and tested 960 third–fifth and 164 first–sixth lower bounds.
