# Independent computer-assisted audit

Start with [conclusion and limitations](n7/audit/CONCLUSION.md) and
[theorem](n7/EIGHT_ORDERS.md). This verification relies on exact symbolic
calculations and finite outward-rounded interval traversals. The original
package and superseded evidence are preserved.

Snapshot bind23 has 0 unfinished jobs. See n7/audit/README.md,
n7/audit/obligations.tsv and n7/audit/evidence-bind23.tsv.

Run these from the extracted directory with the project Python dependencies.

    python3 -B scripts/verify.py
    python3 -B n7/audit/receipts.py
    python3 -B n7/audit/bind.py --snapshot local_review
    python3 -B n7/audit/reconcile.py bind23 --extracted
    python3 -B n7/audit/stage_status.py bind23
    python3 -B n7/audit/ratio_closure.py bind23
    python3 -B n7/audit/copier_closure.py bind23
    python3 -B n7/audit/secant_mesh.py
    python3 -B n7/audit/six_review.py --replay all
    python3 -B n7/audit/regional_review.py --replay all
    python3 -B n7/audit/compiler_evidence.py --replay all
    python3 -B n7/audit/av_table.py
    python3 -B n7/audit/bh_table.py
    python3 -B n7/audit/proof_scope.py bind23
    python3 -B n7/audit/late_review.py retrospect02
    python3 -B n7/audit/python_products.py
    python3 -B n7/audit/repeat.py bind23
    python3 -B n7/audit/dispatch_history.py
    python3 -B n7/audit/shift_review.py
    python3 -B n7/audit/last_review.py bind23
    python3 -B n7/audit/revisions.py


The preserved original is tmp/n7/independent_audit/initial/baseline.zip.
Only finished logs are packaged. Baseline SHA-256 is a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244.
Use separate fresh batch names for reruns. The manifest covers all files
except itself. It detects accidental changes and is unsigned.
