# Fourth ability with the strongest second

**Verified.** For a maximizing order $(x,1,z,w,c,d,e)$ normalized by $M=a_7$, the two successive exclusions imply $w>5/8$, including co-maximizers. No new defect found. The proof depends on the directed-integer traversals summarized below.

## Domain and antecedents

Use $t=M^2$, $D(v,h)=2+tv(h-v)$, $K(v,h)=(h+v)/D(v,h)$ and $P(v,h)=(h+v)D(v,h)/(4h)$ when active. Score is $(\rho-1/2)/M$. At equality $|v|=h$ the vote copies, consistent with zero weight for dissent. The conditional gain is $g(h,v)=(h-v)_+^2/(4h)$ at magnitude $v$.

* [Adjacent exclusions](adjacent_seven.md) give the filters from seven_deep, seven_highz, seven_adjacent and seven_middlez. In particular strongest second requires all seven voters informative somewhere by the earlier canonical reduction and six-voter exclusions. This makes $d>e$ necessary. For $c<e<d$ the [spacing result](suffix_all.md) requires $15e<7c+8d$.
* The other conditions are $x>1/4,\ U=K(x/2,1),\ z>U+1/16,\ w>K(-U,z),\ \max(z,w)>5/6,\ \max(w,c,d)>3/8$. In these two cuts $w\le5/8$ already implies $z>5/6$ by the maximum restriction, independently of the stronger recent bound on $z$.
* The [lower](../seven_lowfour/README.md) and [middle](../seven_midlows/README.md) drivers cover $[0,1/4],[1/4,1/2],[1/2,5/8]$ respectively in the fourth ability. Each includes the three tail orders $e<d<c$, $e<c<d$, $c<e<d$. The middle driver additionally splits $x$ into $[j/16,(j+1)/16]$ for $4\le j\le15$. Endpoints overlap. Neither traversal assumes an ordering between $x,z$ or between $w$ and any tail voter.
* In [reduce2](../seven_adjacent/verify.cpp) lines 48–62 the order tightening uses weak endpoint tests, the spacing cap uses a ceiling, and $5/6$ is rounded down. For $U$ take the positive update at $x/2$, followed for the lower bound on $w$ by the negative update. The negative magnitude decreases in prior, increases in ability and scale and can be replaced by zero when copying is possible. The strict $\max(w,c,d)>3/8$ allows pruning upper equality. Empty intersections have no required point. The two high-ability disjunction contractions are redundant here except for confirming the $z$ floor.

After three agreements the fourth voter copies in both cuts. Indeed the first two posterior updates through $z$ are active because $x/2<1$ and $U\le3/4<z$. On positive confirming input the partial derivatives of $K$ have numerators $2+t(2hv+v^2-h^2), 2(1-tv^2), -(h+v)v(h-v)$ in prior, ability, scale over $D^2$. Therefore
$$
 U\ge K_1(1/8,1)=8/15,\qquad K(U,z)\ge K_1(8/15,5/6)=205/324>5/8,
$$
where the subscript one sets $t=1$. The copy immediately closes a 4–0 tally. This is the only place the principal comparison needs the upper cutoff on $w$.

## Through four versus through three

Sort $w,c,d,e$ decreasingly into $H,J,L,O$. The principal comparison is with the fixed order $(\operatorname{asc}(x,z,H),1,J,L,O)$. The [insertion estimate](../seven_lowfour/insertion.md) first swaps $1,z$ and then inserts $H$ before the maximum.

For an active observation with squared input $X$, put $D_h=(2-tX)^2-t^2h^2X$. The conditional first and second moments of normalized magnitude are $(h^2+X)/(2h)$ and
$$
 M_h(X)=X+(h^2-X)(1-tX)^2/D_h .
$$
The latter is increasing and convex, with minimum slope $m_h=3/4-th^2/4+t^2h^4/16$, by [the moment analysis](moment.md). Set $X=x^2/4,\ y=tX,\ C=1-y/2$. Both orders through three have two active updates. The gain from swapping $1,z$ is exactly
$$
 \frac{1-z}{4}\left[1-\frac{M_1(X)}z-(1+z)\frac{4(1-y)^3}{D_1D_z}\right].
$$
This follows by subtracting the conditional first moments and using $M_1-M_z=(1-z^2)4(1-y)^3/(D_1D_z)$. The identities
$$
 D_h-4(1-y)(1-y/4)=y(1-th^2),\quad
 C(1-y/4)-(1-y)=y(2+y)/8,\quad
 C(1-y/4)^2-(1-y)=y^2(10-y)/32
