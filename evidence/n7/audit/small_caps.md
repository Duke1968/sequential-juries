# Small opening certificates, two independent traversals

[Original pair](../small_open/pair.cpp), [original eight cuts and tie case](../small_close/verify.cpp), [new integer proof](small_caps.cpp), [independent runner](small_caps.py). All claims concern the strict domain. The weak closures of the *bounds* also cover copying and scale seams.

### Normalization and enclosures

Use unit $p=a_6$, $t=p^2$, $C=a_7/p$ and $W=4C[(\rho-1/2)/p-C/4]$. The strongest acts fourth. In the unrestricted experiment take the posterior favorite at the end. After three votes of magnitude $v<1$, the score through four is $v^2$. Writing $D=2+t u(b-u)$, the branch with prior $u=\pm v$ has probability $P=(b+u)D/(4b)$ and magnitude $K=(b+u)/D$. Copying has probability one at equality, with zero dissent contribution.

* The [observation theorem](observation7.md) makes each unrestricted continuation even, convex, increasing in magnitude. For increasing squared scale, $Pr$ and $Qs$ stay fixed, where $r,s$ denote the two magnitudes. Since $r\ge s$ and $P_t=v(b^2-v^2)/(4b)$, the derivative at fixed even convex continuation $F$ is $P_t[(F(r)-rF'(r))-(F(s)-sF'(s))]\le0$. Use one-sided limits and induction. Thus the unrestricted upper score increases weakly on raising abilities other than $C$ and lowering $t$.
* The unrestricted gain $G(v)=F(v)-v/2$ is nonnegative convex on $v\ge0$ and zero from one onwards for suffix abilities at most one, hence nonincreasing. A fourth-vote branch contributes $D^2 K G(K)$. On $C\in[c,C_1]$ use $D(v,C_1)$ or $D(-v,c)$ as upper factor. With $j=K(\pm v,c)\le K$, convexity gives $K G(K)\le G(j)\max_{j\le u\le1}u(1-u)/(1-j)$. Use $jG(j)$ from $1/2$ and $G(j)/(4(1-j))$ below it, zero if $j\ge1$. The multiplier is increasing, but the **product bound** for moving $j$ down remains valid by the same chord from that lower input. This is the original anytime bound. Round the preceding magnitudes **up** using monotonicity of the true unrestricted value before bounding it. In the tail round them **down** using monotonicity of the gain. The original pair code uses only $j\ge1/2$ and upper bounds the third-vote second moment separately.
* For a feasible lower score use the ascending top three of the weaker six, then $C$, then the next strongest. The first three are $r,h,1$ with $h=a_5/p,\ r=a_4/p$. Their moment increases with abilities and decreases with scale. In the pair proof $h$ denotes the largest suffix ability in these units, which is $a_5/p$ under that cut. The fifth gain after $C$ dissents is always live. With $u$ the third-vote magnitude it is weighted by $(C-u)D(-u,C)$ before multiplying by the preceding branch masses. The lower gain uses the upper input $K(-u,C)$.
* For box endpoints, confirmation probability increases with incoming magnitude and scale, decreases with ability. Confirmation magnitude increases with both prior and ability, decreases with scale. Dissent magnitude decreases with prior, increases with ability and scale. Use the prior comparison first at physical parameters, then change ability and scale. In particular enlarged $C_1,t_1$ need not obey $t_1C_1^2\le1$. Probability derivatives used for the lower comparison involve only abilities at most one. All rounded prior updates at the strongest use positive denominators, since $v\le 7/8,C\le2,t<2/5$.

### Complete rank and parameter coverage

The new proof enumerates permutations of the six non-$C$ ranks, sorts only the last pair by [weak dominance](suffix_base.md), and gives the three lowest abilities the same cap $l=a_3/p$. In the table $M=\max(x,y)$ and $x,y,z,C,b,d,e$ is the original order.

| Cases | Necessary conditions used before capping |
|---|---|
| Triple | $M,z\le5/8$, unit in suffix. Any subset of $h,r$ can precede $C$. |
| Third | $z=1$, $M\le7/16$, $h\ge C/2$ in suffix. |
| Outside | $z=1$, $M\le15/32$, $8C<4+2h+17r$, so $h>9/19>M$. |
| Low, High | $b=1,z\ge5/8$. Low uses $M\le15/32$, High $M\le5/8,t\ge1/5$. Hence $z>M$ by strict rank. |
| Sharp | $b=1,M\le3/4,z\ge19/20,d\ge4/5,t\ge3/10$. |
| Stopped | $b=1,M\le5/8,z\ge9/10,d\ge7/10,t\le1/5$. |
| Asymmetric | $b=1,M\le7/10,z\ge9/10,d\ge7/10$, smaller opener at most $3/8$. Both orientations. |
| Pair, Second | $7/4\le C\le2,z=1$. Either $M\le17/32$ and $h>C/2$ in suffix, or $M\le1/2$ outside the tie condition so $h>10/19$ in suffix. |
| Joint | Only after the prefix theorem. [Large-gap box](weak_ties.md) with $r\le10/19$ and $h\ge17r/16$. |

In Low and High, if $z=h$ then $r$ can occupy $x,y,d$. Otherwise $h=d$ and $r$ can occupy $z,e$. Sharp, Stopped and Asymmetric have $z,d>M$, leaving only three possibilities. This recovers the original cap lists without assuming $x<y$. Each interval split retains its common endpoint. The $C$ cuts round outward using necessary conditions only. The outside reductions may use strict inequalities as weak. The two scale ranges meet at $1/5$.

### Deductions and execution

When the first three agree, then $C$ dissents, then the unit voter dissents, the verdict is fixed. In Sharp, $19/40\le u\le25/32$. The [runner](small_caps.py) proves by exact endpoints that the omitted sixth gain times its weight exceeds $1/640$.

In Stopped raise only the terminal voter to the assigned cap first. This can only increase the stopped score, and preserves earlier weights. Split the smaller opener at $1/2,19/32$. A lower endpoint of zero requires no deduction. Otherwise a lower bound on the two-vote confirmation magnitude is $K_{t_1}(X_0/2,X_0)$. A lower probability uses the larger second ability $5/8$ and smaller scale. Repeat with $z$ and the two subsequent dissents. If the upper dissent input at the unit voter reaches one, deduct zero. Otherwise retain the sixth gain and seventh gain following sixth dissent. The same raised terminal ability must occur in the unrestricted calculation and deduction. The [original omission formula](../small_close/README.md#3-the-decisive-fifth-ballot) uses exactly these endpoints.

The original scripts use $2^{24}$, positive divisors, directed products and overflow traps. The independent engine uses $2^{40}$, 128-bit products, normalized divisions with range checks, and reversed tie-breaking of split dimensions. It bounds **both** weighted outcomes separately and computes the moment from the two posteriors. Every stored ratio is at most $128$ units and every two-factor product fits signed 128 bits. Terminal values use copied branches at equality. Internal nodes have two children. Each root verifies $n=2(\mathrm{accepted}+\mathrm{empty})-1$.

The original 11 panels yielded 96,409 positive leaves. The independent calculation yielded 90,171 positive and 46 empty leaves, maximum depth 44, minimum slack $76258/2^{40}$ across the accepted boxes. This slack belongs to the interval calculation. It does not bound strict score differences uniformly over physical scales approaching zero.
