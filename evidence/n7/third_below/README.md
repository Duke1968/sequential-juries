# Excluding the strongest voter from third place down to a ratio of 7/4

**Theorem.** If $a_7\ge7a_6/4$, every order placing the strongest voter third loses strictly. Write $p=a_6$, $C=a_7/p$, $t=p^2$. In units of $p$, fix an order $x,y,C$ followed by any permutation of $b>h>j>l$. At least one of the following fixed orders strictly improves it.

* $S=(\operatorname{sort}_\uparrow(x,y,b),C,h,j,l)$.
* ADO, with zero-based ranks $3456210$.

For $C\ge2$ this follows from the [earlier third-position comparison](../third/README.md). Here $7/4\le C\le2$, $tC^2<1$, $t\le16/49<21/64$ and $\max(x,y,b)=1$. We extend its integer proof by accounting for gains after confirmation by $C$ and deducting gains after one stopping history from the bound obtained by observing all votes.

## 1. Lower bounds for the improvements through $C$

Use the [posterior notation and decomposition](../third/README.md#1-comparing-before-and-after-the-strongest-voter)
$$
 D(v,w)=2+tv(w-v),\quad K(v,w)=(w+v)/D(v,w),\quad
 P(v,w)=(w+v)D(v,w)/(4w).
$$
For incoming magnitude $v\ge w$ set $K(v,w)=v$, $P(v,w)=1$, $P(-v,w)=K(-v,w)=0$. Write $g(w,v)=(w-v)_+^2/(4w)$. For each order compare
$$
 4C[(\rho-1/2)/p-C/4]=M+R .
$$
Here $M$ is the expected squared magnitude just before $C$ and $R$ is $4C$ times the sum of expected normalized gains $g$ after it, stopping at four votes. The strongest voter always acts informatively in these comparisons.

Put $\beta=(3-t)/4$ and $m=\min(x,y)$, $n=\max(x,y)$. For squared input $z$ and squared ability $B\le1$, the [one-voter moment](../moment/README.md) has slope at least $\beta$, including across copying. Indeed its active slope is increasing from $(3-tB+t^2B^2/4)/4$. On $0\le z\le B$ its increment satisfies
$$
 (B-z)(1-tz)/4\le H_B(z)-z
 =\frac{(B-z)(1-tz)^2}{4(1-tz)-t^2z(B-z)}\le(B-z)/4 .
$$
Sorting an opening pair weakly increases its moment by the [pair comparison](../moment/README.md#2-reduction-to-a-two-vote-swap), taking the third ability to zero. Thus the original moment is at most $V=n^2/4+3m^2/16$.

The following bounds refer to moment increase over the original order.

* $S$ gains at least $\beta^2 b^2/4$ by prepending $b$, applying Jensen twice and sorting, as in [the previous comparison](../third/README.md). If $b=1$, attaching it to the original pair instead gives at least $(1-V)(1-tV)/4$ by Jensen and the increment formula, even before sorting.
* If $n=1$ and $m\le b$, first sort the pair. Inserting $b$ between $m$ and $1$ gains at least $\beta(b^2-m^2/4)(1-tm^2/4)/4$ by the same increment bound at $m^2/4$ and Jensen through the unit voter.
* Let $r,q,1$ be the three strongest abilities below $C$, in increasing order. ADO gains at least $(1+\beta q^2+\beta^2 r^2)/4-V$ by the slope estimate applied twice.

For $S$, add the lower bound on $R_S$ from [§4 of the earlier proof](../third/README.md#4-lower-bound-for-the-comparator-tail). Its three cases count gains after dissent by $C$, using only live votes. All gains after confirmation may be dropped. For ADO drop all gains after $C$. Use the larger of the resulting bounds, so the comparator never depends on observed votes.

## 2. Upper bounds on the original tail

Sort only the final pair without loss by [suffix dominance](../suffix/README.md). For each of the twelve resulting permutations $T$, use the same order on every history. Given magnitude $u$ after the first two ballots, consider **both** signs $v=\pm u$ on vote three. Its magnitude and scaled weight are
$$
 k=K(v,C),\qquad W=4CP(v,C)=kD(v,C)^2.
$$
Here $u\le3/4$, so $k\ge(C-u)/2\ge1/2$ on dissent and $k\ge C/2$ on confirmation.

As in [§3 of the earlier proof](../third/README.md), enlarge the four remaining abilities to their interval upper endpoints, replace the scale parameter by zero, and observe every vote. The resulting normalized gain $G_T(k)$ bounds the true unrestricted gain by convexity and monotonicity under observation. It is convex, nonnegative and zero above the largest upper endpoint $B\le1$, so $kG_T(k)$ decreases weakly for $k\ge1/2$. Consequently the conditional scaled contribution on this sign is at most
$$
 k_- D_+^2 G_T(k_-)
$$
for any valid lower bound $k_-\ge1/2$ on $k$ and upper bound $D_+$ on $D(v,C)$. Add these two sign bounds. If dissent after agreement already leaves at least $B$, all original tail gains vanish since a split gives no larger input to $C$.

**Deducting an impossible gain.** Reflect the first vote to $+$. Consider $++-$, with magnitude $k$ favoring the trailer. Write the original suffix $T=(d,e,f,g_0)$. After dissent by $d$ and confirmation by $e$ the history is $++-++$, so four votes have already settled the election. Set
$$
 v=K(-k,d),\qquad z=K(v,e).
$$
In the true unrestricted process, conditional on $++-$, the gains **after** that stop are at least
$$
 P(-k,d)P(v,e)\left[g(f,z)+P(-z,f)g(g_0,K(-z,f))\right].
$$
This counts vote six and the seventh vote only after sixth-vote dissent. At a copy by $d$ use zero. At a copy by $e$ use $z=v$. Deduct a lower bound on this expression times a lower bound on $W$ from the upper bound after agreement. This is valid because the unrestricted upper bound applies before the deduction, and the subtracted quantity uses the original abilities and scale.

Finally average the two conditional bounds for opening agreement and split, maximizing over the interval for $P(x/2,y)$. The larger lower bound from §1 strictly exceeds this average for every suffix in each accepted box, except where the original tail vanishes and the positive moment increase alone suffices.

## 3. Reproduction and scope

Run `sh n7/third_below/run.sh`. The [verifier](verify.cpp) accepts **16,506,189 closed boxes**, maximum depth 57.

* Use three copies of $[0,1]^6\times[7/4,2]\times[0,21/64]$ in coordinates $(x,y,b,h,j,l,C,t)$, fixing one of $x,y,b$ to one. Propagate $b\ge h\ge j\ge l$. Use [the same endpoint rules](../third/README.md#5-finite-certificate-and-reproduction), dyadic scale $2^{24}$, overflow traps and weights $(8,14,25,30,8,5,15,40)$. The program uses both closed halves of every split.
* For $K(\pm u,C)$ vary the prior first at the actual $tC^2<1$, then $C$, then $t$. The extended denominators stay positive since $u\le7/8$. On confirmation after the first pair, $D(u,C)$ increases with $t,C,u$ since $u\le3/4<C/2$. Round both magnitude lower bounds down to multiples of $8/2^{24}$ for exact halving in the unrestricted recursion.
* The function `stopped` bounds the deduction termwise, dropping it when $k$ may reach $d$ or $z$ may reach $f$. For dissent by $C$ the lower weight uses $(C_{\min}-u_{\max})[2-t_{\max}u_{\max}(C_{\max}+u_{\max})]$. Only when the initial bound is insufficient does the verifier compute the deduction and maximize the corrected average again.

The [independent diagnostics](check.py) include 25,920 comparisons. At $(96,4238,4370,9998,9999,10000,16000)/10^8$, both proposed comparators for $3465120$ are ADO, which loses to that order by more than $5/10^9$. Here $C=8/5$ and $2456310$ wins globally. This obstructs extending these particular comparisons to $8/5$. The sharp third-position threshold remains open.
