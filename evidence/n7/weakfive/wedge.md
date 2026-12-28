# An analytical ADO region depending on the three leading abilities

**Theorem.** On the full strict seven-ability domain, assume
$$
 a_7\ge 2a_6,\qquad 8a_7\ge4a_6+17a_5. \tag{A}
$$
Every optimum starts $3456$ in zero-based ranks. The descending completion $210$ is optimal. The complete tie rule is in §5. In particular $a_5/a_6\le12/17$ suffices at $a_7/a_6=2$.

Use the [gain identity and copying convention](../opening/README.md). Divide abilities and bias magnitudes by $p=a_6$. Put
$$
 C=a_7/p,\qquad t=p^2<1/C^2,\qquad h=\max(a_5/p,12/17).
$$
Thus $C\ge1/2+17h/8$. For $C\ge5/2$ the [analytical opening theorem](../between/README.md) already forces $3456$, so only §§3 (split bound) and 5 are needed. Otherwise
$$
 12/17\le h\le16/17,\qquad h/C\le32/85 .
$$
Decimals denote rationals. Call the voter of normalized ability one the unit voter.

For prior $v$ toward a proposed vote of ability $w>|v|$, the probability and posterior magnitude are
$$
 P(v,w)=\frac{(w+v)D(v,w)}{4w},\qquad K(v,w)=\frac{w+v}{D(v,w)},\qquad D(v,w)=2+tv(w-v).
$$
At a copy retain the bias. The normalized conditional gain at magnitude $v\ge0$ is $g(w,v)=(w-v)_+^2/(4w)$.

By the analytical [early](../late/early.md) and [late](../late/README.md) exclusions, $C$ acts third or fourth. With $u$ the magnitude just before $C$, write
$$
 4C[(\rho-1/2)/p-C/4]=F+R,\qquad F=\mathbb E u^2 .
$$
Here $R$ counts all subsequent gains in these units. Only dissent by $C$ contributes, since confirmation leaves magnitude at least $C/2\ge1$. After dissent write
$$
 k=K(-u,C),\qquad W=4CP(-u,C)=(C-u)D(-u,C)\le4k.
$$
Conditional on any history before $C$, the contribution to $R$ is $W$ times expected remaining normalized gain. With $l$ voters of ability at most $b$ the [unstopped bound](../late/early.md) gives zero at $k\ge b$, otherwise at most
$$
 b^2 f_l(k/b),\qquad f_l(s)=s(1-s)[2-(3/4)^{l-1}(1+s)] .
$$
In particular $f_3(s)\le(7/8)(1-s)$ and $f_4(s)\le(6/5)(1-s)$. From any prior the unweighted remaining gain is at most $b[1/2-(3/4)^{l-1}/4]$. The [moment theorem](../moment/README.md) and [observation monotonicity](../opening/README.md) uniquely maximize $F$ by starting $3456$ when $C$ acts fourth. Denote this moment by $F_*$.

## 1. Excluding third place