$$
bound $M_1\le X+(1-X)C/4$ and the divided difference by $C/4$. The resulting lower bound $B$ is nonnegative. At the worst $X=1/4,C=1$ the bracket is concave in $z$ and takes $1/60,1/16$ at $5/6,1$.

Let $r\le s$ sort $x,z$. If $x>z$, their ratio $z/x>5/6$ lies inside the [pair moment lemma](../six_fourinc/moment.md). In larger-voter units $T$ is its physical square and $u$ the squared smaller ratio. The independent checker verifies the cleared difference in that lemma. Its polynomial $H$ is bounded below by $-644u^2+1404u-256>0$ on $[1/4,1]$. Indeed the quartic term costs at most $4u^2$, the cubic is nonnegative and $284T^2\ge35T^3$. Thus sorting those two voters only helps before the maximum.

Let $a\le u\le h$ sort $r,s,H$ and $Y$ denote squared magnitude after $a,u$. Jensen and the first-moment identity at the maximum give insertion improvement at least $[M_h(\mathbb E Y)-M_s(r^2/4)]/4$.

1. If $H\le s$, $h=s$ and $\mathbb E Y=M_u(a^2/4)\ge(u^2+m_u a^2)/4$. Subtracting $r^2/4$ gives at least $[H^2-(1-m_u)a^2]/4\ge m_uH^2/4$ because $a^2+u^2=r^2+H^2$. Thus $I=m_s[H^2-(1-m_u)a^2]/16$ and its weaker product form are both lower bounds.
2. If $H\ge s$, $\mathbb E Y=M_s(r^2/4)\le W=(4s^2+3r^2)/16$ by the upper moment multiplier $1/4$. Also $W\le7s^2/16<H^2$ and $D_H\le4(1-tX)$ for $X\le H^2$. This gives $I=(H^2-W)(1-tW)/16$. Both regimes apply at equality.

The term base in both drivers is a lower bound on $B+I$. X and slope bound $X,C$ above. The cost $M/z+(1+z)C/4$ with fixed upper $M,C$ is convex and maximized at an endpoint. Hence debt rounds upward at both endpoints and B0 uses the lower factor $1-z_{\rm hi}$. Clipping the bracket at zero is safe by its proven sign. In m0 the argument $th^2$ is rounded up, decreasing the slope. The negative term is rounded away from zero and the positive square downward. When $H\le s$ the coded q is $\max(r,H)=u$. Even if excess interval width makes the first increase negative the second product remains nonnegative, so the unsigned multiplication receives no negative input. For $H\ge s$ Y bounds $W$ above. In boxes where either order fits take the smaller bound. The unused branch's sentinel one exceeds either feasible improvement bound.

## Continuation and stopping

[Both kernels](../seven_lowfour/verify.cpp) lines 4–94 agree byte for byte through the diagnostic entry point. The code uses ranks as functions of the box rather than assuming fixed rank indices within it. Under $e<d$,
$$
 H=\max(w,c,d),\quad J=\max(e,\min(w,\max(c,d)),\min(c,d)),\\
 L=\max(\min(w,c,d),\min(e,c),\min(e,w)),\quad O=\min(w,c,e).
$$
Endpoint min and max therefore preserve enclosure. Independent enumeration checks every one of the 360 rank words satisfying $e<d$, including 60 words per tail chart after restricting to $w<z$. This is a rank check. The interval filters impose additional metric conditions.

With $k$ ballots cast and margin $m$ toward the current posterior favorite, the majority stops exactly when $k+|m|\ge8$. A confirmation or copy sends $m$ to $m+1$, dissent to $1-m$. After reflecting the first ballot, signs of votes two and three give
$$
 (++):3,\qquad (+-):-1,\qquad (-+):1,\qquad (--):1 .
$$
The first contributes no gain after three. All others enter oldcap with the correct magnitudes and signed margins. Each active observation adds $g$, and child probabilities enclose the two continuations. Zero probability paths never affect the actual expectation. The terminal $k=6$ adds precisely the last live gain. At $k=4$ on the rival the only possible earlier stop is unanimous confirmation by the maximum, omitted by the test on margin three.

