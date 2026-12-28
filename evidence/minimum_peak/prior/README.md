# Lower endpoint

At size $n=2k+1$ the lower-bound obligation is existential for each profile. It suffices to produce one optimum with the maximum by $k+1$. A tie with a later order does not violate the bound.

* **Three.** For every fixed first voter, putting the last two in decreasing ability order weakly increases reliability. The [last-pair lemma](../../abbreviated/ordering-proof.pdf) in Appendix B conditions on a one-vote lead. Its proof is unchanged with a single prefix vote. Thus either the maximum already votes first or it can vote second.
* **Five.** Apply the same lemma to move a fifth-place maximum to fourth. Appendix C of the same [hand proof](../../abbreviated/ordering-proof.pdf) then strictly improves any suffix $(x,1,w)$ to $(1,x,w)$ after an arbitrary pair, in units of the maximum. The [dependency review](../../n7/audit/inherited_order.md) confirms that the remaining opening and assignment comparisons are unnecessary here.
* **Seven.** By the [audited theorem](../../n7/audit/CONCLUSION.md) some optimum lies among the eight listed words. In each word digit 6 is third or fourth. Only sufficiency is used. The [position theorem](../../n7/positions/README.md) additionally treats all ties.

## Scope of the recheck

The first two implications use the prior hand proof. The third uses the earlier computer-assisted audit. This investigation rechecked the reduction to the cited claims and reran the audit reconciliation, dependency traversal, and selected position, last-pair and suffix calculations. The following commands use the original project tree, its archived inputs and the existing Python environment.

~~~sh
.venv/bin/python3 -B n7/audit/last_review.py bind23
.venv/bin/python3 -B n7/audit/proof_scope.py bind23
.venv/bin/python3 -B n7/audit/late_position.py
.venv/bin/python3 -B n7/audit/position_identities.py
.venv/bin/python3 -B n7/audit/suffix_all.py
~~~

See [reconciliation](last_review.log), [scope](proof_scope.log), [late positions](late_position.log), [identities](position_identities.log) and [suffixes](suffix_all.log). The original audit remains the source for the full certificate runs. The earlier $n=2001$ construction is independent of the new upper bound.
