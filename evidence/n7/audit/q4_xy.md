# Two high opening voters, four weak voters

[Statement](../q4xy/README.md) and [source](../q4xy/verify.cpp). Write $t=M^2$ and measure all abilities and biases in units of $M$. The hypothesized optimum is $(x,y,z,1,c,d,e)$ with $x,y>1/2$ and the other four at most half.

## Reductions

Deleting any inactive voter would give an optimal six-list. Deleting before the strongest leaves it third with a weak successor, violating [six_wtail](../six_wtail/README.md). Deleting later leaves it fourth with the third voter weaker than the second, violating [six_positions](../six_positions/README.md). Thus [opening order](../seven_fourinc/README.md) applies. The [ten-opening result](../positions/threshold.md) rules out $y\le8/13$, as the third voter would have to be $y$. The [suffix theorem](../suffix_half/README.md) permits a maximizing continuation with $e<\min(c,d)$. On agreement the opening bias exceeds that on a split, so informativeness forces $z>K(-x/2,y)\ge y/4>1/8$.

## Common baseline

Take the expected normalized terminal surplus after $(x,y,1)$ as baseline. Up to voter four there is no prior stop. The unit voter's conditional excess is $(1+B)/4$ given squared incoming bias $B$. Put $H_h(B)=B+(h^2-B)_+(1-tB)/(4-ktB)$, $k=t(h^2-B)/(1-tB)$ when active.

* Original. Since $z\le1/2$, $4k\le1$ follows from $1-4tz^2+3tB\ge0$. Thus through four the excess over baseline is at most $(z^2-B)_+(1-tB)/(16-tB)$. It decreases in $B,t$.
* Rival. Sort $z,c,d$ as $w\ge p\ge q$. For $(w,x,y,1,p,q,e)$ put $X=w^2/4$, $m_h=H'_h(0)$ and $Y=X(m_x+9tX/64)$. The [curvature formula](../moment/README.md) gives $H''_h\ge9t/32$ on the active part since $k^3-8k\ge-7$. Hence $H_x(X)\ge x^2/4+Y$. Every output of $x$ has magnitude at most $x\le y$, so integration up to the lower bound stays in the active region of $y$. Jensen and integration give the lower excess $Y[m_y+9t(x^2/2+Y)/64]/4$. Dropping the seventh gain can only decrease it.

## Exit and interval review

Fourth confirmation leaves magnitude at least half, freezing the tail. After dissent use the new favorite's count minus the opponent's. It is zero on an opening split, and $-2$ or $2$ on opening agreement according as voter three confirmed or dissented. At zero either fifth vote keeps six live, then only sixth dissent keeps seven live. At nonzero lead the trailer must take five and six, hence sixth confirmation follows a surviving fifth vote. This explains both signed masks, and the two different seventh-gain weights. An impossible dissent has zero mass. Increasing only the last ability to $\min(c,d)$ raises its gain.

The integer probability is increasing in bias and scale and decreasing in ability. The two output magnitudes use opposite scale endpoints. At copying the confirmation magnitude is the input, the dissent placeholder zero. The mixed expectations take the endpoint selected by the sign of the difference of the **bounds**. The slope polynomial decreases on $[0,1]$, so evaluating at the rounded-up argument and rounding the positive square down is safe. With $S=2^{26}$, active dissent has denominator at least $2(h-v)$ in grid units since $2-v(h+v)\ge2(h-v)$ on $0\le v\le h\le1$ before scaling. Upward rounding the product preserves the integer bound. All output endpoints stay in $[0,S]$. Each weak gain is at most $S/8$, mixed tail bounds below $S$, and the endpoint products including upward offsets are below $32S^2<2^{63}$. Recursive cuts preserve the union, enforcing $x\le y$, one of both $c,d$ orders and the weak lower bound on $z$. No product relies on an empty root. The test requires strict separation.

[Independent check](q4_xy.py) verifies ten identities and 540 integrated terminal comparisons on 270 freshly compiled boxes, including $z=K(-x/2,y)$, $c=d$, both scale endpoints and $z=1/2$. These probes supplement the complete traversal of $2\times4\times3$ products, 8,856,910 visits, 4,425,317 accepted leaves, maximum depth 37 in full01. Earlier results above retain their separate audit obligations.
