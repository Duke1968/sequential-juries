# Active middle exchange below a twofold separation

**Theorem.** Put $p=a_6$, $t=p^2$, $C=a_7/p$. For $C\ge31/16$, every maximizing order $x,y,z,C,c,d,e$ in units of $p$ with $x<y$ has $y<z$. The [copying case](copy.md) and the [case $y=1$](unit.md) also apply down to $C=7/4$.

For $C\ge2$ use the [original exchange](../midseven/README.md) and the copying exclusion. Assume $31/16\le C\le2$ and $K_t(x/2,y)\le z<y$. The [small-opening theorem](../small_open/README.md) permits $y\ge5/8$. Here $t<1/C^2<.27$. Use $P_t,K_t,D_t,g$ and the scaled score from [the copying case](copy.md).

## 1. Matched histories

Use [the original notation](../midseven/README.md#2-notation-for-the-exchange). Compare $x,y,z$ with $x,z,y$. In units of $y$ set $v=x/(2y)$, $w=z/y$, $\delta=1-w$, $T=ty^2$. Then $0<v<1/2$, $1/2\le K_T(v,1)\le w<1$. At equality use active formulas with zero dissent mass. Label the four histories $A=+++$, $D=++-$, $B=+--$, $E=+-+$. For each row use $a,b$ for old and new magnitudes in units of $p$ and $P,Q$ for probabilities conditional on a positive first vote. Set $\sigma=(b-a)/\delta$ and $\pi=(P-Q)/\delta$.

The [coefficient checks](signs.py) give the following estimates using the [three cleared polynomials](../topfive/middle.md) with a new moment bound. The moment increases by at least
$$
 \delta(1-3T/2)(1+w)y^2/16 .
$$
For rows $A,B$ we have $0\le\pi\le(1+w)/(8w)$. The lower bound is the [two-confirmation comparison](../suffix/README.md). For the other bounds, with $n/d$ the moment difference in units of $y^2$, check the stronger $[320n-(1-w^2)(20-23T)d]/(1-w)$ and the two probability polynomials by substitution $v=X/[2(1+X)]$, $w=(1+2Y)/[2(1+Y)]$, $T=Z/[3(1+Z)]$. All cleared coefficients are nonnegative. Continuity covers the endpoints.

All magnitudes weakly increase. On third-ballot dissent the smaller second ability lowers the incoming magnitude and the larger third ability increases the output. On confirmation consider $K_T(K_T(s,u),h)$ with $s=\pm v$ as $u$ decreases from $1$ to $w$ and $h$ increases from $w$ to $1$ at equal rates. The inner magnitude decreases and never exceeds $h$. Its derivative in $u$ is $2(1-Ts^2)/D_T(s,u)^2\le2/(2-.27\cdot3/4)^2<.62$. For outer input $r\le3/4$ the ratio of input and ability derivatives is at most $(1+Tr^2)/(1-Tr^2)<1.36$. The output thus increases. The $D$ mass increases since agreement on vote two becomes more likely and the $A$ mass decreases.

Sort the last pair to ensure $d>e$. Write $k(u)=K_t(-u,C)$, $W(u)=(C-u)D_t(-u,C)$. If $c<d$ and $c\le k(a_B)$, sort the suffix descending in both orders. This does not hurt the old order by [suffix dominance](../suffix/README.md). The old 2–2 magnitudes are $k(a_B),k(a_E)$ and $K_t(a_D,C)$, of which the first is least. Consequently either $c>d$ or $c>k(a_B)\ge k(a_A)$. If $y<1$, either $c=1$ or $c>k(a_B)$ since $\max(y,c,d)=1$.

## 2. Conditional bounds

On confirmation by $C$, $A$ ends the election, $D$ leaves a 2–2 tie, and $B,E$ leave the favored side leading 3–1. Dissent gives 3–1 with the trailer favored on $A$, 3–1 with the leader favored on $D$, and 2–2 on $B,E$. Write $G_T$ for the gain over choosing the favorite at 2–2 and $G_L$ at a leader-favored 3–1. Both are convex, nonnegative and vanish above one.

* At 3–2 with the leader favored, the [two-vote value](../splitseven/stronger.md#1-slope-at-a-32-tally) $M$ is convex and $M'(r)\ge3r/8$ for $0\le r\le1$. The linked proof extends here. Replace $2/3$ in the bound on $-U'/U$ by $1$ since $2t/(1-t)<1$. The last polynomial remains nonnegative by $1+3x-(1+x)^2=x(1-x)$. The [same averaging argument](../splitseven/stronger.md#2-slope-at-a-22-tally) makes $G_T(k)=T_cM(k)-k/2$ convex with
$$
 -G_{T,+}'(k)\le\mu(k):=1/2-(3/32)k(2-t+k),\qquad 0\le k\le1 .
$$
* For $k<c$, $G_L(k)=P_t(-k,c)B(K_t(-k,c))$, with $B$ from [the 3–1 continuation](../agreeseven/README.md#1-tail-continuations-at-a-31-tally). Here $B$ is convex with nonnegative slopes at most one and nonnegative tangent intercepts. The supporting-line calculation remains valid since $1/2-3t/4>0$. At negative argument $-k$ the support for $G_L$ has nonnegative second derivative, and the function joins zero from above at $c$. For $k\ge31/32$, $-G_{L,+}'(k)\le1/2$. Indeed if active, $K_t(-k,c)\le(1-k)/(2-2t)<1/32$, $B(0)\le9/32$, $P_t(-k,c)\le(1-k)/(2k)$, and the signed input derivatives of $P_t,K_t$ are at most $1/(2k),1$ respectively. The latter bound follows from $K_{t,v}(-k,c)\le1/D_t(-k,c)$.

**Dissent by $C$.** On $D$ neither the mass nor $W(u)G_L(k(u))$ decreases. Here $u\le1/2$. Convexity gives $G_L'(k)\le-G_L(k)/(1-k)$ for $k<1$, while
$$
 [W(u)(1-k(u))]'=2(C-u)-2-t(C^2-3u^2)\ge 2C-3-2u+3u^2/C^2>0.
$$
For the last inequality minimize at $u=1/2$, then $C=31/16$.

On $A$ use the [unanimity loss bound (2)](../midseven/README.md#3-unanimity). On $B,E$ use [the joint hinge bound (3)–(4)](../midseven/README.md#4-opening-split) with $\mu$ above. The unanimity estimate holds with lower input $1/2$ since $k(u)\ge(C-7/8)/2>1/2$. For $1/2\le r<d$ one has $K_{t,v}(r,d)\ge2/(2+t/4)^2>7/16$ and $P_{t,v}/P_t\le1/(2r)$. Thus the second summand in $M_+$ there has negative logarithmic derivative multiplied by $1-r$ at least $7/8-1/2=3/8$ and relative size at most $(1+t)^2/4<.41$ compared with the first. The weighted lower bound $(2+.41(3/8))/1.41>3/2$ suffices.

**Confirmation by $C$.** In a row $B,E,D$ put $k_+=K_t(a,C)$, $j_+=K_t(b,C)$, $L=P\cdot(C+a)D_t(a,C)$, $N=Q\cdot(C+b)D_t(b,C)$. If $k_+\ge1$ the old gain vanishes. Otherwise $31/32\le k_+\le j_+$. Use $m=\mu(k_+)$ on $D$ and $m=1/2$ on $B,E$. The old minus new gain divided by $\delta$ is bounded above by
$$
 m\min\left\{
 \frac{L(1-k_+)}{\delta},
 \left[\frac{L-N}{\delta}\right]_+(1-k_+)+L\frac{j_+-k_+}{\delta}\right\}.
$$
Indeed the relevant convex gain is nonincreasing, vanishes at one and has negative slope at most $m$ above $k_+$. Discard the new gain, or use the slope bound for both the gain difference and the new gain. Compute
$$
 (L-N)/\delta=\pi(C+a)D_t(a,C)-Q\sigma[2+t(C^2-a^2-ab-b^2)] .
$$

## 3. Reproduction

Run `sh n7/middle_below/run.sh`. The [verifier](active.cpp) checks the sum of the loss bounds strictly below the moment bound on 1,371,163 accepted boxes of maximum depth 41. It uses the [same secants and directed integer arithmetic](../midseven/README.md#5-exact-certificate) at scale $2^{-24}$. Start from $[0,1/2]\times[1/2,1]\times[5/8,1]\times[0,1/3]\times[31/16,2]\times[1/2,1]$ in $v,w,y,t,C,c$. Smaller $c$ has zero old unanimity gain, already covered since all other bounds are independent of $c$. Propagate $tC^2\le1$, $w\ge K_T(v,1)$, and when $y<1$ intersect $c\ge\min(1,k(a_B))$. Divide by $\delta$ directly only if its lower endpoint is positive. Bisect unresolved boxes with weights $(4,3,3,5,2,2)$ including both closed halves. Arithmetic errors and unresolved boxes cause failure.

The [diagnostics](check.py) separately verify 252 exact active comparisons, including 69 copying equalities, 102 conditional suffix sorts and 85 active confirmation branches.
