# Secants for a large fourth ability

Use [the branch notation](certificate.md). A dot denotes rival minus incumbent divided by $\delta=1-b$. When $\delta$ is bounded away from zero, intersect any enclosure with its direct difference quotient. The [verifier](secant.cpp) compares $(b,c,1,d)$ to $(1,c,b,d)$.

## Fourth ballot

At common magnitude $v\le b$, the gain secant and branch secants are
$$
 \dot g=(1-v^2/b)/2,\qquad
 \dot p_+=-v[2-t(v^2+b)]/(4b),\qquad
 \dot K_i=2(1-tv^2)/[D_i(v,b)D_i(v,1)].
$$
They follow by subtraction. Only $m=3$ can have $v>b$ since the split output is at most $3/4$ and third dissent at most $1/2$. Then the incumbent stops immediately. Use $g_1(v)/\delta$ as a lower bound. A box crossing the boundary takes the minimum with this bound after clipping the active inputs to $b$.

## Propagation

For path weight $W$ in the incumbent, conditional child gains $A_\pm$ and confirmation probability $p$, the weighted secant of the child expectation is
$$
 Wp_0\dot A_+ + W(1-p_0)\dot A_- + W\dot p(A_{+,1}-A_{-,1}).
$$
Subscripts zero and one denote the incumbent and rival. Add $W\dot g$ on each live ballot, returning zero for already decided paths.

At ballot five apply [the fixed-ability recursion](../six_fourinc/README.md#remaining-gains). The needed weight-to-magnitude ratio after sign $i$ is $D_i(v,b)^2/(4b)$. This also covers vanishing dissent probabilities. If both fifth inputs force copying, increment the margin and skip to the [terminal calculation](terminal.md). At a possible clipping transition, use [shared interpolation](crossing.md).

## Direct alternative

The verifier may instead compare the actual sorted rival by [direct recursion](certificate.md) on the entire box. Let $S=2^{24}$ and $h=\lfloor S/23\rfloor$. For a lower bound on agreement improvement, compare with $\lfloor h(1-b_{\min})\rfloor/S$. For the split compare with $-\lfloor h(1-b_{\max})\rfloor/S$. Since the lower bounds are multiples of $1/S$ and comparisons are strict, either successful test suffices.