If the unit voter precedes $C$, then $u\le1/2+h/4$ and $k\ge15h/16$. With $b\le h$ the largest remaining ability, $R\le .075 b^2$. Prepending $b$ to the two voters before $C$ increases $F$ by at least $(3-t)^2 b^2/64>.118 b^2$ by [Jensen's inequality twice](../third/README.md).

Otherwise $u\le3h/4$, giving $k\ge a=1/4+11h/16$. Moving the unit voter immediately before $C$ increases $F$ by at least
$$
 (1-9h^2/16)(1-9th^2/16)^2/4>.211(1-9h^2/16).
$$
This follows from the [one-step moment increment](../moment/README.md) with denominator bounded by four and $th^2<(32/85)^2$.

Bound $R$ by [unstopped observation at zero scale](../third/README.md). Raise the other three remaining abilities to $h$ and retain their order relative to one. For this enlarged list the gain $G(v)$ at zero scale is convex and vanishes above one, so $vG(v)$ decreases weakly for $v\ge1/2$. Thus $R\le4aG(a)$.

Suppose $j$ of the three precede one. If $a\ge h$ they copy and we may allow all three after one, taking $j=0$. Otherwise follow confirmations up to the unit voter, writing
$$
 s_i=h-(h-a)2^{-i},\quad \delta_i=h-s_i,\quad
 (\lambda_0,\lambda_1,\lambda_2,\lambda_3)=(23/32,5/8,1/2,0).
$$
Then
$$
 R\le\sum_{i<j}\delta_i(\delta_i+\lambda_i)
       +s_j(1-s_j)(1-s_j+\lambda_j h). \tag{1}
$$
Indeed the earlier voter at $s_i$ contributes its own gain plus at most $\lambda_i/2$ after dissent, of probability $\delta_i/(2h)$, using $a\le h$ in these terms. The unit voter leaves $(1+s_j)/2\ge h$ on confirmation. On dissent at most $\lambda_j h/2$ remains. Drop the probabilities of preceding confirmations and use $a\le s_j$.

For $j=0$ bound (1) by
$$
 .78[(25/34)^2+(1-50/34)a]
$$
using the tangent at $25/34$ and $1-a+23h/32=3/4+h/32$. For $j>0$ use $4/5\le h\le16/17$ and replace $s_j(1-s_j)$ by its tangent $.64-.6s_j$. Both remaining factors are positive decreasing affine functions of $h$. Thus these bounds are convex while the moment lower bound is concave. Substitution at the two endpoints in each case gives margins above $.00004$ for $j=0$ and $.012$ for $j=1,2,3$.

## 2. The unit voter cannot act after fourth place

Write the triple before $C$ as $x,y,z\le h$ and put $\ell=\min(x,y,z)=rh$. Sort it and replace its smallest member by one, sorting again. By the [sorted moment slopes](../sixend/README.md) all three derivatives in the ordered squared coordinates exceed $.118$. The third exceeds $(1-9th^2/16)/4>.229$ since the preceding magnitude is at most $3h/4$. The total squared increase is $1-\ell^2$ and the largest squared coordinate increases by at least $1-h^2$. Hence
$$
 F_*-F\ge L=.229(1-h^2)+.118 h^2(1-r^2).
$$

**Unanimity.** Averaging at each informative vote, retaining magnitude at a copy, gives $u\le u_0=3h/4+\ell/8$. Thus $k\ge j=1/4+(11/16-r/16)h$. After dissent by $C$ the posterior favors the trailer at 3–1. By [suffix sorting](../suffix/README.md) take the unit voter first. For $k<1$ its confirmation leaves magnitude at least $(1+j)/2$. Indeed
$$
 k\ge K(-u_0,C)\ge j[1+tu_0(C+u_0)/2],\qquad
 K(k,1)\ge(1+k)/(2+t/4),
$$
and $4ju_0(C+u_0)>1+j$ using $j> .69$, $u_0\ge9/17$ and $C\ge2$. Dissent ends the election. On subsequent confirmations magnitude never falls. Thus the conditional contribution is at most
$$
 J=j(1-j)^2+2(h-(1+j)/2)_+^2.
$$
Here $k(1-k)^2$ decreases on $[j,1]$ and $k$ is below each active ability.

**Third-vote dissent.** After either opening pair, this gives $u\le h/2$ and $k\ge e=1/4+13h/16>h$. Only the unit voter can break copying, and only its dissent can permit further gains. As in (1) the contribution is at most $e(1-e)(1-e+5h/8)$ for $e<1$, zero otherwise. The tangent at $14/17$ bounds this by
$$
 E=[(14/17)^2+(1-28/17)e]_+(3/4-3h/16).
$$

**Split then confirmation.** Write $m=K(-x/2,y)$. For any $x,y\le1$ on a possible split,
$$
 m\le(y-x/2)/2+.2t
$$
by subtraction using $(x/2)(y^2-x^2/4)\le1/2$ and $D(-x/2,y)\ge2-.75t$. For active $z$, $u\le3h/4-x/8+.1t$ and
$$
 k\ge(C-u)/2+tu(C^2-u^2)/4\ge s=1/4+(11/16+r/16)h.
$$
The correction dominates $.05t$ for $u>h/2$. For smaller $u$ or a copying third voter use $k\ge e$. The bound for $f_3$ gives $V=(7/8)(1-s)$.

The probability of this last type is at most $q=1/2-r/4$. For $r\ge.9$ multiply this bound by $.72$, since $z\ge.9h$, $m\le.55h/(2-.75th^2)<.31h$, and $P(m,z)<.72$. Thus
$$
 R\le B+q(V-B)_+,\qquad B=\max(J,E).
$$
The right side is separately convex in $h,r$ on each strip. Indeed $j>2/3$ makes $J$ convex in each argument and nondecreasing in $r$. The two factors of $E$ are nonnegative convex decreasing in $h$. For fixed $h$, $(1-q)B$ and $qV$ are products of nonnegative convex functions monotone in the same direction. For fixed $r$, $q$ is constant. Take the maximum of their sum and $B$. Since $L$ is separately concave it suffices to substitute $h=12/17,16/17$ with $r=0,.9,1$, using the larger $q$ at $.9$. The smallest margin exceeds $.0004$. This proves $F+R<F_*$.

## 3. The unit voter in the triple

Let $\ell=\min(x,y,z)$ and let $b\le h$ be the largest suffix ability. For any order of the triple, unanimity gives $u\le d=1/2+3h/8$ by averaging, with any copy retaining its prior. This bounds all other histories too. Therefore $k\ge7h/8$. If any gain is possible, monotonicity gives $K(-d,C)<h$, whence
$$
 t<\frac{d-C+2h}{hd(C+d)}\le\frac{1}{4d(C+d)}<.12 .
$$
Rivals with zero gain already lose unless the opening maximizes $F$.

Third-vote dissent or copying after a split leaves $u\le1/2$, hence $k\ge h$. For a split followed by active confirmation the estimate for $m$ in §2 gives
$$
 u\le z/2+y/4-x/8+.1t\le1/2+h/4-\ell/8+.1t,\qquad
 k\ge(15h+\ell)/16 . \tag{2}
$$
Again the positive correction in §2 dominates $.05t$ when $u>1/2$. These split estimates apply also for $C\ge5/2$ without imposing $h\le16/17$. Using split probability at most $1/2$, the total split contribution satisfies
$$
 R_S\le(7/16)b[b-(15h+\ell)/16]_+\le .02735h(b-\ell)_+ .
$$

Bound the unanimous contribution $R_U$ by using descending suffix order on this branch alone. Let $G(k)$ be the sum of gains $g$ on successive confirmations, each weighted by the preceding confirmation probabilities. Put $J(u)=W G(k)$. Only these confirmations keep the election live after dissent by $C$. At an informative confirmation
$$
 K(v,w)-v=(w-v)(1-tv^2)/D(v,w)\ge .42(w-v)
$$
when $t<.12$. Thus
$$
 R_U\le J(u)\le 1.58(b-7h/8)_+^2.
$$
Indeed the next active gap is at most $.58$ times the old one. Copies end any further gains. Each gain multiplied by $4k$ is at most its squared gap, and even $1+.64^2+.64^4<1.58$.

If $\ell\le.75h$ and $R>0$, then $b>\ell$. Sorting and replacing $\ell$ by $b$ increases $F$ by more than $.118(b^2-\ell^2)$ by the sorted moment slopes. This dominates both contributions together. Indeed
$$
 \frac{R_U}{b^2-\ell^2}\le\frac{1.58}{64(1-.75^2)}<.057,\qquad
 \frac{R_S}{b^2-\ell^2}\le\frac{.02735}{15/16}<.030
$$
where the first bound uses increase of $(b-7h/8)_+^2/(b^2-\ell^2)$ and the second uses $b>15h/16$ for positive split gain.

## 4. Sorting and substituting when $\ell>.75h$

Work with $F$ plus the descending unanimous contribution. We will pay the original split bound only once, at substitution. If the opening already contains the three strongest abilities below $C$, this bound is zero. In all cases
$$
 R\le(1.58/64+.02735/4)h^2<.0316 h^2. \tag{3}
$$
Here $x,y,z>.75h\ge9/17$ so vote two always learns. Put $U=K(x/2,y)$ and $m=K(-x/2,y)$. Sort the first pair provisionally. If $z\le U$ after this sorting, the original moment is no greater than this pair-sorted moment by the [first-pair moment comparison](../moment/README.md). Sorting the whole triple then gains at least
$$
 z^2[(3-t)^2-4]/64>.037h^2.
$$
Indeed when vote three copies on agreement, it adds at most $z^2/16$ to the two-vote moment by the [rotation estimate](../four_rotation/README.md). Prepending it instead adds at least $z^2(3-t)^2/64$ by Jensen twice. This beats (3).

Otherwise sort by adjacent swaps, first $x,y$, then $y,z$, then $x,y$ as needed. All three votes stay informative along the paths interpolating each exchange at fixed sum of the two squared abilities. For the first swap $U$ increases as $y$ increases. In fact
$$
 K_w(x/2,y)-(y/2x)K_v(x/2,y)>0.
$$
For $y/x\le1.5$ use $K_w>.42$, $K_v<.55$. Otherwise $K_v\le K_w$ because $y\ge3x/2$, and $y/x<2$. In the middle swap $U$ decreases and $z$ increases. At the last swap $z$ is largest.

**Moment gains.** Along these paths put $X=x^2,Y=y^2,Z=z^2$, $P=P(x/2,y)$, $Q=1-P$. Write $H_B(s)$ for the one-step expected squared magnitude from squared prior $s$ at squared ability $B$. Set
$$
 T=PU^2+Qm^2=H_Y(X/4),\qquad F=P H_Z(U^2)+Q H_Z(m^2).
$$
We have
$$
 F_X>.129,\qquad F_Y-F_X>.025,\qquad F_Z-F_Y>.03. \tag{4}
$$
To verify this, use the [one-step and secant estimates](../between/README.md). With $L=H'_Z(U^2)$ and $\delta=L-H'_Z(m^2)$ we have $.72\le L<.767$, $\delta\le .34t<.041$. Thus
$$
 F_X\ge(3-t)^2/64,\qquad F_Z\ge (1-9t/16)/4>.233,\quad
 F_Y\le .767/4+.041x/(8y)<.202 ,
$$
$$
 F_Y-F_X\ge L(T_Y-T_X)-\delta[2Qm(m_Y+|m_X|)+P_X(U^2-m^2)] .
$$
Here $T_Y-T_X\ge .2425-.189375$ and the bracket is below $.31$. Indeed $Q\le .37$, $m<.39$, $m_Y\le.55$, $|m_X|\le.26$, $P_X\le2.12/(16xy)$ and $U^2-m^2\le xy/2$ by comparison with $t=0$. The derivative bounds follow from $D(-x/2,y)\ge1.91$ and
$$
 K_w=2(1-tv^2)/D^2,\qquad
 K_v=1/2+[t(3v^2-w^2)-t^2v^2(w-v)^2/2]/D^2 .
$$

**Unanimous gains.** The descending contribution is $P P(U,z)J(K(U,z))$. For relevant unanimous magnitudes $u\le d$, $J$ is nondecreasing. Indeed on a live suffix branch $7h/8\le v<w\le h$ gives $.5\le K_v\le.56$ and $0<P_v/P\le1$. The logarithmic derivative in $k$ of each positive summand of $G$ is at most
$$
 1+.56-2(.5/.58)^2(8/h)<-10,
$$
because after $i\le2$ confirmations the gap is at most $.58^i h/8$ and the prior derivative is at least $.5^i$. Moreover
$$
 -k'(u)=\frac{1-t(C+2u)k}{D(-u,C)}>.25,\qquad
 -W'(u)/W(u)=\frac1{C-u}+\frac{t(C+2u)}{D(-u,C)}<1.2
$$
using $u\le d<.86$, $2\le C\le2.5$, $k<h\le16/17$. This proves the claim, also for shorter descending lists. At fixed opening the partial derivative of $J$ in any squared suffix ability $w^2$ is bounded above by
$$
 W(1-v^2/w^2)/(8w)\le(1-(7/8)^2)/2=15/128
$$
at an active vote. Its confirmation probability decreases and new magnitude increases with $w$, reducing subsequent gain. Copies have zero derivative. All comparisons extend across switches by continuity and piecewise integration.

**Exchange costs.** Compare the two endpoints of each swap. For $x>y$ the unanimous magnitude increases with $U$, so only $P$ can cost us. This loss is at most
$$
 (1.58 h^2/64)(X-Y)\frac{8-t(X+Y)}{32xy}<.012(X-Y).
$$
For $y>z$ use a fixed linear sum path to compare unanimous magnitudes. Decrease $y$ and increase $z$ at unit speed. The magnitude increases because $K_w(U,z)>.42$ and $K_v(U,z)K_w(x/2,y)<.56/2$. The first agreement probability increases. The second loses at rate at most
$$
 U/(2z^2)+(.53/z)/2\le .765/z .
$$
Consequently the loss is at most $(1.58 h^2/64)(y-z)\,.765/(.75h)<.017(Y-Z)$. Both costs are strictly covered by (4).

**Substitution.** If the sorted triple omits a stronger voter, $b>x=\ell$. First lower $b$ to $x$, keeping the suffix sorted. Since $P\le .75(1+t/8)<.78$, this costs at most $.78(15/128)(b^2-x^2)$. Now increase $x$ to the former $b$ at fixed $y$, then re-sort the first pair if needed. The direct increase raises both probabilities and the unanimous magnitude. The moment derivative on this direct path is at least $.129$ by (4)'s first bound, since the unit voter is third and $y>1/2$. Any re-sorting is covered by the first exchange. The original split cost is at most $.02735h(b-x)<.019(b^2-x^2)$. Thus the total cost is strictly below $.118(b^2-x^2)$, proving strict improvement even after paying for the original split. This proves the opening assertion.

## 5. Optimal completions and the sharp split threshold

Under $3456$, $b<\ell$ and (2) gives $k>b$ on the split branch. Thus only unanimity followed by dissent can contribute. Let $A<B<D$ be the abilities of ranks $0,1,2$, respectively. Compute
$$
 k=K(-K(K(x/2,y),1),C),\qquad (x,y)=(a_4/p,a_5/p).
$$
By [consecutive trailer sorting](../suffix/README.md), an adjacent inversion costs strictly unless the weaker voter already copies at that point. Apply this first to move $D$ forward and then to the last pair, updating along confirmations. The exact maximizing continuations are

| Test | Suffixes |
|---|---|
| $k\ge B$ | all six |
| $A\le k<B$ | $021,201,210$ |
| $k<A,\ K(k,D)\ge A$ | $201,210$ |
| $k<A,\ K(k,D)<A$ | $210$ |

The line in (A) is sharp for excluding **any gain on the split history** uniformly over the weaker abilities and the scale. Indeed fix $H=a_5/p$ and $2\le C<1/2+17H/8$. Let the first four normalized abilities approach $H$ from below in strict order while $p\downarrow0$. On $+--+$ the successive magnitudes after votes two through four tend to
$$
 H/4,\qquad 1/2+H/8,\qquad (C-1/2-H/8)/2<H .
$$
This positive-probability history leaves a tied tally and an informative next vote, whichever suffix is used, for all sufficiently close strict profiles. This sharpness statement concerns the split gain only. Condition (A) is sufficient for ADO and is not asserted necessary.

[Exact endpoint arithmetic](corners.py) and [all-order diagnostics](wedge.py) are reproducible checks. The proof does not require either computation.

