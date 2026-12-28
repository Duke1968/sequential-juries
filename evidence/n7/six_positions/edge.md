# Independent audit of the six-vote screens

**Finding.** No missing optimum or tie found. The [prepending lemma](prepend.md) is an intermediate step in the [exclusion of a copying fourth voter](../six_wtail/copy.md).

* [Six votes](../single/rule.py). The [representative theorem](seven.md) allows the selector to restore omitted ties by testing final-pair reversals of winners.
* [Seven votes](../core/select_order.py). Retain each optimal informative word of length at most six through the starting orders. The [insertion test](../core/copy_slots.py) restores its interleavings.

At $(1,2,75,76,82,100)/500$, both $456231$ and $456132$ have active word $4563$. The stronger fourth-voter comparison now rejects both. Neither wins. $245631$ wins uniquely. The tests demonstrate rank-two copying without asserting existence of a rank-two copying optimum.

[Exact tests](edge.py) cross $w=s$, $2w=M$ and $3y=2M$ on both sides and at equality. They scan 720 words on 17 profiles and 5,040 words on eight extensions by $10^{-10}$. Winner scores also use independent state likelihoods. These are diagnostics.

Run `python3 -B n7/six_positions/edge.py`.
