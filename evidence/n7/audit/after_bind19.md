# Audit checkpoint 19

[Evidence](evidence-bind19.tsv) and [stage ledger](stages-bind19.tsv) preserve an intermediate result. All 18 outstanding shell runs feed the six-observation proof. The universal eight-order conclusion and all-tie shortcut remain open in this audit.

| Check | Result |
|---|---|
| Fresh shell executions | 181 of 199 complete at binding |
| Primary Python and shell assignments | 219, with 127 supplementary checks |
| Independent scripts | 148 distinct checker names |
| Large-ratio subproof | 47 drivers reviewed, no outstanding replay |
| Reconciliation | 355 ledger rows, 68 direct passes re-parsed, 356 binding rows including the replacement |
| Proof inventory | 1,433 inputs, 10 changes, 103 declared helper dependencies |

[Checkpoint](../../ado-n7-audit-in-progress-bind19.zip) has 2,881 entries. SHA-256 `28ba50af452346bf8945385284f84388a31612746678282c0bcd688ce3a599ec`. Clean extraction passed all four gate scripts. It also passed receipts, deferred, obligations, bind, reconcile, extra_roles, stage_status and ratio_closure. Rebuilding the ledger from transcripts preserved every field apart from identifying omitted in-progress directories as queued. The binding itself matched byte for byte.

[Provenance and limits](README.md#copier-dependencies-and-bind19) include the interrupted recording and missing harness versions. Archived application inputs and recorded command lines remain available. The alternate [ACB traversal](acb_domain.md) shares a pointwise comparison. [Peer checks](acb_point_review.md) test that comparison independently on selected inputs.
