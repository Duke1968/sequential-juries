# Sixty representatives with exactly four weak voters

Assume $2a_4\le M=a_7<2a_5$. Digits are zero-based ranks. Let $i,j$ be distinct elements of $\{0,1,2,3\}$. In each row let $a<b<c$ denote the unused ranks.

| Prefix | Suffixes to evaluate | Count |
|---|---|---:|
| $i465,\ i564$ | $cba,\ bca$ | 16 |
| $i456$ | $cba,\ bca$ | 8 |
| $ij56$ | $cba,\ bca$ | 24 |
| $ij46$ | $cba$ | 12 |

**Theorem.** The unrestricted maximum equals the maximum over this table. Every optimal order with seven informative voters belongs to it. If $2M\ge3a_6$, omit the first row. If $8M\ge13a_6$, use the [four-order theorem](../four_close/README.md).

**Proof.** If there is a copier in some optimum, the [six-list theorem](../six_positions/seven.md) supplies an optimal representative by appending rank 0. The only one of those six missing here is $4563210$. That order is excluded by the [fourth-voter restriction](../seven_thirdlow/copier.md) since rank 3 is weak. For a seven-informative optimum [the last pair decreases](../suffix/README.md). This leaves $cba,bca,acb$. The [position theorem](../positions/README.md) leaves the strongest third or fourth, and forces fourth at $2M\ge3a_6$.

* **Strongest third.** The [fourth voter](../seven_thirdlow/README.md) and [one opening voter](../q4third/README.md) exceed half. This makes all suffix voters weak, so [the second voter exceeds half](../q4thirdinc/README.md). Thus the first row lists every possible prefix. Write $y,w$ for the second and fourth abilities divided by $M$. The [fixed-prefix comparison](../q4thirda/README.md) excludes informative $acb$ if $w\ge7/8$ or both $w\ge27/32$ and $y-w\le1/32$. On $w\le7/8$ with $w\le27/32$ or $y-w\ge1/32$, the [global comparison](../q4thirddirect/README.md) excludes it by allowing a different prefix. This distinction is necessary. At $(1,2,3,4,10,12,14)/28$, $3564021$ wins its prefix strictly but loses to $3456210$ by more than $3/1000$.
* **Strongest fourth.** At least [one of the first three](../weak_triple/README.md) exceeds half. Suppose the third is weak. If both earlier voters exceed half, [inserting a weak voter](../q4xy/README.md) gives a strict improvement. If only one does, it [cannot be first](../q4opener/README.md). If it is second, the [one-high suffix result](../q4suffix/README.md) and [direct comparison at the omitted tie](../t4y/README.md) first remove informative $acb$, then [moving both strong voters forward](../q4y/README.md) strictly improves either surviving completion. The third voter must therefore exceed half.
* If **both** nonmaximal high voters precede the strongest, the [opening comparison](../seven_fourinc/README.md) and [middle exchange](../q4yz/README.md) force an increasing triple. The [weak suffix theorem](../suffix_half/README.md) gives exactly the stated two candidates for $i456$.
* Otherwise **one high voter remains**. The first two voters are weak. Again [two suffixes suffice](../q4suffix/README.md) by [pairing the two histories after $++-$](../t4leader/README.md) when the largest suffix voter has normalized ability above the tie magnitude. Use the [ratio theorem](../four_close/README.md) first if $13a_6\le8M$. For $ij46$ the $bca$ completion places rank 5 sixth and loses strictly by [exchanging third and sixth](../q4zd/README.md). This leaves the last two rows. No assumption orders $i$ and $j$.

The [selector](../core/select_order.py) restores copier ties by [interleaving tests](../six_all/slots.md). The bound counts reliability evaluations before tie restoration. The [independent enumeration](check.py) verifies the table, all maximizing sets and scores on 58 unrestricted scans, including 24 tied profiles. Run `python3 -B n7/sixty/check.py` at the project root. The [full driver](../run.sh) includes the constituent interval proofs and the middle exchange's 2,250-coefficient polynomial check. The [next reduction](../fortyfour/README.md) removes 16 more representatives and restricts both strongest-third prefixes.
