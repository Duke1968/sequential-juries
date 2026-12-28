# A sharp six-way tie criterion using the fourth ability

**Theorem.** Fix $C=a_7/a_6\ge2$ and $Q=a_4/a_6\in(0,1)$. The following statements are equivalent.

* Every strict profile with these ratios has exactly the six maximizers $3456$ followed by the permutations of $012$.
* $8C\ge6+17Q$, or equivalently $8a_7\ge6a_6+17a_4$.

Here $a_5$ varies freely between $a_4$ and $a_6$. At $C=2$ the sharp bound is $Q\le10/17$. This complements the [criterion with $a_5/a_6$ fixed](frontier.md). Both proofs are analytical.

Use the [normalization and basic estimates](wedge.md) with $p=a_6$, $t=p^2<1/C^2$, $H=a_5/p$, $q=\max(Q,10/17)$. Our hypothesis implies $C\ge3/4+17q/8$. Call the voters of abilities $1,H$ the pair. All other voters except $C$ have normalized abilities at most $q$.

If $C$ is fourth and both members of the pair precede it, the prior magnitude is at most $3/4+q/8$. Indeed each informative confirmation gives at most the simple average and a copy retains the prior. A dissent leaves at most half the ability. Thus $C$ leaves magnitude at least $q$ even on dissent. The entire suffix copies. In this case [moment maximization](../moment/README.md) and [observation monotonicity](../opening/README.md) give precisely the claimed six orders.

If $C\ge5/2$ the [opening theorem](../between/README.md) forces $3456$. The same follows from the [three-ability theorem](wedge.md) if $H\le q+2/17$. Hence assume
$$
 10/17\le q\le14/17,\qquad H>q+2/17,\qquad 2\le C<5/2,\qquad q/C\le28/85.
$$
By the [early](../late/early.md) and [late](../late/README.md) exclusions $C$ is third or fourth in any optimum. Write
$$
 4C[(\rho-1/2)/p-C/4]=F+R,
$$
where $F$ is the expected squared normalized bias just before $C$ and $R$ counts the remaining gains. Denote the moment at $3456$ by $F_*$. We show $R<F_*-F$ for every remaining rival.

## 1. Estimates when one member of the pair is missing

Let $u$ denote the magnitude just before $C$. Only dissent matters and leaves magnitude
$$
 k=\frac{C-u}{2-tu(C+u)}\ge (C-u)/2+tu(C^2-u^2)/4.
$$
The conditional weight in $R$ is $(C-u)[2-tu(C+u)]\le4k$. Whenever $u\le u_0$, one can use the lower bound with $u$ replaced by $u_0$ by monotonicity of $k$.

Suppose only one member, of ability $b$, follows $C$, and $k\ge i>q$. All voters before $b$ copy. Confirmation by $b$ leaves no further gains. With at most $m$ voters left after $b$, their expected gain after dissent is at most $\lambda q/2$, where $\lambda=23/32,5/8,0$ for $m=3,2,0$ respectively by the [unstopped bound](../late/early.md). We may take $m=0$ if dissent by $b$ ends the election. Its own gain is $(b-k)_+^2/(4b)$ and dissent probability is at most $(b-k)_+/(2b)$. Thus the conditional contribution for $k<b$ is at most
$$
 k(1-k/b)(b-k+\lambda q)\le i(1-i/b)(b-i+\lambda q)
$$
since $i>1/2$. For $k\ge b$ use zero.

In every application with $\lambda>0$, $2i\ge1+q^2$. The ratio of this bound to $b^2-q^2$ increases with $b>i$, since it factors as
$$
 i\frac{b-i}{b^2-q^2}\left(1-\frac{i-\lambda q}{b}\right)
$$
and $2bi\ge b^2+q^2$ by checking $b=i,1$. When $\lambda=0$ the same conclusion holds for every $i>q$ by differentiating $(b-i)^2/[b(b^2-q^2)]$. The derivative has the sign of
$$
 -b^3+3ib^2-q^2(b+i)>(b-i)(2ib-b^2+i^2)>0
$$
because $q<i<b\le1<2i$. Thus with
$$
 D_b=\frac{b^2-q^2}{1-q^2},\qquad T_c(i)=\big[c^2+(1-2c)i\big]_+,
