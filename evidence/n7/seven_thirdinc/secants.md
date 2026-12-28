# Strict comparison tests for a decreasing opening

**Setup.** Normalize by $M=a_7$, write $t=M^2$, and consider
$$
 (x,rx,1,w,c,d,e),\qquad x\ge 2/3,\quad \tfrac12\le r<1 .
$$
For an optimal list with all seven voters informative, $r>1/2$ since equality makes ballot two copy. Also $d>e$ by [terminal sorting](../suffix/README.md). If $c<e<d$, [suffix spacing](../suffix_all/README.md) gives $15e<7c+8d$.

## Exchange comparison

Swap only the opening pair. Score the expected absolute normalized posterior bias at majority, so the score difference times $M/2$ is the correctness difference. Put $\delta=1-r$ and use dots for the new value minus the old, divided by $\delta$. We only invoke strict improvement when $\delta>0$.

The [three- and four-vote moment bounds](../six_third_inc/README.md#1-through-three-or-four-observations) apply before any possible tally stop. For $T=tx^2$, the second-moment advantage through two divided by $\delta$ is at least
$$
 F=\frac{x^2(1+r)}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right).
$$
Write $u_i,v_i$ for old and new magnitudes after two ballots, $i=+$ on agreement and $i=-$ on a split. Use the [opening secants](../six_front/README.md#1-opening-secants) at $r,T$, multiplying magnitudes and magnitude secants by $x$. Denote the old agreement probability by $Q$. Let $H$ map squared input magnitude to expected squared magnitude after the strongest ballot. With $s=H'(u_+^2)$ and $f=H'(u_-^2)$, the secant of the second moment through three is at least
$$
 G=sF-(s-f)(1-Q)\dot u_-(u_-+v_-).
$$
The [derivative bounds](../six_sec_order/interval.md) give the intervals for $s,f$. The strongest is active on every branch. The through-three score secant is at least $F/2$. For the through-four test start from $G/(2w)$ and deduct the secant of the expected copying correction $(a-w)_+^2/(2w)$ at third output magnitude $a$.

For sign $j$ of vote three relative to the favorite, set $a=K(ju_i,1)$, $b=K(jv_i,1)$ and $p=P(ju_i,1)$, $q=P(jv_i,1)$ in the [usual notation](../six_front/README.md#1-opening-secants). The mass factors before vote three are $A,B$. Write a bar for endpoint mean. The [path secants](../six_third_inc/README.md#2-remaining-gains) specialize to
$$
 \dot a=j\dot u_i\frac{1-t\bar a(1-j(u_i+v_i))}{\overline{D(ju_i,1)}},\qquad
 \dot p=j\dot u_i\frac{2+t(1-u_i^2-u_iv_i-v_i^2)}4.
$$
Intersect the mass secants $B\dot p+p\dot A=A\dot p+q\dot A$. Initialize the mass-to-magnitude ratios by $A D(ju_i,1)^2/4$ and $B D(jv_i,1)^2/4$ using $P/K=D^2/4$. After a split the margin toward the favorite is 1. After agreement it is $1+2j$.

Apply the existing [seven-vote weighted recursion](../seven_first/paths.md) from vote four, with those masses and secants. At ballot four use the copying correction in the through-four test or the full gain in the through-three test. Both tests include the remaining gains through vote seven. A confirmation increases the signed margin by one and a dissent replaces it by one minus the margin. Stop immediately at a majority. For a clipped branch with zero probability use the same continuous inequalities. A positive lower bound proves strict exchange.

## Direct comparisons

Independently use the [unstopped upper bound and omitted gains](../seven_first/direct.md) in half-magnitude units. The last ability may be raised to $\min(d,e_H)$ since the final observation is monotone, so its lower endpoint for the loss calculation is $\min(d_L,e_H)$. The unrestricted upper bound uses all upper endpoints and $t_L$. For the incumbent keep the actual vote order. Bound losses from stopping after four, five and six for this order. For the rivals use separately sorted endpoints and the [prefix lower bounds](../six_positions/bounds.md) for $3456,34562,345621,346521,245631,235641,456321,356421$ in zero-based ranks. Completing a prefix can only add nonnegative expected gains. A strict separation suffices.
