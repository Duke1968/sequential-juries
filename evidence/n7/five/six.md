# Excluding a weak fifth and a copying seventh

**Theorem.** Fix any ordered first four voters. Write $a<b<c$ for the remaining abilities. If the suffix $acb$ has informative fifth voter $a$ but final voter $b$ always copies on live histories, then
$$
 \rho(acb)<\max\{\rho(cba),\rho(bca)\}.
$$
Thus in every [canonical optimum](../opening/README.md) with six informative positions, both fifth and sixth abilities exceed the final ability. The sixth must exceed the seventh by last-informative replacement. The theorem excludes exactly the remaining case where the fifth fails this test.

The proof compares **one common mixture** of the two fixed suffixes with $acb$. No choice is made after votes have been observed. In fact only copying by $b$ on descendants of ties after vote four is needed.

## When a tie can matter

Use the [conditional suffix lemma](../suffix/README.md). If every tied history has absolute bias $u\ge a$, then $cba$ dominates $acb$ on every history. The fifth voter can be informative only on a 3–1 history with signed bias $r$ toward the trailer in $(-a,a)$. There interchanging $a,c$ improves strictly, so the claim follows.

Suppose a 2–2 history has $u<a$. Let $v$ be the magnitude after $a$ confirms the favorite. Then $a/2\le v<a$. Voter $c$ can dissent, leaving a 3–3 tie and magnitude
$$
 K(-v,c)=\frac{c-v}{2-v(c+v)}<c/2.
$$
Since $b$ copies there, $b\le K(-v,c)$ and hence $c>2b$. In particular, after a vote for the trailer on any 3–1 history, a second confirmation by $c$ leaves magnitude at least $c/2>b$.

## The only adverse 3–1 history

A 3–1 history whose posterior favors the trailer must have three unanimous votes followed by dissent, up to reflection. Indeed every vote names the updated posterior favorite. Let $r>0$ be this trailer bias if such a history exists, and put $r=0$ otherwise. Then $r\le u$ for **every** tied history. To see this let $U$ be the magnitude on the unanimous triple. This is maximal among the first three histories because the largest next magnitude from incoming magnitude $v$ is the increasing function
$$
 v\longmapsto \begin{cases}K(v,h),&v<h,\\ v,&v\ge h.\end{cases}
$$
Here $h$ is the next ability and $K(v,h)=(h+v)/(2+v(h-v))$. If dissent by the fourth voter of ability $d$ is possible after unanimity, then $U<d$ and every fourth-vote magnitude is at least $K(-U,d)=r$. The split after the second vote strictly lowers the magnitude, as does a third dissent, so a tied history actually has $u>r$ when $r>0$. In particular $r<a$.

For $0\le t<h$ define the variance increment from observing $h$ at magnitude $t$ by
$$
 F_h(t)=\frac{(h^2-t^2)(1-t^2)^2}{(2-t^2)^2-t^2h^2}.
$$
The ratio $F_b(t)/F_a(t)$ increases strictly on $[0,a)$. Indeed it is the product of $(b^2-t^2)/(a^2-t^2)$ and $(1-s a^2)/(1-s b^2)$ with $s=t^2/(2-t^2)^2$. Set
$$
 \lambda=F_a(r)/F_b(r)\ \in(0,1).
$$
We compare $acb$ against $(1-\lambda)cba+\lambda bca$, denoting the corresponding conditional average of reliabilities.

## Tied histories

If $u<a$, take the value immediately after voter $c$ acting first as baseline. For $h=a,b$ observing $h$ before $c$ increases this by $F_h(u)/(4c)$, since $c$ is informative on every branch. For $acb$ this is the entire gain, by copying of $b$. For $bca$ and $cba$ any remaining gains are nonnegative. The mixture therefore suffices since
$$
 \lambda F_b(u)\ge F_a(u).
$$
The inequality is strict if $u>r$. Every positive-mass history following a vote has nonzero magnitude, hence this holds also when $r=0$.

If $u\ge a$, the first vote in $acb$ copies and $b$ adds nothing. Order $cba$ attains at least the same value. In $bca$ both $b,c$ are observed and [unstopped monotonicity](../opening/README.md) gives at least the value of observing $c$ alone. Thus both suffice separately.

## Histories with 3–1 tally

When the posterior favors the leader, $cba$ dominates by descending sorting. Order $bca$ also dominates $acb$. Indeed the gain over choosing the leader requires consecutive votes for the trailer. Their first support probability increases weakly with ability from $a$ to $b$ at nonpositive trailer bias. Whenever positive, the resulting trailer bias also increases. The conditional gain after the next vote $c$ is therefore weakly larger. The last vote copies along this path for either order since $c/2>b$.

It remains to treat the possible history with trailer bias $r>0$. For $h=a,b$ write
$$
 v=K(r,h),\qquad s=K(-r,h)
$$
with probabilities $P,Q$. In $cba$ the gain over choosing the leader is $L=(c+r)^2/(4c)$, as a favorable first vote forces both remaining votes. In a suffix starting $h,c$ the corresponding gain is $P(c+v)^2/(4c)$. Let $D_h$ be its shortfall from $L$. Since $Pv-Qs=r$ and $Pv^2+Qs^2=r^2+F_h(r)$, we have
$$
 4cD_h=Q(c-s)^2-F_h(r), \qquad
 \frac{4cD_h}{F_h(r)}
 =\frac{(c-s)^2}{(s+v)(s+r)}-1.
$$
For the second identity use $F_h(r)=(v-r)(s+r)$ and $Q=(v-r)/(v+s)$. Both $s,v$ increase strictly with $h$, so the ratio decreases strictly. Hence $\lambda D_b<D_a$, proving the mixture comparison on this last history.

The mixture dominates on every history and strictly on a positive-mass tied history. At least one of its two constituent fixed orders therefore improves strictly. This proves the theorem. [Diagnostics](six_check.py) are independent of the argument.

### Why use two comparison orders?

For these fixed opening abilities and suffix sets, divide every entry by 14. The last voter of $acb$ copies in both examples and the first suffix voter is informative. The two [exact comparisons](six_check.py) illustrate that neither rival suffices alone.

| Opening | $(a,b,c)$ | Strict ranking |
|---|---|---|
| $10,4,1,8$ | $2,5,13$ | $cba>acb>bca$ |
| $7,1,8,2$ | $4,5,12$ | $bca>acb>cba$ |