$$
a uniform upper bound is
$$
 D_b\,T_c(i)(1-i+\lambda q)_+. \tag{1}
$$
Use the tangent to $i(1-i)$ at $c$ when $i<1$. Otherwise the contribution is zero.

For the ordered squared coordinates of a sorted triple, the [moment derivatives](../sixend/README.md) are at least $.118$ in the first coordinate, and at least
$$
 M=.1875-.16t
$$
in both others, since $(3-t)(1-t/4)/16-t(1+9/16)/32\ge M$. For the last coordinate alone use $(1-tv^2)/4$ given incoming magnitude $v$. All decimals denote exact rationals.

## 2. Third place

If both members precede $C$, then $u\le3/4$ and $k>q$, so $R=0$. Prepending any remaining voter strictly raises the moment by [Jensen twice](../third/README.md).

**One missing.** Write $b$ for the missing member. We have $u\le1/2+q/4$, hence
$$
 k\ge i=1/8+15q/16+t/2,\qquad 2i\ge1+q^2.
$$
For the correction use $u_0=1/2+q/4$ in §1, giving $u_0(4-u_0^2)/4>1/2$. Sort the first two to put the weak voter first. Insert $b$ between them. The magnitude $v$ before insertion is at most $q/2$. The [one-step moment formula](../moment/README.md) gives an increment of at least $(b^2-v^2)(1-tv^2)^2/4$. Propagate it through the next voter by convexity and slope at least $(3-t)/4$. Since $b^2-q^2/4\ge D_b(1-q^2/4)$,
$$
 (F_*-F)/D_b\ge(.1875-.13t)(1-q^2/4)
 >T_{.68}(i)(1-i+23q/32)_+\ge R/D_b.
$$
Indeed $(3-t)(1-tq^2/4)^2/16\ge .1875-.13t$ by $q\le14/17$. The left side of the strict comparison is separately concave in $q,t$ and the right side separately convex as a product of nonnegative decreasing convex factors. At $q=10/17,14/17$ and $t=0,1/4$ all four margins exceed $.007$.

**Both missing.** Now $u\le3q/4$ and $k\ge i=3/8+11q/16>q$. Append the unit voter before $C$, sort the resulting triple, and raise its second voter to $H$. The moment formula with $tq^2<(28/85)^2$ and §1 give
$$
 F_*-F\ge L(H)=.211(1-9q^2/16)+.145(H^2-q^2).
$$
By the [zero-scale bound](../third/README.md) we may ignore stopping, decrease $k$ to $i$, and take $t=0$ for the continuation, with weight $4i$. This uses decreasing $vG(v)$ for the unstopped gain $G$ at $v\ge1/2$. The two weak voters copy until the first dissent.

If $H$ acts first and $H>i$, its own gain and everything after dissent contribute at most $(H-i)(H-i+23/32)$ by dropping the factor $i/H$. Confirmation gives $r=(i+H)/2$. Only the unit voter can then learn. On its dissent at most two abilities bounded by $q$ remain. Dropping the preceding confirmation probability and using $i\le r$ gives
$$
 R\le (H-i)(H-i+23/32)+T_{.85}(r)(1-r+5q/8).
$$
Subtracting this expression from $L(H)$ gives a concave quadratic in $H$ on $[i,1]$, since the tangent is positive there. At $H=i$ retain $1-i+5q/8$. At $H=1$ use $1-(1+i)/2+5q/8\le.545$. The resulting margins are concave in $q$, and exceed $.002$ at both endpoints.

Otherwise the unit voter is first to learn. Put $r=(1+i)/2$. For $H\le r$ we have
$$
 R\le T_{.8}(i)(1-i+23/32)<.211(1-9q^2/16)
$$
since only dissent permits further gains. For $H>r$ add at most $.545T_{.85}(r)$ to the upper bound, by increasing $H$ to one on the confirmation branch. Compare now with $L(r)$. Again both margins are concave in $q$, with endpoint margins above $.007$.

## 3. Fourth place

**Both missing.** All three voters preceding $C$ have ability at most $q$. Sort them and raise the largest to one and the second to $H$. For the third moment derivative use the bound on the incoming magnitude $3q/4$ before raising the second ability. Thus
$$
 F_*-F\ge .229(1-q^2)+.145[(q+2/17)^2-q^2].
