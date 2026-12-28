# Strongest second, sixth or seventh

The exclusions apply to co-maximizers. Both use strongest units $M=a_7$, $t=M^2$, and expected stopped magnitude $2(\rho-1/2)/M$. On a live path the quota-winning vote favors the posterior favorite. A copy preserves the favorite. Thus no extra terminal decision term is needed.

## Second

For $(x,1,z,w,c,d,e)$ use [first_seven](first_seven.md), [adjacent_seven](adjacent_seven.md) and [lowfour7](lowfour7.md) in that dependency order. The [high-fourth proof](../seven_highfour/README.md#L5) requires:

* [Six-observation transfer](../six_second/README.md#L33) forces seven informative voters. [Last-pair sorting](../suffix/README.md#L78) gives $d>e$. At $c<e<d$, [spacing](../suffix_all/README.md#L16) gives $15e<7c+8d$, strictly even when testing the equality boundary.
* [Posterior](../seven_deep/README.md#L21), [middle](../seven_deep/middle.md#L10) and [high third](../seven_highz/README.md#L3) give $z>U+1/16$, $w>K(-U,z)$, $\max(z,w)>5/6$, $\max(w,c,d)>3/8$, $U=K(x/2,1)$. Then [adjacent](../seven_adjacent/README.md#L3) gives $x>1/4$, $\min(x,z,w)<5/6$. The separate [middle-third exclusion](../seven_middlez/README.md#L3) supplies $z>5/6$. It is essential to the argument in [seven_midlows line 5](../seven_midlows/README.md#L5). The [low fourth](../seven_lowfour/README.md) and middle-fourth comparisons exclude $w\le5/8$. Indeed $U\ge K_{t=1}(1/8,1)=8/15$ and $K_{t=1}(8/15,5/6)=205/324>5/8$.
* [Chart code](../seven_highfour/verify.cpp#L7) uses $S=2^{24}$. Index $9i+3j+s$ crosses three closed $x$ quarters from $1/4$, three closed $w$ eighths from $5/8$, and $e\le d\le c,e\le c\le d,c\le e\le d$. Lower $z$ starts at $\lfloor5S/6\rfloor$. Shared [reduce2](../seven_adjacent/verify.cpp#L48) preserves all preceding cuts and uses a ceiling for $(7c_H+8d_H)/15$. When $6x_L\ge5S$, the actual $z>5/6$ forces $w<5/6$, so the ceiling cap is safe. Likewise with $x,w$ interchanged. The slight enlargement of $z$ does not remove any admissible points. Optional lane $r$ uses $s=(3i+j+r)\bmod 3$, an exact partition.
* Every surviving box uses [the exchange](../seven_adjacent/verify.cpp#L19) $(x,z,1,w,c,d,e)$, dividing by $1-z>0$. Since $w_L\ge5S/8$, the fourth-ballot [moment polynomial](adjacent_seven.md#independent-polynomial-verification) always applies. The clipping subtraction is necessary because the pre-fourth magnitude can exceed $w$. From depth 29 the [direct alternative](../seven_adjacent/verify.cpp#L64) lifts endpoints by exactly four into $2^{26}$ units. It uses the original order statistics for prefixes $3456,345621,346521,245631$, raising only the incumbent's last ability to $\min(d,e_H)$. A winning truncation gives a winning completion. All acceptances are strict.

## Sixth and seventh

[Rotation](../seven_latest/README.md#L5) compares $(b,c,1,d)$ to $(1,c,\max(b,d),\min(b,d))$ after the common triple. If strongest is seventh first sort the pair, then improve strictly. This argument allows ties in the sorting step.

**Modes.** A relative sign $i$ updates margin $m\to1+im$. Opening agreement probability $p\ge1/2$, including deterministic agreement. On split, magnitude at most $1/2$ gives third output $\le3/4$ with margin one (mode 0). On agreement magnitude $u\le3/4$. Third copying leaves margin three (mode 1). Activity gives $3,-1$ with probabilities $P(\pm u,z)$ (mode 2). At $z=u$ the latter reduces to mode 1. The mode bounds $>-H,>H,>H$ imply improvement $>(2p-1)H\ge0$. The rival is the same fixed list in all three tests.

**Direct kernel.** [verify.cpp lines 4–28](../seven_latest/verify.cpp#L4) returns future gains only. Test $k+|m|\ge8$ before the next gain, include $g_h(v)=(h-v)_+^2/(2h)$ once at every live vote, and stop at the seventh. Copying replaces the confirmation output by $v$ with mass one. Across a switch evaluate at $\min(v,h)$ and restore confirmation by a maximum with $v$. Dissent has zero mass on copying. Thus [mixtures](../five_positions/fifth.cpp#L50) maximize the old continuation and minimize the new by choosing the relevant probability endpoints. Mode 2 discards only $u_L>z_H$, clips $u$ before the third update and takes the lower mixture over both gains. Direct $b$ cuts $0,1/4,1/2,5/8,3/4$ use thresholds $4,8,10,10$ divided by 1024.

**Large fourth.** [secant.cpp lines 62–87](../seven_latest/secant.cpp#L62) first compares against $(1,c,b,d)$, which the sorted rival weakly dominates by the last-pair lemma. Take $\delta=1-b>0$, dots for new minus old over $\delta$. For $v\le b$ the gain, confirmation and output secants are
$$
 (1-v^2/b)/2,\qquad -v[2-t(v^2+b)]/(4b),\qquad
 2(1-tv^2)/(D_i(v,b)D_i(v,1)).
$$
Only margin three can have $v>b$ since $b\ge3/4$. Then old stops and $g_1(v)/\delta$ suffices. At a switch take the smaller lower bound, clipping active inputs to $b$. In the pure copying branch $v_L\ge b_H$ forces $b_H<1$ since $v\le7/8$.

**Clipping.** Lines 28–60. For incumbent mass $W$, incumbent and fresh probabilities $p,q$, children $A,B$ old and $A',B'$ new, the propagation is
$$W[p\dot A+(1-p)\dot B+\dot p(A'-B')].$$
After vote four let $k\le n$ be old and new inputs, $u=\min(k,c),z=\min(n,c)$ and $z-u=\lambda(n-k)$. When $\lambda>0$, $k<c$ and $W/k=D_i^2/(4b)$ on positive mass. Thus the coefficient in $W\dot p$ multiplying $\lambda\dot k$ lies between zero and $3D_i^2/(16b)$, valid by cancellation at zero mass. For $c_L>0$ intersect the upper cap with the exact coefficient $W[2+t(c^2-u^2-uz-z^2)]/(4c)$. The confirmation output adds $(1-\lambda)\dot k$ to the active secant, dissent adds zero. For pre-fifth margin $m$ sign $i$ stops precisely when $m=2i$. If both inputs copy, only $i=1$ continues when $m\ne2$.

**Terminal.** Lines 6–26. With new incoming magnitude $n$ and old $k$ at six, the immediate secant is $-S_1(k,n)\dot k-B$, where $S_h$ averages $(1-v/h)_+$ over the interval. $B=(1-n^2/b)/2$ for $n\le b$, else $B=(1-n)^2/(2\delta)\in[0,\delta/2]$. At $n=b$ both give $\delta/2$. Only sign $i=-m$ reaches seven. For $u=\min(n,b)$ the secant $L=(u-k)/\delta$ lies between $\dot k$ and $-1$ on copying, since $k\le1$. The identities in [terminal lines 15–27](../seven_latest/terminal.md#L15) follow by the product rule on $KD=h+iv$ and $4p_i=2+i[v(2-tv^2)/h+thv]$. Restore $\dot k-L$ to confirmation, leaving a potential gain at seven even when $d>b$. For old and new outputs $X,Y$ that gain secant is $\dot p_i g_d(Y)-p_{i,0}S_d(X,Y)\dot X$.

At a fifth transition fix the actual endpoint values, divided gain slopes and the sixth clipping fraction $\mu$ in $L=\mu\dot k-(1-\mu)$. The whole weighted terminal expression is affine in $\lambda$. [Lines 36–59](../seven_latest/secant.cpp#L36) take the hull of its endpoint enclosures. They override the derivative from `bypass`, suppress projected quotients for hypothetical endpoint secants, then restore projection after the hull. Direct intersections require a positive lower $\delta$.

**Rounding.** [six_front lines 22–49](../six_front/verify.cpp#L22) enclose $S_h$ by monotonicity in $h$ and antitonicity in both inputs. At a crossing $u<h<v$ use $(h-u)^2/[2h(v-u)]$. [five_positions lines 5–52](../five_positions/fifth.cpp#L5) use scale $2^{24}$, signed floors via remainder, ceilings by negation and guarded positive denominators. The direct fallback at [line 95](../seven_latest/secant.cpp#L95) uses the sorted rival, $h=\lfloor S/23\rfloor$, and $b_H<S$. In integer units strict comparison with $\lfloor h(S-b_L)/S\rfloor$ gives $>h(1-b)$ for agreement. Comparison with $-\lfloor h(S-b_H)/S\rfloor$ gives $>-h(1-b)$ for split. Shared midpoints cover both children. Signed overflow traps and successful complete traversals remain necessary.

## Interfaces and evidence

* [positions lines 12–14](../positions/README.md#L12) uses the two unconditional exclusions. [positions/second](../positions/second.md) is superseded and is not a premise. [seven_lowfour](../seven_lowfour/coverage.md), [seven_highfifth](../seven_highfifth/README.md) and [seven_midfifth](../seven_midfifth/README.md) cite only posterior updates. Probability normalization is unchanged when a caller halves the gain.
* The three C++ inclusions of `seven_latest/verify.cpp` define `SECANT` to suppress its direct driver. [seven_fifth lines 4–35](../seven_fifth/verify.cpp#L4) supplies arrays indexed by $k-3$ and enforces $v\le b$ before unguarded active calls. Its calls after strongest begin at $k=5$ old and $k=4$ fresh. [seven_halffifth lines 5–47](../seven_halffifth/verify.cpp#L5) uses the same offsets, with clipped updates before strongest and zero continuation on prior unanimity. [seven_midfifth/combine lines 6–37](../seven_midfifth/combine.cpp#L6) uses scalar helpers with separate $v\le b,v\ge b$ cases. None depends on the rotation to establish its own inputs.
* Repository gate and three separate seven-voter gates passed. [late_high.py](late_high.py) checks 20 identities, all margin and chart rules, affine dependence, and 252 exact conditional comparisons by physical joint masses. Run `.venv/bin/python3 -B n7/audit/late_high.py --replay tmp/n7/independent_audit/full01` for both completed drivers. The strict check requires both exit codes, source-set consistency, log and driver digests, all 27 second-position counts and 15 rotation records. `--latest-only` checks just the rotation evidence. Source set `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`.

| Required coverage | Visits | Depth | Record |
|---|---:|---:|---|
| Rotation, 12 direct and three secant panels | 282,235,329 | 46 | Fresh 15-panel replay verified |
| Strongest second, 27 charts | 168,964,265 | 35 | All 27 replayed and matched [the table](../seven_highfour/counts.tsv) |

The second-position replay confirms 81,777,341 exchange leaves and 2,704,805 direct wins. The [combined check](standalone-stand07.tsv) verifies all 42 records, including the 15 rotation records checked separately in stand06.
