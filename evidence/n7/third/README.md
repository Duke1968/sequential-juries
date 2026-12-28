# Excluding the strongest voter from third place

**Theorem.** Let $p=a_6$, $C=a_7/p\ge2$ and $t=p^2$. Normalize all abilities and bias magnitudes by $p$. Write the order as $x,y,C$ followed by any permutation of $b>h>j>l$. Then
$$
    (\operatorname{sort}_{\uparrow}(x,y,b), C, h,j,l)
$$
strictly improves reliability. Thus the [early](../late/early.md) and [late](../late/README.md) exclusions force $a_7$ fourth for $C\ge2$.

Section 2 gives a hand proof for $C\ge12/5$. Sections 3–5 use an exact integer certificate for $2\le C\le5/2$. This overlap gives independent coverage of the transition at $12/5$.

## 1. Comparing before and after the strongest voter

Here $\max(x,y,b)=1$ and $tC^2<1$. At signed normalized prior $v$ toward the contemplated vote, an informative voter of normalized ability $w$ has updated magnitude and probability
$$
 K(v,w)=\frac{w+v}{2+tv(w-v)},\qquad
 P(v,w)=\frac{(w+v)[2+tv(w-v)]}{4w}.
$$
For $v\ge w$ set $K(v,w)=v$, $P(v,w)=1$, $K(-v,w)=P(-v,w)=0$ by convention. Write $g(w,v)=(w-v)_+^2/(4w)$ for $v\ge0$.

For either order use
$$
 W=4C[(\rho-1/2)/p-C/4]=M+R .
$$
$M$ is the expected squared normalized magnitude just before $C$, and $R$ is $4C$ times the expected sum of normalized live gains $g$ after $C$. This follows from the [gain identity](../opening/README.md), since $C$ always votes and is always informative. The comparator increases $M$ by at least
$$
 L=\frac{(3-t)^2 b^2}{64}.
$$
Indeed prepend $b$ to $(x,y)$ and apply Jensen twice using the [one-vote second moment](../moment/README.md), whose slope is at least $(3-t)/4$ for abilities at most $p$ in physical units, even across copying. This propagates the initial squared magnitude $b^2/4$ with at least that factor twice. Sorting the triple can only improve its moment by the same reference.

Given magnitude $u$ just before $C$, confirmation leaves magnitude at least $C/2\ge1$. Only dissent can yield subsequent gains. Its magnitude and weight in $R$ are
$$
 k=K(-u,C)=(C-u)/D,\qquad 4CP(-u,C)=(C-u)D=kD^2,\qquad
 D=2-tu(C+u).
$$

## 2. Hand proof for $C\ge12/5$

Let $U$ be the original magnitude after agreement on votes one and two. On a split it is $m=K(-x/2,y)\le U$. We have $U\le3/4$. When $k\ge b$ the tail has no gains. Otherwise its conditional contribution to $R$ is at most $b^2 F(k/b)$ by the [four-observation bound](../late/early.md), where
$$
 F(z)=z[2(1-z)-(27/64)(1-z^2)] .
$$
If $U>13/20$, then the second vote is informative, $x/2\ge2U-1>3/10$, and
$$
 m\le\frac{7/10}{2-3t/4}<2/5.
$$
Thus on a split $k\ge1$. On agreement $y\ge2U-1/2$, so $P(x/2,y)\le (1+1/(2y))(1+t/8)/2$.

In each row let $d$ be the upper endpoint of the range for $U$. The probability of histories with any subsequent gain is bounded by $A(1+t/8)$, counting both opening histories in the first row.

| $U$ | $z_0=(12/5-d)/2$ | $A$ |
|---|---|---|
| $[0,13/20]$ | $7/8$ | $1$ |
| $(13/20,7/10]$ | $17/20$ | $13/16$ |
| $(7/10,3/4]$ | $33/40$ | $7/9$ |

Monotonicity of $K(-u,C)$ gives $k/b\ge K(-d,12/5)\ge z_0+3t/4$ by $1/(1-q)\ge1+q$ and $(33/40)(13/20)(12/5+13/20)/2>3/4$. On $[33/40,1]$, $F'\le-4/5$ by $F''<0$ and substitution at the left endpoint. If gains are possible,
$$
 R/b^2\le A(1+t/8)[F(z_0)-3t/5]<(3-t)^2/64 .
$$
Indeed each row has $AF(z_0)<9/64$ and $A[3/5-F(z_0)/8]>3/32$. This proves strict improvement from the moment alone.

## 3. Upper bound for the original tail at $2\le C\le5/2$

Observe all four tail votes, even after a majority, which only adds nonnegative gains. At fixed normalized magnitude $v<w$ the two possible magnitudes $K(\pm v,w)$ lie between $(w-v)/2$ and $(w+v)/2$. Their mean $w/2+v^2/(2w)$ is independent of $t$. Hence replacing $t$ by zero increases the expectation of every convex function of magnitude weakly by the chord inequality. Copying is unchanged. Starting at the last observation and working back, this bounds total expected final half magnitude above by the value at $t=0$. The requisite convexity and monotonicity in each ability follow from the [observation lemma](../opening/README.md), also at $t=0$ by taking the continuous normalized limit. Increase each tail ability to its box upper endpoint, retaining order.

