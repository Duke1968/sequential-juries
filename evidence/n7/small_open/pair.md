# Small opening pair with the unit voter third

**Theorem.** Normalize abilities and posterior biases by $p=a_6$. Write $C=a_7/p$ and $t=p^2$. Consider an order starting $x,y,1,C$ with remaining abilities $b>d>l$ in any order. If $C\ge7/4$ and $b>C/2$, every maximizer satisfies
$$
 \max(x,y)>17/32.
$$
The proof uses a five-variable integer interval certificate. Neither order of the opening pair is assumed.

## 1. Reduction

Suppose $\max(x,y)\le17/32$ and set $h=\max(x,y,d)$. Then $l<h<b$, $7/4\le C<2$ and $tC^2<1$. Use the [normalized score and observation bounds](../early_two/README.md)
$$
 W=4C[(\rho-1/2)/p-C/4].
$$
Voter $C$ acts before any possible stop and is always informative. Therefore $W$ equals the expected squared normalized magnitude before $C$ plus $4C$ times the expected subsequent gains in half magnitude. Use
$$
 D(v,w)=2+tv(w-v),\qquad P(v,w)=\frac{(w+v)D(v,w)}{4w},
 \qquad K(v,w)=\frac{w+v}{D(v,w)},\qquad g(w,v)=\frac{(w-v)_+^2}{4w}.
$$
At magnitude $0\le v<w$ use $P(\pm v,w)$ and $K(\pm v,w)$ for confirmation and dissent. At $v\ge w$ use probability one and magnitude $v$ on confirmation and zero for both on dissent. The gain $g$ vanishes there, including at $w=0$.

**Lower bound.** Put $h,b,1,C,l$ first in a feasible rival, finishing with the two unused voters. Count its squared moment after three and only fifth-ballot gains after dissent by $C$. These histories are always live. Discarding all other gains gives a lower bound.

**Upper bound.** [Sort the final two voters](../suffix/README.md) of the original order, observe all ballots even after a majority, and choose the posterior favorite. This weakly increases accuracy. In this unrestricted value increase the two openings to $X=\min(h,17/32)$ and the second largest suffix ability $d$ to $h$. Thus only $(b,h,l),(h,b,l),(l,b,h)$ remain. For an interval box increase $b,h,l$ further to their upper endpoints, using the resulting $X$, and lower $t$ to the box minimum $s$. Keep $C$ fixed. The observation bounds justify these steps for the entire expected final half magnitude, even when a vote changes from copying to informative.

## 2. Bounds implemented in the certificate

For either comparison the one-vote squared moment for the unit voter, at input squared magnitude $z$, is
$$
 H_t(z)=z+\frac{(1-z)(1-tz)^2}{(2-tz)^2-t^2z}.
$$
It is increasing in $z$ by even convexity. The routine `moment` rounds $z$ first, then bounds the displayed fraction outward. For the lower comparison use the lower $h,b$ and upper $t$ for the squared moment through vote three, again by the observation bounds for a convex terminal payoff. In `basis` place the lower agreement weight on the larger of the two exact conditional moments, then round both moments down. In `extra` each pair of confirmation or dissent signs for ballots two and three with resulting magnitude $u$ contributes its history probability times
$$
 (C-u)D(-u,C)\,g(l,K(-u,C)).
$$
Bound every nonnegative factor below using the full box. For the upper endpoint of $K(-u,C)$ move $u$ first at the true $C,t$, then increase $C,t$. This avoids any use of prior monotonicity at an enlarged corner with $tC^2>1$. The [endpoint rules](../third/README.md) also apply to the first three ballots.

For the upper comparison let $G(v,T)$ be the unrestricted gain from tail $T$ at scale $s$. It is convex, nonnegative and zero for $v\ge1$. Consequently $G$ decreases weakly, and $vG(v,T)$ decreases weakly for $v\ge1/2$ by the chord to $(1,0)$. The pre-$C$ magnitude $u$ satisfies
$$
 u\le(1+3X/4)/2<3/4.
$$
Both post-$C$ magnitudes exceed $1/2$. For either sign let $k=K(\pm u,C)$. Its scaled contribution is
$$
 4C P(\pm u,C)G(k,T)=D(\pm u,C)^2\,k G(k,T).
$$
For $u\in[u_L,u_H]$, $C\in[c,C_H]$, take the lower bounds $K(-u_H,c)$ and $K(u_L,c)$ on $k$. The corresponding upper bounds on the denominators are $2-su_L(c+u_L)$ and $2+su_H(C_H-u_H)$ since $2u_H\le C_H$. The code checks the latter condition and that both rounded lower magnitudes are at least $1/2$. It maximizes the three tail gains separately on each branch. Recursion in `tail` rounds each child magnitude down because its remaining gain is nonincreasing. Each mixture takes the endpoint favoring the larger upper bound.

After vote two `rival` rounds each conditional magnitude **up** before evaluating the entire unrestricted continuation with voters $1,C$ and the tail. Even convexity makes this valid for each fixed tail and $C$ before applying the bounds above. The first-pair probabilities are bounded separately.

## 3. Reproduction

Run `sh n7/small_open/pair.sh` from the repository root. [pair.cpp](pair.cpp) uses signed 64-bit integers with scale $2^{24}$, directed division and overflow trapping. The initial box for $(b,h,l,C,t)$ is
$$
 [7/8,1]\times[0,1]^2\times[7/4,2]\times[0,16/49].
$$
Intersect outward with $b\ge h\ge l$, $2b\ge C$ and $tC^2\le1$. Discard only empty boxes. Accept only a strict lower-over-upper separation. Otherwise bisect a widest coordinate, retaining the shared boundary. A failed arithmetic check or an unresolved box at grid resolution stops verification. The [script](pair.sh) verifies 21,869 accepted leaves at maximum depth 37.