* Incumbent ignores stopping after the mixed third histories. The unstopped continuation gain decreases in input magnitude and scale and increases in later abilities. This follows by convex posterior averaging. With fixed mean absolute output, larger scale moves the two magnitudes inward. The continuation gain is the convex half-magnitude value minus $v/2$, nonnegative and zero above the largest remaining ability. Hence future takes upper abilities, lower magnitude and lower scale.
* The second upper bound oldcap retains stopping. It raises $d,e$ to their ordered upper endpoints by [pair monotonicity](last_pair.md), since they influence only gains on the fixed prefix. It also raises $c$ if $c_{\rm lo}\ge d_{\rm hi}$, using [decreasing triple monotonicity](../sorted_three/triple.md). This condition is sufficient even in boxes touching an order boundary.
* Newer lowers $J,L,O$ to their sorted lower endpoints for the same prefix, using the same triple theorem. If a lower tail endpoint is zero, all later sorted endpoints are zero. Omitting those gains is valid by continuity, bounded in absolute value by one fourth of the sum of those abilities. No branch requiring positivity divides by zero at a copy.
* The independent [direct comparison](../seven_adjacent/verify.cpp) lines 64–70 uses old7 and lower, with prefixes 3456, 345621, 346521, 245631 on the sorted full profile. In old7 raise the last ability to $\min(d,e_{\rm hi})$, then subtract a lower stopping loss from the unstopped upper bound. The rivals through six subtract the upper loss of a first decision at four or five, while through four no correction is needed. This is detailed in [adjacent_seven](adjacent_seven.md) and [half_open](half_open.md). The direct cut applies on every box where attempted. The selective call in seven_lowfour only affects speed. On failure the box still splits.

The recurring triple monotonicity input uses $d\ge e$ and, when varying $c$, $c\ge d$. In [sorted_three](../sorted_three/triple.md) the derivative lower bounds for the three signed margins $0,2,-2$ are $(1-u^2)/32,29(1-u^2)/64,(1-u)^3/2$ at $u=v/c<1$ in that proof's score scale. They follow respectively from the pair slopes $5/16,-3/16$ and $B_-\le(1-u^2)/4$, from $J_+'\ge-35/16$, and from $B_+\le(1+u)/4$. The copy extension is continuous since all later abilities are then at most $c$. This comparison needs no rearrangement of an arbitrary unordered triple.

## Rounding, replays and corroboration

The filters in five_positions/fifth.cpp operate at $2^{24}$ with signed floor via negative remainder correction, upper via negation, positive denominators, and interval products by corners. Multiplication of both integer endpoints by four converts exactly into the $2^{26}$ grid of six_positions/bounds.cpp and early_two/verify.cpp. The latter use nonnegative directed products. In posterior division the denominator is rounded oppositely to the numerator. Confirmation magnitude increases in prior and ability and decreases in scale. Dissent magnitude decreases in prior, increases in ability and scale and is bounded below by zero if copying is possible. Confirmation probability increases in prior and scale and decreases in ability. A certainly copied voter is skipped with the same magnitude and updated margin. For ambiguous activity the probability interval includes the copy endpoint. mix chooses the endpoint giving greater weight to the adverse child for the requested direction, then rounds the weighted sum outward.

The scripts use C++17 and signed overflow trapping. Grid shifts are constant, bounds at the coarser grid convert by signed long long multiplication and the split widths and indices fit their types. The comparisons are integer only. The functions discard a box only by the stated filters or strict score separation. Both visits split a weighted longest side at a checked interior midpoint with weights $(6,8,6,6,3,1,2)$ and both children closed. The depth and visit guards abort on unresolved overflow of their limits. Informative comparisons at ambiguity need only enclose actual strict profiles.

| full01 job | Charts | Nonempty visits | Insertion leaves | Maximum depth |
|---|---:|---:|---:|---:|
| seven_lowfour/run | 6 | 572,724,458 | 268,386,413 | 49 |
| seven_midlows/run | 36 | 135,468,306 | 60,284,630 | 41 |

The lowfour label direct counts successful calls to newmethod, hence insertion leaves in the table. The midlows label insertion has the same meaning. The archived historical sanitizer claim is unnecessary to this conclusion. The required fresh executions are the signed-trap runs in full01.

After the root and seven-voter gates run `.venv/bin/python3 -B n7/audit/lowfour7.py tmp/n7/independent_audit`. It passed the moment algebra, pair sign proof, exhaustive rank and sign histories, 25 source digest comparisons, common kernel check and all 42 distinct chart results against the lowfour table and midlows TSV. A separate short build with LOWFOUR_CHECK and overflow trapping tested four bounds on 72 exact profiles by direct conditional state likelihoods, including both insertion rankings, the relaxed copy threshold and $w=1/4,1/2,5/8$. The small probes corroborate implementation and do not replace the domain traversals.