$$
On unanimity $u\le7q/8$, hence $k\ge3/8+5q/8$. After dissent by $C$ the posterior favors the trailer and the [descending suffix](../suffix/README.md) is best. Along confirmations $K(v,w)-v\ge .36(w-v)$ since $t\le1/4$. Thus the successive active gaps contract by at least the fraction $.36$, and the weighted sum of gains is at most $(1+.64^2+.64^4)(1-k)_+^2$. On other histories $u\le3q/4$, so $k\ge3/8+11q/16$. Use the three-observation bound from [§1 of the preceding estimates](wedge.md). Unanimity has probability at least $1/4$, and the larger of the two bounds below is the second, as one checks at both endpoints by convexity of the first. Consequently
$$
 R\le\tfrac14(1.58)(5/8-5q/8)^2+
       \tfrac34(7/8)(5/8-11q/16).
$$
The difference from the moment lower bound is concave in $q$, with both endpoint margins above $.0009$.

**One missing.** Let $b$ be the omitted member and $\ell$ the smallest opening ability. If $\ell\le .8q$ put $r=0$, otherwise put $r=.8$. Sort and replace $\ell$ by $b$, re-sorting. Since the second and third squared coordinates increase by a combined amount at least $b^2-q^2$, the gain in $F$ divided by $D_b$ is at least
$$
 L=M(1-q^2)+
 \begin{cases}
 .118\cdot.36q^2 & r=0,\\
 0 & r=.8 .
 \end{cases} \tag{2}
$$
Indeed if the other weak opening ability is $w$, the increase in the last two coordinates is $b^2-w^2$, that of the first $w^2-\ell^2$. Use $M\ge.118$, $D_b\le1$.

Bound the conditional contributions to $R/D_b$ using (1). Use three types of histories before $C$.

* Unanimity gives $u\le1/2+3q/8$. Hence $k\ge j=1/8+7q/8+.5t$. If $b$ dissents from the new favorite, the old leader wins immediately, unless the vote has ended even earlier. Use $U=T_{.64}(j)(1-j)_+$.
* A split followed by active confirmation gives $u\le1/2+q/4-\ell/8+.1t$ by the [split estimate](wedge.md). Thus $k\ge s=1/8+(15+r)q/16+.42t$. In the correction use $u_0=1/2+q/4-rq/8+.1t$ and $u_0(4-u_0^2)/4>.47$. Use $S=T_{.68+.03r}(s)(1-s+5q/8)_+$.
* Third-vote dissent or copying after a split gives $u\le1/2$ and $k\ge e=1/8+17q/16+.46t$. Use $E=T_{.75}(e)(1-e+5q/8)_+$.

Here $2e\ge2s\ge1+q^2$ by testing $q=10/17,14/17$. Unanimity has probability at least $1/4$. The second type has probability at most $p_0=1/2-r(10/17)/4$ by the probability of an opening split. Hence
$$
 R/D_b\le \tfrac14 U+p_0\max(U,S,E)+(\tfrac34-p_0)\max(U,E)<L .
$$
The upper bound is separately convex in $q,t$ as in §2. The lower bound (2) is separately concave. The following lower bounds for the margins follow by substitution at the four corners.

| $r$ | $q=10/17,t=0$ | $q=10/17,t=1/4$ | $q=14/17,t=0$ | $q=14/17,t=1/4$ |
|---|---:|---:|---:|---:|
| $0$ | $.011$ | $.030$ | $.031$ | $.048$ |
| $.8$ | $.006$ | $.025$ | $.016$ | $.032$ |

This completes the sufficiency proof.

## 4. Sharpness

Fix $2\le C<(6+17Q)/8$. Send $p$ to zero, the normalized abilities below $Q$ to $Q$ in strict order, and $H$ to one from below. Under $3456$ and history $+++-$ the magnitude tends to
$$
 (C-3/4-Q/8)/2<Q.
$$
Start the suffix with rank 0. On confirmation the new magnitude tends to the average of $Q$ and this limit, still below $Q$. The tally is 3–2. Thus at sufficiently close strict profiles both remaining voters can learn on this positive-mass history. [Last-pair dominance](../suffix/README.md) then gives $\rho(3456021)>\rho(3456012)$, precluding the six-way tie.

The [scalar checks](fourth_bounds.py) and [exact profile scans](fourth.py) supplement the proof.

