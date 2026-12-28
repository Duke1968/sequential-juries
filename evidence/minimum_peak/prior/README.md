# Lower endpoint

At size $n=2k+1$ the lower-bound obligation is existential for each profile. It suffices to produce one optimum with the maximum by $k+1$. A tie with a later order does not violate the bound.

* **Three.** The [last-pair lemma](../../symbolic/last/README.md) gives an optimum with the strongest by position two.
* **Five.** The [symbolic theorem](../../symbolic/README.md) gives ADO or DADO as an optimum. Both put the strongest third.
* **Seven.** The [eight-order theorem](../../n7/EIGHT_ORDERS.md) supplies an optimum with the strongest third or fourth.

## Scope of the recheck

The logs below document the [historical audit](https://github.com/Duke1968/sequential-juries/tree/v2.0.0/evidence/minimum_peak/prior) and its original dependencies. Version 3 uses the three arguments just given. This investigation rechecked the reduction to the cited claims and reran the audit reconciliation, dependency traversal, and selected position, last-pair and suffix calculations. The following commands use the original project tree, its archived inputs and the existing Python environment.

~~~sh
.venv/bin/python3 -B n7/audit/last_review.py bind23
.venv/bin/python3 -B n7/audit/proof_scope.py bind23
.venv/bin/python3 -B n7/audit/late_position.py
.venv/bin/python3 -B n7/audit/position_identities.py
.venv/bin/python3 -B n7/audit/suffix_all.py
~~~

See [reconciliation](last_review.log), [scope](proof_scope.log), [late positions](late_position.log), [identities](position_identities.log) and [suffixes](suffix_all.log). The original audit remains the source for the full certificate runs. The earlier $n=2001$ construction is independent of the new upper bound.
