# A third-place exclusion with the fifth ability bounded

**Theorem.** Suppose $C=a_7/a_6\ge3/2$ and $8a_5\le7a_6$. Every maximizing order puts the strongest voter fourth. This is a position result. Below $13/8$ it does not assert that four orders suffice.

**Proof.** The [early exclusions](../early_lower/README.md) and [late exclusions](../late_close/README.md) rule out all other positions except third. The [unconditional third-place exclusion](../third_close/README.md) applies from $13/8$. We extend its proof over the rectangle
$$
 3/2\le C\le13/8,\qquad 0<a_5/a_6\le7/8.
$$
Use the same units, $p=a_6,\ t=p^2$. For an order $x,y,C$ followed by four voters of abilities $b>h>j>l$ in arbitrary order, precisely one of $x,y,b$ is 1. All other coordinates of $(x,y,b,h,j,l)$ are at most $7/8$. The comparators are the increasing rearrangement of $x,y,b$ followed by $C,h,j,l$, ADO, and $2456310$. The verifier bounds their maximum from below.

The extended domain needs three endpoint checks.

* After agreement the incoming magnitude $u$ at $C$ is at most $3/4\le C/2$, so $u(C-u)$ is increasing on the whole input range. After a split $u\le1/2$. Dissent leaves $K(-u,C)\ge(C-u)/2$, hence at least $3/8$ and $1/2$ respectively. Confirmation leaves at least $3/4$. In particular the original proof's $7/16$ minimum on agreement can be replaced by $3/8$. The chord step applies down to that value. In the direct upper estimate on the split path, the required lower bound $1/2$ remains valid.
* For the original order and the comparators, $t\le4/9<29/64$. The original enlarged denominators stay positive since $u\le7/8$ and $C\le13/8$. The sorted-triple moment estimate and the positive gain recursion on both signs of vote four use precisely the earlier inequalities. The omitted-gain penalty for suffixes conditions only on votes after $C$ and has no additional ratio restriction.
* If $K(-u,C)\ge b$ even after agreement, the remaining observations contribute zero. The positive moment increase in the increasing rearrangement still applies. Otherwise the interval test proves strict separation including at copying equalities.

[verify.cpp](verify.cpp) reuses the [original traversal](../third_close/verify.cpp) at scale $2^{26}$ with overflow traps and outward rounding. Each of three starting boxes fixes one of $x,y,b$ to 1, varies the other five rank coordinates on $[0,7/8]$, $C$ on $[3/2,13/8]$, and $t$ on $[0,29/64]$ before trimming by $tC^2\le1$. The cumulative accepted counts are 3,482,434, 7,750,031 and 8,536,450. Maximum depth is 45.

Run `sh n7/third_lower/run.sh`. Separate [exact tests](check.py) compare all 25,920 third-place orders across 36 profiles and check the best rivals directly from state likelihoods.
