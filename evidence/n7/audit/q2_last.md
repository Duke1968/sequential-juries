# The six strongest-third exclusions with weak voters last

The two certificates cover disjoint rank patterns with a shared ability boundary at $w=7/8$. No local mathematical or implementation defect found. Full traversal evidence is distinguished from the exact checks below.

## Coverage

Set $M=a_7$, normalize abilities by $M$ and write $t=M^2$. In [two_weak](../positions/two_weak.md#from-96-to-six) isolate $A=(x,y,1,w,c,d,e)$ with $0<e<d\le1/2<x,y,w,c<1$. Scanning all permutations with strongest third and suffix ending in ranks 1,0 gives 24 words. Twelve with $x>y$ go to [q2open](../q2open/README.md), three with $x<y<w$ and $x<c$ go to [q2top](../q2top/README.md). Three with $x<y$, $c<\min(x,w)$ remain, namely 3465210, 3564210, 4563210. The six treated here satisfy $y>\max(x,w)$ and $c>\min(x,w)$.

| Mode | Ranks | $1/2<w\le7/8$ | $7/8\le w<1$ |
|---|---|---|---|
| 0, $x<w$ | 2463510, 2563410, 2564310 | [low](../q2third/low.cpp) | [exchange](../q2swap/verify.cpp) |
| 1, $w<x$ | 3462510, 3562410, 4562310 | [low](../q2third/low.cpp) | [rotation or centered](../q2third/high.cpp) |

Both alternatives cover the common endpoint. The high intervals include $1/2$ for enclosure, but ability $1/2$ counts as weak. These exclusions allow copying and require no deletion argument. The preceding rank reductions belong to the global assembly. The only position input used to reject a box here is [third_halves](../third_halves/README.md), requiring $\max(y,c)>2/3$ for an optimum.

## Centered comparisons

Use $F=4(\rho-1/2)/M$. At input magnitude $v$, ability $h$ and relative vote sign $i=\pm1$ put
$$
 D(u,h)=2+tu(h-u),\qquad K_i=(h+iv)/D(iv,h),\qquad P_i=(h+iv)D(iv,h)/(4h).
$$
When active these give the next magnitude and mass fraction. The gain in $F$ is $g_h(v)=(h-v)_+^2/h$. At $v\ge h$ the vote copies the favorite with unchanged magnitude. At equality the opposite vote has zero probability and the formulas join continuously. After $k$ ballots with signed favorite lead $m$, retain a continuation only if $k+|m|<8$. The next lead is $1+im$. Thus an initial $x$ plus the live weighted gains gives the exact score. This is [q2open/verify.cpp](../q2open/verify.cpp) lines 19–32. Zero ability represents zero continuation gains when all remaining abilities vanish.

[Old](../q2open/old.hpp) lines 8–54 and [Tree](../u7xy/verify.cpp) lines 5–46 compute derivatives of $F-1$. At $X=v^2$, $u=tX$, $k=t(h^2-X)/(1-u)$, $D_h=4-ku$, the active conditional squared-magnitude increment is
$$
 J_h(X)=\sum_i P_iK_i^2-X=(h^2-X)(1-u)/D_h.
$$
Old uses active second and third voters. In the incumbent $x/2<y$ and the third voter is strongest. In the rotation the bounds below imply activity. For fourth ability $W$ and third output $Z_3$ the through-four score minus 1 is
$$
 W-1+\frac{x^2/4+J_y(x^2/4)+E J_{h_3}(Z_2^2)-E(Z_3-W)_+^2}{W}.
$$
The last correction is essential when the fourth copies. Its derivatives in $Z_3,W$ after division are $-2p,p(2+p)$, $p=(Z_3-W)_+/W$. Lines 12–21 add [Engine](../u3weak/verify.cpp) from the fifth onward with unchanged magnitude and lead $1+m$, so a stronger fifth may still observe. Its direct fourth-ability derivative is zero on that branch, leaving just the correction partial. For a box crossing the seam take the hull of active and copy branch enclosures. For each rival, second ability at least $1/2$ suffices on the entire box. Third may copy and Tree drops that increment and advances on confirmation. Fourth has ability 1.

On active pieces the derivatives used for increments in both trees are
$$
 J_{h,X}=(1-u)\big[k(k-u)/D_h^2-(1+k)/D_h\big],\quad
 \partial_h J_h=8h(1-u)/D_h^2,\quad
 J_{h,t}=-2(h^2-X)X(2-k)/D_h^2.
$$
For $P_+A+(1-P_+)B$ the derivative adds $\partial P_+(A-B)$ to the weighted downstream derivatives, using $\partial K_\pm$ for the new input. [q2_last.py](q2_last.py) differentiates all three rational expressions independently. Engine lines 16–58 handles the suffix with $g_{h,v}=-2f$, $\partial_hg=f(2-f)$, $f=(1-v/h)_+$. At zero terminal ability the bounds $0\le f\le1$ suffice by continuity of the gain. When a copy leaves some stronger voter, it retains the continuation unless the quota is met. Crossing branches are clipped to their respective domains and joined by a hull. On a line segment the score is continuous and piecewise rational with finitely many switches. A segment lying in a threshold face may use the copy formula. Thus bounds for the derivative along each piece integrate across switches. Zero-width coordinates do not require differentiability.

In [qopen::test](../q2open/verify.cpp) lines 33–65 sort the four high labels at the floored box center $p$, with ties broken by index. For each of four choices of fifth, keep the remaining three in center order before 1. These are fixed permutations even if ranks cross elsewhere in the box. For score difference $G$ the test is
$$
 G(p)_{\rm lo}+\sum_j[(Q_j-p_j)\partial_jG(Q)]_{\rm lo}>0 .
$$
The point scores both use $F$, so the omitted constant in the derivative trees is immaterial. Incumbent derivative slots are $0,1,3,4,5,e,t$. Rival slots $0,1,2,4$ are permuted to their ability labels with $5,e,t$ unchanged. The unit fourth is fixed. Every slot is filled and each centered interval contains zero. A failed positive midpoint advantage can suggest a split along the largest adverse contribution. It never certifies a leaf. Neither the [q2open](../q2open/verify.cpp) opening exchange nor its rank assumptions are invoked.

### Final-pair bound for $d\le1/16$

Replace the incumbent's $d,e$ by $1/16,1/16$ and drop both rival gains. To verify [last-pair monotonicity](../sorted_three/pair.md), on a live 3–2 history with magnitude $v$ let $\sigma$ denote the sixth sign creating a tie. The remaining gain is $g_d(v)+P_\sigma g_e(K_\sigma)$ on $v<d$ and zero otherwise. For $u=v/d$, $T=td^2$,
$$
 B_\sigma=P_\sigma\partial_d K_\sigma
 =\frac{(1+\sigma u)(1-Tu^2)}{2D(\sigma v,d)} .
$$
Then $B_+\le(1+u)/4$ and $B_-\le(1-u^2)/4$ since $(1+u)D(-v,d)-2(1-Tu^2)=u[2-T(1+u^2)]\ge0$. The base derivative is $1-u^2$. Dissent probability increases in $d$, and the cost from the last gain is at most $2B_-$. For confirmation $K_+\ge v$, $1-K_+/d=(1-u)(1+Tu)/D(v,d)\le(1-u^2)/2$. The total derivative cost is bounded by
$$
 u(1-u)^2/2+(1+u)(1-u^2)/4=(1-u^2)/2-(1-u)^3/4.
$$
Thus raising $d$ helps weakly and then raising $e$ helps by the last gain. The join at $v=d$ has zero extra gain. In the centered comparison both changed coordinates are constant, so their displacement terms vanish. This stronger test is used only when the whole box has $d_{\rm hi}\le1/16$.

## Mode 1, $w\ge7/8$

[high.cpp](../q2third/high.cpp) lines 4–11 compares $(w,x,y,1,c,d,e)$ by linearly interpolating the first four abilities at fixed $M$. The respective containing intervals are $[w_L,x_U],[x_L,y_U],[y_L,1],[w_L,1]$. All lower endpoints are at least $7/8$ after trimming. The first three posterior magnitudes are at most $1/2,3/4,7/8$ because active confirmations are at most $(h+v)/2$ and dissents at most $h/2$. Thus the Old recursion applies throughout, even though the largest normalized intermediate coordinate need not equal 1. Differentiating in interpolation parameter $s$ gives
$$
 F'=(x-w)(F_4-F_1)+(y-x)(F_4-F_2)+(1-y)(F_4-F_3)
 \ge(1-w)\big[(F_4)_L-\max_{i<4}(F_i)_U\big].
$$
The bracket must be strictly positive. Strict abilities give $w<1$, even on a box containing 1.

If $d_{\rm hi}\le1/256$, setting both terminal abilities to zero is exact along the segment. After split votes the input to the second was at least $1/4$, so dissent gives at most $(3/4)/(2-5/16)=4/9$. Then $Z_3\le13/18$, $Z_4\le31/36$. After agreement the only live paths contain dissent at three or four, giving $Z_4\le3/4$. Thus $c\ge7/8>Z_4$ and either fifth output is at least $(7/8-31/36)/2=1/144>1/256$. No terminal observation is possible. The tiny-pair rotation does not require any estimate for a derivative at zero ability.

## Mode 0, $w\ge7/8$

[Flip::margin](../q2swap/verify.cpp) lines 5–40 compares $(x,y,w,1,c,d,e)$ with $A$ using units $2\rho/M$ and $\Delta$ denoting new minus old divided by $\delta=1-w$. Conditional on the sign $j$ at two, both paths start at the same $v=K_j(x/2,y)\le3/4$. Third and fourth are active through equality, by the same bounds as for rotation. Put $X=v^2$, $u=tX$. From
$$
 J_1(X)-J_w(X)=(1-w^2)\frac{4(1-u)}{D_1D_w}
$$
the conditional through-four contribution is
$$
 \frac12\left[1-\frac{X+J_1(X)}w-(1+w)\frac{4(1-u)}{D_1D_w}\right].
$$

### Corner bound

In lines 13–17, $r$ encloses the maximum of $t(1-X)/(1-tX)$ by upper $t$ and lower $X$, capped at 1. Fix the exact such maximum. Then $A=4-ru\le D_1,D_w$, so a lower bound results by subtracting $F/w+(1+w)L$ where $F=X+(1-X)(1-u)/A$, $L=4(1-u)/A^2$. This expression is convex in $w$ and nonincreasing in $t$ since $F_t=-X(1-X)(4-r)/A^2$ and $L_t=-4X(4-2r+ru)/A^3$. Also $L_X\le0$ and $w(1+w)\le2$, so to maximize at upper $X$ it suffices to have $F_X+2L_X\ge0$. Multiplying by $A^3$ gives
$$
 A^3-(1-u)A^2-(t-u)(4-r)A-8t(4-2r+ru).
$$
Replacing $t$ by 1 at fixed $u$ lowers this to
$$
 32u(1-r)+r[20-(16+r)u-12(1-r)u^2+r(1-r)u^3]\ge0
$$
by $20-17(9/16)-12(9/16)^2>0$. Consequently the code can use the lower $t$, upper $X$ and both $w$ endpoints with the same $r$ interval.

### Signs and secants

Write $V,W$ for the old and new third magnitudes after sign $i$, $p,q$ for their conditional probabilities, and $a,z,P,Q$ for the analogous fourth magnitudes and probabilities at sign $k$. Bars denote the arithmetic mean of two endpoint values. Direct rational subtraction, checked symbolically, gives
$$
 \Delta V=\frac{-2(1-tX)}{D(iv,1)D(iv,w)},\qquad
 \Delta p=\frac{iv[2-t(w+X)]}{4w},
$$
$$
 \Delta P=\frac k4\left\{\Delta V[2+t(1-V^2-VW-W^2)]-\frac Vw[2-t(w+V^2)]\right\},
$$
$$
 \Delta D=t[k(\bar V+\bar w\Delta V)-(V+W)\Delta V],\qquad
 \Delta a=\frac{1+k\Delta V-\bar a\Delta D}{[D(kV,w)+D(kW,1)]/2},
$$
where $\bar V=(V+W)/2$, $\bar w=(w+1)/2$, $\bar a=(a+z)/2$. The code stores $\Delta P/k$ before the $k$ loop. It intersects $\Delta p\,P+q\Delta P$ with $\Delta p\,Q+p\Delta P$. The favorite lead $m=1+k(1+i(1+j))$ has multiplicities $4:1,2:3,-2:1,0:3$. Only $m=4$ stops after four. Final mixing uses the unchanged second sign probabilities and the adverse endpoint for a lower affine combination.

### Suffix bounds down to zero ability

The only [Weighted::go](../seven_first/high.cpp) lines 32–65 calls start at index 2, with suffix entries $c,d,e$ and flag high false. Earlier indices and special fourth corrections in that class are unreachable. Each endpoint mass $R$ at magnitude $v$ satisfies $R\le Jv$ starting from $J=pD(kV,w)^2/(4w)$ or $qD(kW,1)^2/4$ since $P_i/K_i=D(iv,h)^2/(4h)$. Confirmation cannot decrease magnitude. Dissent preserves the same bound since $vD(-v,h)^2/(4h)\le1$ on $v\le h$. Copy preserves it too.

At each continuation use $\gamma_h(v)=(h-v)_+^2/(2h)$. If $h=0$ take zero gain. [six_front](../six_front/verify.cpp) lines 20–45 computes its negative secant between $u\le v$ as 0 for $h\le u$, $(2h-u-v)/(2h)$ for $h\ge v$ and $(h-u)^2/[2h(v-u)]$ otherwise. This is the average of $(1-x/h)_+$, decreasing in either input and increasing in ability. Intersect the two product rules for the weighted gain. For a common copy advance the lead and leave magnitude and mass unchanged. At the seventh vote only the gain matters. A stopping test precedes every tail lookup, including after seventh copy.

For crossing paths clip inputs at $h$ to get $U,V$. The probability secant on active inputs is $[2+t(h^2-U^2-UV-V^2)]/(4h)$, between 0 and $3/(4h)$. The clipping fraction lies in $[0,1]$. For either endpoint, mass times this effective slope is at most $3J/4$. When the larger input $v$ exceeds $h>u$, this uses $v(h-u)\le h(v-u)$. This bound permits $h_{\rm lo}=0$ without dividing by that endpoint. Multiplying by the input rate gives bounds on $R\Delta P_+$ for both old and new masses. Intersect the two product rules for each outgoing mass.

For magnitude, the active secant has sign $i$ and absolute value
$$
 \frac{1-t\bar K_i[h-i(U+V)]}{[D(iU,h)+D(iV,h)]/2}.
$$
For dissent the derivative sign follows from $2-2th^2+t(h-U)^2\ge0$. For confirmation $2-th^2+2thU+tU^2>0$. Across copy the code takes the hull with slope 1 for confirmation, 0 for dissent, preserving excess input only on confirmation. Direct differences divided by $\delta$ narrow these boxes only if $\delta_{\rm lo}>0$. The algebraic bounds therefore also cover arbitrarily small $1-w$.

## Domain and arithmetic verification

* [low.cpp](../q2third/low.cpp) lines 7–46 starts from $x,y,c\in[1/2,1]$, $w\in[j/8,(j+1)/8]$ for $j=4,5,6$, $t\in[0,1]$. The two $d$ slabs meet at $1/16$, with $e$ extending from 0 to each slab's upper endpoint. Propagate $z\le g\le y$, $z\le c$ with $(z,g)=(x,w)$ in mode 0 and $(w,x)$ in mode 1. Intersect $e\le d$. The integer runner-up test uses $\lfloor2S/3\rfloor$. In [high.cpp](../q2third/high.cpp) lines 13–52 use mode 1, $w\in[7/8,1]$ and successive $d$ cuts $0,1/256,1/64,1/16,1/2$. The high driver's maximum test references $x,w,c$ instead of $y,c$ but can never reject a nonempty box since $w\ge7/8$. Rotation is tried before centering. Centering starts at depth 3. The weights $(8,8,8,6,3,2,4)$ on $(x,y,w,c,d,e,t)$ apply absent a derivative split. Depth 59 or visits beyond 6 million low or 2.5 million high are fatal.
* [q2swap/verify.cpp](../q2swap/verify.cpp) lines 41–68 uses $x\in[j/16,(j+1)/16]$ for $8\le j\le15$, $y,w\in[7/8,1]$, $c\in[1/2,1]$, $d,e\in[0,1/2]$, $t\in[0,1]$. Two passes enforce $e\le d$, $x\le c$, $x\le w\le y$. Weights are $(4,6,6,4,3,1,3)$. Depth over 54 or visits beyond 14 million abort. In all drivers, interval intersections contract only necessary inequalities, the floor midpoint belongs to both children, and unresolved width one at the splitting coordinate is fatal. Acceptance needs strict positivity or valid pruning.
* q2third uses signed 64-bit integers at $S=2^{26}$ through [early_two](../early_two/verify.cpp), [six_positions](../six_positions/bounds.cpp) and [t4zc](../t4zc/verify.cpp). The nonnegative $K_\pm,P_+,g$ bounds reverse denominator rounding as required. Confirmation magnitude increases in input and ability, decreases in $t$. Dissent increases in ability and $t$, decreases in input. Confirmation probability increases in input and $t$, decreases in ability. These signs justify endpoint evaluation, with probability capped at one. The affine mixture chooses its probability endpoint according to the two child bounds.
* q2swap uses $S=2^{24}$ through [five_positions](../five_positions/fifth.cpp) lines 5–52. Negative numerators with remainder lose one from integer truncation to get floor. Both libraries negate floors for ceilings, take four product corners, and choose the adverse denominator according to numerator sign. Strictly positive denominators are guarded, zero gains handled before division. The limit $t=0$ enters only via continuous formulas. Signed arithmetic safety relies on successful compilation and replay with trapped signed overflow. No proof test uses floating-point rounding.

## Evidence

Both project gates passed. Run `.venv/bin/python3 -B n7/audit/q2_last.py tmp/n7/independent_audit --archive-only` from the workspace root. This checked 29 files against `initial/baseline.zip`, SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`. The independent algebra and rank enumeration passed. Comparing the actual C++ kernels with a rational two-state likelihood recursion gave

- 280 centered wins with all 1,400 original and rival component secants enclosed, including fourth-copy boundaries. On 200 boxes a single rival's first five votes beat the raised incumbent at both endpoints.
- 112 integrated rotation comparisons, including 26 instances verifying that both terminal gains vanished for both orders.
- 84 swaps, including 12 constructed fifth thresholds, 24 sixth, 24 seventh and 24 tiny final pairs. Tests approach $w=1$ within $10^{-10}$.

These diagnostics do not replace either exhaustive traversal. At this review the central `full01` transcripts for these two jobs were pending. Omit `--archive-only` once available to verify driver and transcript hashes, successful exits, exact labels, distinct panel coverage and counts. Expected targets from the source reports are ten q2third panels with 4,118,079 visits to depth 28, and eight q2swap panels with 8,536,588 visits to depth 29. The global conclusion remains conditional on those checks and the preceding position reductions.
