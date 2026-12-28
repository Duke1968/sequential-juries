# Exact selection by prefix bounds

Fix $0<a_1<\dots<a_7<1$ and rank them from 0. In [select_order.py](select_order.py), `solve(a)` returns all maximizing orders, their common reliability and screening counts for rational input. The mathematical comparisons hold for real inputs with exact comparisons. Use `all_ties=False` for a single maximizer or `regions=False` to apply only the analytical general screening below.

**Theorem.** The rule below returns exactly the maximizing fixed orders. Unrestricted screening accepts any nonempty starting family. The regional search uses the [copier representatives](../six_positions/seven.md) among its seeds to cover optima that the informative-prefix filters may omit. In particular the proof does not assume that the eight observed unique winners suffice.

## Regional shortcuts

Write $C=a_7/a_6$. The default selector uses the following theorems before screening.

* At [$C\ge13/8$](../positions/threshold.md) or [$2a_5\le a_7$](../seven_twohigh/top.md) the ten-opening theorem requires an increasing pair followed by the second-strongest and strongest voters. **ten_openings(a)** evaluates at most 20 scores. The [weak suffix theorem](../suffix_half/README.md) and [ratio theorem](../suffix_close/README.md) permit two completions of each opening. The default rule compares at most four in both regions.

* At $C\ge13/8$ and $8a_7\ge4a_6+2a_5+17a_4$ the [three-ratio theorem](../positions/threshold.md#2-tie-threshold-and-second-ability) returns all six completions of $3456$ with one score. The condition is sharp uniformly over the three weakest voters and the common scale. Within the overlap, the two-ratio proofs below give independent sufficient conditions.

* At $8a_7\ge4a_6+19a_5$ the [sharp six-tie theorem](../frontier/README.md) gives all six completions of 3456 with one score for every $C>1$. In particular the [two-strongest theorem](../twostrong/README.md) covers $19a_5\le4a_6$ independently of $C$.
* The [position theorem](../positions/README.md) restricts the strongest to third or fourth and [forces fourth](../third_halves/README.md) for $C\ge3/2$ or [at most two abilities above half the maximum](../seven_twohigh/README.md). The function **strongest_positions(a)** returns a one-based necessary set. Strict exclusions allow the selector to apply this filter to the initial family, candidate representatives and intermediate tied orders.
* For $C<2$ with [$C\ge13/8$](../four_close/README.md) or [$2a_5\le a_7$](../half_four/README.md) the four-order theorem leaves $3456210,2456310,2356410,3456120$. The function **four_orders(a)** returns all winners by comparing these four rational scores and applying conditional copying and last-pair tests. For $C\ge2$ it uses the three-order theorem. The [coefficient generator](../three/weakest.py) accepts both regions.
* For $C\ge2$ and $8a_7\ge4a_6+17a_5$ the [three-ability theorem](../weakfive/wedge.md) returns ADO with a single score and tests every tie using the unanimous opening. This rule is analytical throughout, including $C=2$.
* At $C\ge7/4$ and $8a_7\ge6a_6+17a_4$ the [fourth-ability theorem](../weakfive/fourth_below.md) gives exactly six completions of $3456$ with one score even when the two abilities below the strongest are almost equal.
* Otherwise for $2\le C<2.46$ the [three-order theorem](../three/README.md) gives all maximizing orders by scoring $3456210,2456310,3456120$ and using exact threshold tests. It depends on integer interval certificates. The function `three_orders(a)` applies across $C\ge2$, independently of the faster shortcuts.
* For $C\ge 2.46$ the [opening proof](../lower_open/README.md) fixes $3456$. The [critical ratio theorem](../critical/README.md) leaves $3456210$ and $3456120$. Above and at the algebraic threshold $C_*$, ADO always wins and one score suffices to return reliability. The code uses the rational upper bound $2.465197359983933847$ to select the one-score shortcut, comparing both inside the narrow bracket if necessary. The critical proof uses finite rational coefficient checks. For $C\ge21/8$ a [hand proof](../late/quarter.md) also applies.
* In the [clustered region](../regimes/cluster.md) compare only $3456210$ and $2456310$. This reduction uses interval bounds.

For $C\ge2.46$ use the following rule in physical units. Let $a<b<c$ be the three remaining abilities. Use $K(v,h)=(h+v)/(2+v(h-v))$ on informative votes. Denote the magnitude on $+++-$ by $k$ and on $+--+$ by $\ell$. Thus, with $x=a_4,y=a_5,p=a_6$,
$$
 k=K(-K(K(x/2,y),p),a_7),\qquad
 \ell=K(-K(K(-x/2,y),p),a_7).
$$

The table applies directly when $C\ge C_*$ or $\ell\ge b$. Otherwise first compare $bca$ to $cba$. If $bca$ wins strictly it is unique. If they tie, add $bca$ to the table result. If $cba$ wins strictly, use just the table.

| Condition | All maximizing suffixes before the possible addition |
|---|---|
| $\ell\ge c,\ k\ge b$ | all six |
| $\ell\ge c,\ a\le k<b$ | $cba,cab,acb$ |
| $\ell\ge c,\ k<a\le K(k,c)$ | $cba,cab$ |
| $\ell<c,\ v=K(-\ell,c)\ge b$ | $cba,cab,bca,acb$ |
| $\ell<c,\ v<b,\ a\le k,\ b\le K(\ell,c),\ a\le K(-v,b)$ | $cba,acb$ |
| otherwise | $cba$ |

Equality at a copying threshold counts as copying. The two cases use the [unanimous path](../late/quarter.md) and the [two-history comparison](../descending/README.md), respectively.

### Prefix tests before scoring completions

With the strongest third or fourth there are $2\cdot6\cdot5\cdot4=240$ four-voter prefixes. Ordering the last pair leaves three completions with the strongest third. [Two suffice](../positions/final_three.md) with the strongest fourth. Those initial counts fall to at most eight scores by the [full theorem](../EIGHT_ORDERS.md), and four for $C\ge3/2$. The [position audit](../positions/check.py) checks the selector against exhaustive maximizers and ties. The [new exclusions](../positions/openings_seven.md) count high voters among the first four. The [refined spacing test](../suffix_refined/opening.md) uses the opener and fourth voter to screen further informative suffixes.

The [opening tests](../positions/openings_seven.md) further remove a strongest-third prefix with fourth ability at most $a_7/2$, including among the starting orders. When the strongest acts fourth, a decreasing opening is impossible for a fully informative optimum if the largest remaining voter is at most $a_7/2$. Stronger tests also use the ability of the opener and the order of the suffix. Counts **informative_prefixes** and **informative_tails** record these screens. Every starting order has an increasing pair. The additional rules for fully informative voters leave the recovery of tied copier placements unchanged.

When $2a_2>a_7$, the [high-ability proof](../EIGHT_ORDERS.md) gives seven representatives, three when $2a_7\ge3a_6$. The all-high clustered shortcut remains available.

When $2a_2\le a_7<2a_3$, the [two-weak theorem](../positions/two_weak.md) reduces the search to six representatives, three if $2a_7\ge3a_6$. The selector scores these directly and recovers all tied copier placements.

## Screening all completions of a prefix

Start with the best value attained by any chosen initial family. Consider ordered prefixes $A$ of length four. Omit those with a deterministic vote at any of their four positions, meaning that it copies on every live history. By [deferral](../opening/README.md) every optimum can be changed by moving such voters to the end until its first four are informative, with equality throughout. A shorter informative block with only copies remaining cannot be optimal.

For the other prefixes let $B(A)$ denote the expected half absolute bias after four votes. Let $a<b<c$ be the unused abilities. We bound the gains beyond $B(A)$ separately on histories of mass $m_h$. Write $u$ for absolute bias and $g(b,u)=(b-u)_+^2/(4b)$. Use the [posterior formulas](../regimes/separated.md).

* At a majority the bound is zero. At a 3–1 tally use the exact remaining gain for $cba$ by the [suffix theorem](../suffix/README.md).
* At a tie with $u\ge c$ the bound is zero. Otherwise take $g(c,u)$ plus the largest of the following quantities.

For $cba$ take
$$
 \sum_{v=\pm u:\,K(v,c)<b}P(v,c)
 \left[g(b,K(v,c))+\mathbf1_{K(-K(v,c),b)<a}\frac{a^2}{27b}\right].
$$
Sum over both votes even if $u=0$. After $c$ the leader is the posterior favorite. Voter $b$ adds the displayed gain, and the final voter matters only after dissent. With $r=K(v,c)<b$, put $D=2-r(b+r)$ and $s=(b-r)/(aD)$. The last gain is $a^2 D^2 s(1-s)_+^2/(16b)\le a^2/(27b)$.

For each $(x,w)=(a,b),(b,a)$ include the following quantity only if $u<x$,
$$
 \frac{(x^2-u^2)(1-u^2)^2}{4c[(2-u^2)^2-u^2x^2]}
 +\mathbf1_{K(-x,c)<w}\frac{w^2}{27c}.
$$
This covers $xcw$. After $x$, voter $c$ is informative. The first term is the increase in expected squared bias from observing $x$, divided by $4c$. The second bounds the last gain as before, since the magnitude just before $c$ is at most $x$. When $u\ge x$, $cba$ weakly dominates $xcw$ at this history. All other suffixes reduce to these three by ordering the last pair.

Denote the resulting upper bound on additional gain at history $h$ by $U_h$. Discard the prefix if
$$
 \tfrac12+B(A)+\sum_h m_h U_h
$$
is strictly below the incumbent. Taking different maxima at different histories is permissible for this upper bound only. For a surviving prefix score the single fixed suffix $cba$, and score $xcw$ only if some tied history has $u<x$. Keep the best score and all maximizing representatives, updating the incumbent. These operations preserve at least one maximizer for every globally optimal informative prefix.

**One further exclusion.** When some tied history has $u<a$, [the two-suffix mixture](../five/six.md) strictly excludes $acb$ if $b$ always copies on descendants of ties. To test this, let $u_*$ be the largest tied magnitude below $c$. After $a$, the largest resulting magnitude among these histories is $v=K(u_*,a)$ for $u_*<a$ and $v=u_*$ otherwise. A dissent by $c$ after confirmation gives the minimum possible bias magnitude $K(-v,c)$ on a live 3–3 history, by posterior monotonicity. At $u\ge c$ the votes all copy. Thus keep $acb$ only if $K(-v,c)<b$. Equality uses copying. If the strongest acts fourth with $C\ge2$, the same necessary test applies to $bca$ with $a,b$ interchanged by the [two-vote observation comparison](../twofold/README.md).

**Ties at $C\ge2$.** The default selector bypasses the prefix loop in this region. At $3456$ the two representative scores are compared explicitly in the three-order rule. At $2456$ only $2456310$ needs scoring. The [conditional equality criteria](../three/README.md#4-all-ties-from-the-three-scores) give all maximizing suffixes in either case. The analytical fallback retains the general three-suffix rule.

## Rank restrictions after deferral

The default selector uses a [full-domain rank theorem](../six_all/README.md). Every informative voter outranks every copier. With four informative voters their first three increase. With five the [full-domain comparison](../five_last/README.md) leaves only `23564,24563,34562,34652,35642,45632`. The separate `five_orders` function returns every maximizing prefix and exact quota-four reliability for the five strongest in increasing input order. The [six-observation theorem](../six_positions/seven.md) implies that every winning informative word of length at most six appears among the winning starting orders. The general default search therefore skips additional candidates as soon as any ballot copies on every live history. It still evaluates each allowed starting order through seven and restores all tied interleavings. The rank screens remain available separately for diagnostics and the analytical fallback.

For $a<b<c$ in the suffix, [two strict comparisons](../suffix_all/README.md) further restrict $acb$. Keep it only when $15b<7a+8c$, there is an informative tie and another history can favor it over $bca$. The latter is either a trailer-favored 3–1 input below $b$ or a tied input $a\le u<c$ where $P(-u,c)g(b,K(-u,c))>F_b(u)/(4c)$ in physical units. Here $F_b$ is the variance increment, zero for $u\ge b$. Keep copying equality in every test.

For each proposed completion of an informative four-vote prefix, mark a voter active if some live input has bias magnitude strictly below its ability. Keep the active voters in order and move the others to the end. In an optimum this gives a canonical optimum with **exactly** the original active subsequence. To see this, defer one copier at a time. Every earlier live vote through the original stopping time keeps its posterior, and an active vote stays active. A new informative input for a previously inactive voter would give a strictly positive additional gain, impossible at equality. This includes the appended voter. After all deferrals the copying tail can be sorted freely.

Thus the following tests exclude only global nonmaximizers. They need not preserve the best value conditional on a suboptimal prefix.

* With [four](../opening/README.md) or [five](../five/README.md) active positions, they must be the strongest four or five, respectively.
* With five active positions the default selector discards a representative whose opener outranks voters two and four, by the [opening exchange](../five_pair/README.md). The analytical fallback omits this computer-assisted restriction.
* With [six](../ranks/README.md), denote the deferred abilities by $x,y,h,b,c,d,w$. Necessarily $\min(b,c,d)>w$. Extend $K(v,t)=v$ on confirmations with $v\ge t$. Write $u=K(x/2,y)$. If $h<w\le u$, then $d>\max(2w,K(b/2,c))$.
* Still with six, if $\min(x,y,h)<w$ and $d\le c/2$, write $U=K(u,h)$. The [suppression test](../ranks/README.md) requires $U<b$, $s=K(-U,b)<c$ and $d>\max(2w,K(-s,c))$.

* With six and $d\le2w$, the [tied-history test](../sixstrong/split.md) forces $w=a_1$. With six and $d<c$, [stopped insertion](../sixstrong/README.md) forces $h>w$. Any of $d\le K(b/2,c)$, $8b\ge7d$ or $L^\prime_+(0)\le0$ forces the six strongest first by [tangency](../sixinsertion/README.md), [curvature](../sixinsertion/curvature.md) or the [derivative test](../sixinsertion/slope.md), respectively. For $c<d$ and $h<w$ the same stopped insertion theorem requires $d>2w$, and $d>c(6-c^2)/(4+2c^2)$ whenever $b\le2c$, $K(-w,b)\ge c$ or $u\ge w$.
* With six, the strongest fourth and $C\ge2$, [both conclusions](../twofold/README.md) are unconditional. We need $d<c$ and $w=a_1$. With regional reductions enabled the [six-vote filter](six_pool.py) also applies the [two-candidate theorem](../twofold/two.md) and its [one-score conditions](../twofold/pool.md). Any optimal representative with six informative votes must maximize the truncated value on those six, since a better list can append $w$ without loss. Deleting a deterministic vote to form this list only permits more observations.

The independent rank screen applies the following rule. In all three cases an inactive suffix voter outranking the fourth rules out the order immediately. Where the rank screen applies, it checks the remaining restrictions before scoring the last vote. Already scored starting orders need no rank screen.

## Recovering all ties in the general fallback

With regional reductions enabled, the general search extracts the informative subsequences of the winning representatives. The [slot rule](../six_all/slots.md) gives every legal interleaving by tally inequalities and copying thresholds. It needs no extra reliability scores. The alternative below is retained as a cross-check with regional reductions disabled.

For each maximizing representative, include all six completions with its prefix that equal the exact optimum. For every resulting order, move its last voter back into each of positions two through four where that voter would be deterministic, leaving the others in order. Include each such predecessor with equal value. Iterate on newly included orders until none remain. This finite procedure recovers every maximizer. Indeed each optimal order has a finite sequence of equality-preserving deferrals ending in a winning informative prefix, and the steps just described reverse that sequence. A first vote cannot be deterministic. Ties found through any other path are genuine by the equality test.

## Integer arithmetic

The [regional audit](regional_audit.py) tests the reductions independently of the current best score. It checks 8,000 informative prefixes across 16 profiles, including the exact case where the weakest-first suffix wins for a fixed prefix. All 3,955 additional suffix exclusions and 8,098 rank exclusions agreed with the independent oracle. It also checked 8,156 nonseed orders with an inactive suffix voter and verified coverage of all optimal informative words by starting orders or fully informative competitors.

The [reference scorer](exact.py) reflects the first vote to the positive side, with conditional mass one and bias half its ability. Each live state stores signed bias $n/d$, mass $md/l$ and a tally. If the next physical ability is $a/b$, the live weighted increment in correctness is
$$
 \frac{m(ad-b|n|)_+^2}{4abd\,l}.
$$
If $ad\le b|n|$, advance the tally deterministically and keep the posterior. Otherwise for a vote of sign $e=\pm1$ let $u=ad+ebn$, $D=2bd^2+en(ad-ebn)$. The child state is
$$
 (n',d',m',l')=(eud,D,mu,4abd^2l).
$$
This follows by multiplying the parent mass by the vote probability. Discard histories after four votes for one side. The sum of increments plus $1/2$ is reliability, since the decisive vote names the posterior favorite. No zero-mass child is created.

At precision $p\ge1$ the code floors each weighted increment after multiplication by $2^p$. There are at most $1,1,2,4,7,10,10$ live histories for successive gain terms after reflection. Thus the resulting integer $H$ satisfies
$$
 H\le 2^p\rho <H+35.
$$
For a prefix bound add 35 to cover the floored first-four and 3–1 contributions and round each weighted tied bound upwards. This produces a strict upper bound, so comparison with the incumbent lower integer using $\le$ is safe. For complete orders, compare exact rational sums whenever the upper integer exceeds the best lower integer. The alternative implementation `joint` integrates signal tails separately in the two states.

[Checks](check_selection.py) compare both modes with the full rational oracle, including complete tie sets. They also check the two retained suffixes against all completions on informative prefixes with strongest fourth, exercise the three-order rule with screening precision set to one bit and test exact copying thresholds. The [counts](screen.csv) distinguish prefix tests, rank exclusions, completed evaluations and tie recovery for the analytical fallback. The last three columns indicate use of the three-order rule, fixed-order evaluations and additional tie tests in the default selector. Some clustered inputs still require all 2,520 orders with descending last pair in the fallback. The dedicated cluster theorem avoids this in its range. These results establish a pointwise rule. The [eight-order argument](../EIGHT_ORDERS.md) addresses global candidate classification separately.
