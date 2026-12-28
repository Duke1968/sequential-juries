# A sharp condition fixing the three largest ratios

The [extension to $C\ge13/8$](../positions/threshold.md#2-tie-threshold-and-second-ability) proves the same criterion by adjusting the slope and the large-gap estimate.

**Theorem.** Set $p=a_6$, $C=a_7/p\ge7/4$, $H=a_5/p$, $Q=a_4/p$. Fix $C,H,Q$ with $0<Q<H<1$. The following are equivalent.

1. For every admissible scale $p$ and all $0<a_1<a_2<a_3<Qp$, the maximizing orders are exactly the six permutations with prefix $3456$.
2. $8C\ge4+2H+17Q$.

Thus the boundary in physical units is $8a_7=4a_6+2a_5+17a_4$. This is a **uniform** statement. Failure of the inequality gives some profiles outside the six-way tie. It says nothing conclusive about a particular such profile. The proof uses the [opening theorem](../positions/openings.md) and a further rational certificate.

## 1. The relevant histories

Use $t=p^2$ and the [normalized score and notation](fourth_below.md). By the opening theorem, every optimum starts $x,y,1,C$ with $x<y$. Assume (2). If $y=H$, the magnitude after $C$ is at least
$$
 (C-1/2-H/4-Q/8)/2\ge Q.
$$
Every suffix voter copies, so the [four-informative-voter theorem](../opening/README.md) forces $x=Q$. All six suffixes tie.

Otherwise $x<y\le Q$. Put $\delta=H-Q$. After $C$ every magnitude is at least
$$
 i=(C-1/2-3Q/8)/2\ge Q+\delta/8 .
$$
As in [the fourth-ability proof](fourth_below.md), we may assume $H>i$. Only $H$ can initiate further learning. Compare with $Q,H,1,C$ through the fourth vote.

## 2. Small gap

Suppose $\delta\le Q/16$. On a nonunanimous triple the magnitude is at most $1/2+Q/4$. After $C$ it is therefore at least $i+Q/16>H$. Unanimity followed by confirmation ends the election. On unanimity followed by dissent only $H$ can act informatively.
Any preceding suffix copies support the former trailer. The original leader still has three votes, so dissent by $H$ ends the election. Confirmation leaves magnitude at least $Q$, precluding any further gain. With incoming magnitude $u$ before $C$, write $D=2-tu(C+u)$ and $k=(C-u)/D$. The conditional suffix contribution, including the probability of dissent by $C$, is at most
$$
 kD^2\frac{(H-k)_+^2}{4H}\le\delta^2
$$
since $D\le2$ and a positive term requires $Q<k<H$.

The moment increase through $C$ exceeds $\delta^2$. Indeed first raise $y$ to $H$, then $x$ to $Q$. The latter cannot hurt. For the former the [second-coordinate calculation](../sixend/README.md#1-value-through-five-observations) gives, for squared ability $Y$,
$$
 \partial_Y F\ge(3-t)(1-t/4)/16-t(1+9/16)/32>.13
$$
using $t\le1/3$ here. To see this directly, condition on the opener and let $U,m$ be the two posterior magnitudes after voter two, $P$ the probability of $U$. Differentiate the average of the unit-voter moment at $U^2,m^2$. Both magnitudes increase. Their moment slopes lie in $[(3-t)/4,(3+tU^2)/4]$. The derivative of the average of $U^2,m^2$ is at least $(1-t/4)/4$. The only adverse term comes from $P_Y<0$, with $|P_Y|(U^2-m^2)\le1/8$ and $U\le3/4$. These give the displayed bound. Thus the increase exceeds $.13(H^2-Q^2)>\delta^2$.

## 3. Larger gap

For $H>17Q/16$ we have $Q<16/17$. Use the same [unrestricted upper comparison](fourth_below.md#2-bounding-the-unrestricted-sequence) with $Q,Q,1,C,H,Q,Q$. To lower $C$ after raising the weaker voters, the derivative bound there requires $C\ge1+u$. We enforce this on each box.

For $Q\in[q,r],H\in[b,B],t\in[s,T]$ make the replacements in order
$$
 b\leftarrow\max(b,17q/16,5/8-3r/16),\qquad
 c=\max(7/4,(4+2b+17q)/8),\qquad T\leftarrow\min(T,1/c^2).
$$
Discard $b>B$ or $s>T$. Require $c\ge3/2+3r/8$ and strict separation between the following bounds.

* The lower bound is the moment after $q,b,1$ at $T$.
* The upper bound is the unrestricted score with $r,r,1,c,B,r,r$ at $s$.

Indeed $u\le1/2+3r/8$, and $C\ge c$. Both evaluations use [exact posterior recursion](fourth_below.py). The [certificate](joint.py) starts with $[0,16/17]\times[0,1]\times[0,16/49]$ and bisects undecided boxes along the widest coordinate weighted by $(2,1,1)$. It accepts 6,251 rational boxes, maximum depth 22. This excludes the remaining cases.

## 4. Sharpness and the two projections

If (2) fails, send $p$ to zero and the three weakest normalized abilities to $Q$ from below in strict order, keeping $C,H,Q$ fixed. On $+++-$ under $3456$ the limiting magnitude is
$$
 (C-1/2-H/4-Q/8)/2<Q .
$$
The weakest voter's confirmation still leaves magnitude strictly below $Q$ at the limit. Both remaining abilities can therefore act on that live 3–2 history at sufficiently close admissible profiles. By [strict last-pair dominance](../suffix/README.md), $\rho(3456021)>\rho(3456012)$ there.

Taking the supremum over $Q<H$ recovers $8C\ge4+19H$. Taking it over $Q<H<1$ at fixed $Q$ recovers $8C\ge6+17Q$. Equality is sufficient in each case. The [independent scan](joint_scan.py) includes the lower interval in its boundary and strict-witness tests.
