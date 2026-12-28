# The optimal opening when the strongest ability is at least twice the next

**Stronger result.** The [three-order theorem](../three/README.md) reduces these ten prefixes to two and the twenty candidates to three. This intermediate theorem supplies the opening restrictions and tie tests.

**Theorem.** In the [seven-voter model](../README.md), let $p=a_6$, $C=a_7/p\ge2$. Every maximizing order begins $(x,y,a_6,a_7)$ with $x<y$. For each of the ten pairs $x<y$ from the five weakest voters, let $a<b<c$ be the three unused abilities. Put
$$
 V(x,y)=\max\{\rho(x,y,a_6,a_7,c,b,a),\rho(x,y,a_6,a_7,b,c,a)\}.
$$
The maximum of $V$ is the global optimum. Keep every pair attaining that maximum and, for each, precisely the suffixes among its six permutations that attain the same value. This gives all ties, including those due to copying. Computing the maximum uses at most $2\binom52=20$ scores. The threshold tests below recover every tie without additional scores. All comparisons use fixed orders.

**Scoring.** For physical abilities $h$ and prior bias magnitude $u$, take the next voter to copy the posterior favorite at $u\ge h$. Otherwise the two ballots, confirmation and dissent, have probabilities and resulting magnitudes
$$
 P(v,h)=\frac{(h+v)(2+v(h-v))}{4h},\qquad K(v,h)=\frac{h+v}{2+v(h-v)},\quad v=u,-u.
$$
At zero bias choose either orientation. Each ballot becomes the new favorite. Stop when a state reaches four votes. Add to $1/2$ the sum over all live nodes of reach probability times $(h-u)_+^2/(4h)$ by the [gain identity](../opening/README.md). This definition applies on all herding boundaries.

## Proof

1. The [position theorem](../third/README.md) and its [early](../late/early.md) and [late](../late/README.md) exclusions strictly rule out every other position for $a_7$. For an optimum with this fourth voter one can sort the last pair without loss by [conditional dominance](../suffix/README.md). Write the first three abilities of the original order as $x,y,z$. Sorting the last pair preserves all of them.
2. The [first-pair comparison](../firstseven/README.md) strictly improves any descending first pair. The proof uses separate continuations after [agreement](../agreeseven/README.md) and [a split](../splitseven/README.md). Where the agreement continuation would cross a copying threshold that spoils convexity, one can sort the whole suffix without loss before reversing the pair. Thus $x<y$.
3. If $z<y$ and $z\le K(x/2,y)$, the [copying comparison](../copyseven/README.md) strictly improves the order by changing the opening set if needed. If $K(x/2,y)\le z<y$, the [active comparison](../midseven/README.md) strictly improves it. Both cover the shared boundary. Section 1 of the active comparison excludes any triple bounded by $11p/20$ for $C<5/2$. For larger $C$ the [opening is already fixed](../lower_open/README.md) with $z=p$. Hence $x<y<z$ and $z>11p/20$.
4. Suppose $z<p$. By step 3 it suffices to consider $C<5/2$. The [two-suffix theorem](../thirdlast/README.md) gives an optimal completion of this same prefix with suffix $p,b,a$ or $b,p,a$, where $a<b<p$. The [third–fifth exchange](../cmove/README.md) strictly improves the former. If $b\le9p/16$, voter $b$ copies on all live ties after four votes, since the incoming magnitude after dissent is at least $p(C-7/8)/2$ and after confirmation at least $p$. Thus [conditional suffix dominance](../suffix/README.md) permits the former completion without loss. Otherwise the [third–sixth exchange](../dmove/README.md) strictly improves the latter. This contradiction forces $z=p$ in **every** optimum, including orders with other suffixes.
5. Apply the two-suffix theorem again on these ten prefixes. Each best completion has value $V(x,y)$. Any optimal completion must therefore have a maximizing pair. Conversely each equality in the final suffix test gives an optimum. This covers both informative and deterministic positions.

The first-pair step is analytical conditional on position four. The position, copying, active, rank and suffix comparisons use finite integer certificates. The [independent audit](check.py) compares the rule to exhaustive scores and a second likelihood calculation on rational profiles. These tests are diagnostic.

## Exact tie recovery without additional scores

For each maximizing pair keep the better of $cba,bca$, retaining both at equality. Use only live histories of positive mass. All thresholds below are physical, with $K$ as in the scoring formula.

**Add $acb$** precisely when $cba$ is retained and all the following tests pass after vote four. Ignore histories of magnitude $u\ge c$ because every remaining vote copies. At every other history require $u\ge a$ and use the corresponding row.

| Tally | Additional requirement |
|---|---|
| 3–1 | The public favorite is the trailer. |
| 2–2 | $K(u,c)\ge b$ and, writing $v=K(-u,c)$, either $v\ge b$ or $K(-v,b)\ge a$. |

Indeed $acb$ loses strictly if $a$ acts informatively anywhere by the [two-suffix theorem](../thirdlast/README.md). Otherwise $cba$ dominates on every history. At 3–1, if the leader is favored, the copy by $a$ stops the vote and moving $c$ before $a$ improves strictly. If the trailer is favored, sorting $acb$ first to $cab$ and then to $cba$ gives equality at both swaps. The signed magnitude toward the trailer is at least $a$ and stays so on support by $c$. At 2–2 the [copying comparison](../suffix/README.md#the-tied-case) gives exactly the second row by setting both extra gains to zero.

**Recover the three possible reversals.** For each retained $fgh$ with $g>h$, also include $fhg$ precisely when no live 3–2 history after $f$ has signed bias toward the trailer in $(-g,h)$. This is the [last-pair equality test](../suffix/README.md). The endpoints count as equalities. Sorting the final pair of any maximizing suffix must preserve its value, proving exhaustiveness.

The [implementation](../core/select_order.py) uses these tests in the general $C\ge2$ branch. The [audit](check.py) independently scores all six completions of 460 prefixes and compares the full maximizing sets.

## Limits of further exchanges

Use zero-based ranks. For $(1,672,690,4394,4809,4861,9773)/100000$, the best completion of $0156$ beats the best completion of $1256$ by an amount strictly between $40031/10^9$ and $40032/10^9$. The respective unique best completions are $0156432$ and $1256430$. Thus replacing the weakest opener by the smallest unused voter and reordering the opening increasingly can hurt, even with an optimized suffix. Both lose to the global optimum.

Promoting $a_5$ to second while holding the opener fixed can also hurt. At $(100,768,769,895,896,1000,2000)/100000$ the unique best completions of $0356$ and $0456$ satisfy
$$
 12815<10^{12}[\rho(0356421)-\rho(0456321)]<12816 .
$$
Yet $3456210$ uniquely maximizes reliability, beating $0356421$ by more than $97903/10^9$. The [audit](check.py) checks all twelve completions by two independent probability calculations and compares the winner with all 5,040 orders. Thus the second-rank obstruction concerns a fixed opener. It leaves the global rank question open.