For this enlarged tail $T$, define $G_T(v)$ as expected final half magnitude at $t=0$ less $v/2$. Then $G_{\varnothing}=0$ and $G_{wT}(v)=G_T(v)$ if $v\ge w$. Otherwise
$$
  G_{wT}(v)=\frac{s^2+rG_T(r)+sG_T(s)}w,\qquad
  r=(w+v)/2,\quad s=(w-v)/2 .
$$
This function is convex on $v\ge0$, nonnegative and zero above the largest upper endpoint $B$. Therefore $vG_T(v)$ decreases weakly on $[B/2,\infty)$. Indeed for $B/2\le v<z<B$ use $G_T(z)\le G_T(v)(B-z)/(B-v)$ and $z(B-z)\le v(B-v)$.

In each of the two opening branches let $k_-$ bound $k$ below and $D_+$ bound $D$ above. Here $k\ge5/8$, and the checker ensures $k_-\ge1/2$. An upper bound on its conditional contribution is
$$
    k_- D_+^2 G_T(k_-).
$$
Weight these two bounds by the agreement probability and its complement, choosing the maximizing endpoint of the probability interval. Use the same tail permutation on both branches. If $k_-\ge B$ on agreement, both tails have zero gain since $m\le U$.

## 4. Lower bound for the comparator tail

Write $r,q,1$ for the sorted triple. Up to reflection its first two votes agree or split with probabilities $P(\pm r/2,q)$ and magnitudes $v=K(\pm r/2,q)$. The third confirms or dissents with probabilities $P(\pm v,1)$ and magnitudes $u=K(\pm v,1)$. On each of these four histories multiply its probability by $(C-u)D$ and by the following lower bound on the gains from $h,j,l$ after dissent by $C$.

If $k\ge h$ use zero. Otherwise include $g(h,k)$. Set $r_+=K(k,h), r_-=K(-k,h)$ and $P_\pm=P(\pm k,h)$. Add the term in the corresponding row.

| Opening | Through $C$, up to reflection | Additional lower bound |
|---|---|---|
| Agree, confirm | $+++- $ | $P_+[g(j,r_+)+P(r_+,j)g(l,K(r_+,j))]$ |
| Agree, dissent | $++-+ $ | $P_-g(j,r_-)$ |
| Split, either | $+-+- $ or $+--+ $ | $P_+H(r_+)+P_-H(r_-)$ |

Here $H(v)=g(j,v)+P(-v,j)g(l,K(-v,j))$ for $v<j$, and zero otherwise. In the first row the trailer must win votes five and six to reach vote seven. In the second row only a dissent by $h$ keeps the tally live, and we discard the seventh gain. In the last row the tally is tied after four, so the fifth vote creates a leader and the sixth must dissent to reach the seventh.

## 5. Finite certificate and reproduction

Run `sh n7/third/run.sh` from the project root. [verify.cpp](verify.cpp) proves the strict comparison on **1,049,400 closed boxes**, maximum depth 48. It uses signed integer arithmetic with overflow trapping, dyadic scale $S=2^{24}$, and no floating point. The proof depends on this computation below $12/5$.

* Cover $(x,y,b,h,j,l,C,t)$ by three copies of $[0,1]^6\times[2,5/2]\times[0,1/4]$, fixing one of $x,y,b$ to 1. Intersect endpoint ranges with $b\ge h\ge j\ge l$ by propagation in both directions. Discard only empty intersections. If unresolved, bisect both ways at the midpoint of the widest weighted coordinate, with weights $(8,14,25,30,8,5,15,40)$. Sorting the lower and upper triples separately bounds the comparator's ordered abilities.
* For $v\ge0$, $P(v,w)$ increases with $v,t$ and decreases with $w$. $K(v,w)$ increases with $v,w$ and decreases with $t$. $K(-v,w)$ decreases with $v$ and increases with $w,t$. All are weak statements including the copying conventions. They follow by differentiation, in particular $K_v(v,w)=[2-t(w^2-2wv-v^2)]/[2+tv(w-v)]^2$. For $w=C$ first move $v$ to its endpoint at the actual $tC^2<1$, then move $C$ and finally $t$. This order avoids assuming monotonicity in $v$ at enlarged corners with $tC^2>1$. The denominator stays positive since $v\le7/8$. $D$ decreases in all its arguments. For $P$ at a vanishing lower ability use the copying upper bound 1. Positive-width boxes always have positive upper abilities.
* The function `extra` takes lower bounds termwise in Section 4. $g$ increases with ability and decreases with magnitude. If a magnitude interval can reach a copying threshold, the corresponding remaining gains may be dropped since all later abilities are smaller. In the last row use zero as a lower bound on $r_-$ when bounding the last dissent magnitude above.
* Products and quotients of nonnegative quantities round outward by floor or ceiling. Inputs and subdivision endpoints are checked to be multiples of $8/S$. Round $k_-$ down to such a multiple before evaluating $G$, so three successive halvings are exact. Only the gains in this recursion require upward rounding. The checker enumerates all distinct permutations of the four descending upper endpoints. It accepts only if either both original tails vanish or every upper bound in Section 3 is strictly below the rounded-down sum $L+R_{\rm comparator}$ from Sections 1 and 4.

[check.py](check.py) independently checks the hand constants and 11,520 order comparisons using the [rational oracle](../core/exact.py), including near-ties and sharply separated abilities. These sampled comparisons play no role in proving coverage.
