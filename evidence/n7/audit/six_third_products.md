# Third place on six ballots

[Parser](six_third_products.py), no-argument drivers. Targets from published tables, pending fresh transcript comparison. Standalone checks use synthetic receipts, exact cut cells and 120 rank assignments. All 15 auxiliary markers independently reproduced. See [opening comparisons](six_third.md) and [tail comparisons](six_tail.md) for leaf mathematics.

| Job under six_ | Roots | Visits expected | Coverage |
|---|---:|---:|---|
| weakop | 12 | 229534612 | [Swap](../six_weakop/swap.cpp) 4 histories or ranges, [direct](../six_weakop/direct.cpp) $3\times2$, [mid](../six_weakop/mid.cpp) 2. Joint inner split-depth 4 excluded. |
| third_inc | 8 | 82228838 | [Decreasing](../six_third_inc/verify.cpp) $w$ quarters × tail orientation. No fourth secant below $1/4$. |
| thirdw | 4 | 248536385 | [Orientation](../six_thirdw/verify.cpp) × larger opener below/above half. Require $w\ge K(-U,1)\ge1/8$, else copier. |
| wtail | 10 | 767809888 | [Copy](../six_wtail/copy.cpp), two [high](../six_wtail/high.cpp) margins, [direct](../six_wtail/direct.cpp) $3\times2+1$. |
| thirdx | 10 | 323537586 | [Six](../six_thirdx/verify.cpp) for $x<d$, four [higher](../six_thirdx/higher.cpp) quarters for $d<x<c$. |
| tail12 | 8 | 117584528 | $d$ quarters × two [chains](../six_tail12/third.cpp). Difference cumulative counts separately. $c\le R$ includes ties. |

**Contractions.** Position requires $2y>x$ and a nonmaximum above $8/13$. Raise a sole possible qualifying slot, retaining all candidates otherwise. Weakop uses the tail maximum, floor $1/4$ in mid. Smaller tails copy. Thirdw uses $U_H,t_L$ for the lower dissent bound. Wtail copy contracts $d\le\min(x,c)$, $x\le y$, $s\le c\le q$, $d\ge K(-s,c)$. These two nonlinear reductions can discard children before counting. Require $2L\le N+1$ where reported.

**Full trees elsewhere.** Ordered endpoint propagation preserves both child witnesses. Weakop uses $\lfloor x_L/2\rfloor$ but a successful $y$ split advances at least one grid unit. In [tail12](../six_tail12/verify.cpp) 132–141 stale $y_L$ may trail new $d_L$. Still $d_L\le\lfloor(y_L+y_H)/2\rfloor$ initially and after splitting $c,d$, since their previous upper bounds are $\le y_H$ and refreshed $y_L$ reaches previous $d_L$. Thus both $y$ children survive. Dually in wtail direct $c\le w\le d$, after lowering $d_H$ the refreshed $c_H$ is at most old $d_H$ and $c_L\le d_L$, so the $c$ midpoint respects new $w_H$. Require odd $N$ and $2L=N+1$ where reported. No empty roots.
