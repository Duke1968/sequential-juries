# Signed-vote audit of the near-equality tests

The formal interval checks orient the public sign positively. The supplemental checks instead count positive and negative ballots separately.

* [Single low voter](gradient_stress.py) checks 1,512 one-sided finite differences. A noninitial low ability is chosen using a rational posterior from a reachable prefix and capped at the boundary of the range. [Output](gradient_stress.log).
* [Two low voters](signed_two_low.py) differentiates the defining signal integral at its cut. At an active-to-copy threshold it uses directional derivatives, retaining the continuation of a disappearing branch if that branch has a nonzero mass derivative. It checks 7,812 directions across 1,512 numerical profiles and 294 comparisons of the last pair. [Output](signed_two_low.log).
* [Exact rational checks](exact_two_low.py) cover 186 directions at zero scale and a separate example. [Four symbolic identities](pair_audit.py) check the final-pair argument. [Exact output](exact_two_low.log) and [symbolic output](pair_audit.log).

## Why a swap can fail

Consider this ordered vector of normalized abilities
$$
(2^{-32},2^{-20},1-6/2048,1-5/2048,1-4/2048,1,
    1-3/2048,1-2/2048,1-1/2048).
$$
Swapping the maximum from sixth to fifth lowers the zero-scale expected magnitude by approximately $0.0000104242$. Putting the seven high voters first in decreasing order and appending the two low voters in their original order raises it by approximately $0.0413526$. The signs are checked exactly. Both strict comparisons persist under sufficiently small positive common scaling, by continuity of the finite recursion including the copying boundaries. Thus a rule requiring improvement by the indicated swap would fail inside the region covered by the [two-low theorem](two_low.md).

These sample checks support the implementation. Coverage of the continuous domains comes from the interval certificates. The [replay script](../replay.py) runs these checks with the diagnostics flag.
