# Exchanging the third and fourth voters

Let $M=a_7$, $t=M^2$ and measure abilities in units of $M$. Suppose
$$
 1/2<x<w<y<1,\quad 7/8\le w,\quad x<c<1,\quad 0<e<d\le1/2 .
$$
**The order $(x,y,w,1,c,d,e)$ strictly beats $(x,y,1,w,c,d,e)$.** This covers the upper range of $2463510,2563410,2564310$. The lower range is treated [separately](../q2third/README.md).

## First four ballots

All four votes use a signal. The absolute bias after two is $v\le3/4$ and after three is strictly below $7/8$. Divide the increase of $2\rho/M$ by $\delta=1-w$. Conditional on the history after two, put $X=v^2$, $u=tX$, $D_h=4-tu(h^2-X)/(1-u)$. The [exchange identity](../late_high/README.md#exchanging-votes-three-and-four) gives the through-four contribution
$$
 \frac12\left(1-\frac{X+(1-X)(1-u)/D_1}{w}
 -(1+w)\frac{4(1-u)}{D_1D_w}\right).
$$

For a box take $r$ an upper bound on $t(1-X)/(1-u)$, capped at one. This ratio increases in $t$ and decreases in $X$. Put $A=4-ru$. Replace both denominators $D_h$ by $A$ to get a lower bound. Write $F=X+(1-X)(1-u)/A$ and $L=4(1-u)/A^2$. Maximize $F/w+(1+w)L$ at a $w$ endpoint by convexity, at the least $t$ by monotonicity, and at the greatest $X$. For this last step, with $r$ fixed, $L_X\le0$ and
$$
 A^3(F_X+2L_X)
 \ge 32u(1-r)+r[20-(16+r)u-12(1-r)u^2+r(1-r)u^3]\ge0.
$$
The first inequality follows on replacing $t$ by one in the negative terms $-(t-u)(4-r)A-8t(4-2r+ru)$ after differentiation. The second uses $0\le u\le9/16$.

## Exact differences for the suffix

Write $\Delta$ for new minus old divided by $\delta$, and bars for means of the two endpoint values. For confirmation or dissent $i=\pm1$ on ballot three let $D(s,h)=2+ts(h-s)$, $V=(1+iv)/D(iv,1)$, $W=(w+iv)/D(iv,w)$. The corresponding old and new branch probabilities are $p,q$. Then
$$
 \Delta V=\frac{-2(1-u)}{D(iv,1)D(iv,w)},\quad
 \Delta p=\frac{iv[2-t(w+X)]}{4w}.
$$
For branch $k=\pm1$ on ballot four write $a,z$ for the two posterior magnitudes, and $P,Q$ for the branch probabilities. Direct subtraction gives
$$
 \Delta P=\frac k4\left(\Delta V[2+t(1-V^2-VW-W^2)]-\frac{V}{w}[2-t(w+V^2)]\right),
$$
$$
 \Delta D=t\{k[(V+W)/2+(w+1)\Delta V/2]-(V+W)\Delta V\},\qquad
 \Delta a=\frac{1+k\Delta V-(a+z)\Delta D/2}{[D(kV,w)+D(kW,1)]/2}.
$$
Intersect the two product expansions of $\Delta(pP)$. Initialize the [weighted recursion](../seven_first/high.cpp) after four votes with masses $pP,qQ$ and the signed tally relative to the current favorite. Divide the masses by their respective posterior magnitudes using $pD(kV,w)^2/(4w)$ and $qD(kW,1)^2/4$. These bounds [propagate to all children](../six_front/README.md), controlling probability changes even for arbitrarily weak sixth voters. The recursion adds each active mass times $(h-v)_+^2/(2h)$, with clipped probability and posterior secants on switches. It stops at a majority. Mix the resulting lower bounds with the ballot-two probabilities.

## Replay

Run `sh n7/q2swap/run.sh`. The [exhaustive verifier](verify.cpp) uses outward integer rounding on $2^{-24}$ with trapped overflow. Its eight panels $j\le16x\le j+1$ for $8\le j\le15$ include all other variables in the stated closed ranges and $0\le t\le1$. Intersect the ordering constraints and bisect at shared midpoints with longest weighted side in $(x,y,w,c,d,e,t)$ and weights $(4,6,6,4,3,1,3)$. Only a strictly positive bound or an empty intersection accepts a leaf. The run took 8,536,588 visits to depth 29. Independent [rational likelihood diagnostics](check.py) passed 320 checks of the normalized lower bound.
