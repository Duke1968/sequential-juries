# Optimal voting orders for honest sequential juries

Donglei Du, University of New Brunswick

## Reading the proofs

The paper uses one-based positions. A rank word such as 13420 denotes abilities with subscripts 2, 4, 5, 3, 1, in that order. The tables of two-class counterexamples use one-based voter numbers as marked. ADO is 23410 at five and 3456210 at seven. DADO is 13420 at five.

For five voters the primary proof is `five-symbolic.pdf` (28 pages). The [verification sources](https://github.com/Duke1968/sequential-juries/tree/v2.0.0/evidence/symbolic) follow its appendices A–I. The original `five.pdf` (148 pages) gives an optional hand-verifiable proof of the same sufficiency result. The copy in `abbreviated/ordering-proof.pdf` is identical. Both PDFs are in `paper/` on GitHub, at the top level of the proof archive and in `anc/` in the arXiv source.

## Restoring the files

The [GitHub repository](https://github.com/Duke1968/sequential-juries) contains the expanded proof tree. The [v2.0.0 release](https://github.com/Duke1968/sequential-juries/releases/tag/v2.0.0) fixes the edition used in the manuscript. From a checkout of this version or the extracted `research-materials.zip`, run `cd evidence` and skip to [Checks by result](#checks-by-result).

If using the arXiv source, run the following from the ancillary directory with Python 3.10 or later. Choose a new output directory. The command only writes the files and checks their SHA-256 digests.

```sh
python3 restore.py evidence
cd evidence
```

Restoration requires only the Python standard library. The two UTF-8 JSON Lines indexes in the arXiv source preserve paths, text and digests. Binary historical snapshots are base64 records. Keep `five.pdf` beside `restore.py` to restore the identical copy in the analytic archive. Each line names one relative path. The evidence directory contains a SHA256SUMS manifest.

Use Python with NumPy, SciPy and SymPy for the complete set of commands below. The compiled checks require Bash and a C++20 compiler with signed 128-bit integers. A tested environment used Python 3.14, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0 and Apple Clang 17. The arithmetic proofs and exact checks do not depend on floating-point search outcomes. Some historical scripts assume a Unix shell or the macOS SDK. The integrated minimum-size driver selects its compiler from CXX or c++.

## Checks by result

Start from the restored directory. These commands use the current Python interpreter. A nonzero status, failed guard, overflow, unresolved terminal box or mismatch with a required transcript invalidates the corresponding run.

### Ballot formulas and five voters

```sh
python3 -B examples.py
sh symbolic/run.sh --python-only
```

The first command uses the Python standard library to check the stopped gain identity and all permutations at the example profiles. The second requires NumPy, SciPy and SymPy. It runs `scripts/verify.py` as a diagnostic and checks the symbolic reductions in A–H. For Appendix I, `symbolic/bitproof/replay.py` independently reconstructs all 62,376 integer coefficients on 2,578 pieces, including the 282 coefficients for the inactive cases. The final step, `symbolic/assembly.py`, checks termination and the reduction of all 120 orders against `symbolic/orders.csv`. The proof of sufficiency uses exact polynomial inequalities throughout the continuous domain. Point tests are diagnostics.

For a separate regeneration with Clang C++20, run `sh symbolic/run.sh` from the same directory. This also compares the regenerated coefficient list byte for byte with `symbolic/bitproof/terminal.txt`. The [version 2 replay](https://github.com/Duke1968/sequential-juries/blob/v2.0.0/edition-checks/five-symbolic.txt) records this run.

The optional analytic route is indexed by `abbreviated/README.md`. Version 1 used that route in the paper. Its [original release](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0) remains available.

### Seven voters

The ordinary five-juror maximum identity used in `n7/pair/gap.md` and `n7/single/README.md` follows from either five-juror proof. The four-vote rotation in `n7/four_rotation/README.md` also needs individual lemmas K, AJ, AC and AH. Their original sources remain in `abbreviated/`. See `n7/audit/copier.md` for the dependency map. The seven-juror interval certificates and audit are unchanged.

Begin with `n7/EIGHT_ORDERS.md`, `n7/audit/CONCLUSION.md`, `n7/audit/revisions.tsv` and the final bind23 tables. Earlier progress notes and the archived failed attempts record their own stages. The following commands verify the corrections, receipts, coverage and invocation inventory. They also compute the witness scores, regional and tie tests.

```sh
python3 -B n7/audit/revisions.py
python3 -B n7/audit/receipts.py
python3 -B n7/audit/last_review.py bind23
python3 -B n7/audit/stage_status.py bind23
python3 -B n7/audit/proof_scope.py bind23
python3 -B n7/audit/repeat.py bind23
python3 -B n7/audit/likelihood.py
python3 -B n7/audit/sharp_regions.py
python3 -B n7/audit/selector_cells.py
```

The inventory checks 351 accepted routes. It reads recorded outcomes. To recompute a subset or launch the full traversal, use a fresh destination label for each command. The complete run can take many hours and needs additional disk space.

```sh
python3 -B n7/audit/repeat.py bind23 --dest subset01 --tasks py/moment/identities py/opening/identities
python3 -B n7/audit/repeat.py bind23 --dest full01 --all
```

For the critical ratio and the examples in which the winner changes, run

```sh
python3 -B n7/sharp/verify.py
python3 -B n7/critical/tied.py
python3 -B n7/critical/slopes.py
python3 -B n7/critical/interval.py
python3 -B n7/four_close/pieces.py
python3 -B n7/four_close/switches.py
python3 -B n7/positions/boundary.py
python3 -B n7/regimes/cluster.py
```

### Four restrictions

```sh
python3 -B n9/conjecture.py
(cd weakest_last && python3 -B verify.py --all --both && python3 -B mechanism.py && python3 -B independent/check.py)
(cd properties_2_4 && python3 -B exact.py && python3 -B independent/forward.py && python3 -B verify.py && python3 -B independent/run_odds.py && python3 -B audit.py)
```

The first command counts the proposed family. The second checks both nine-voter profiles. The last command combines the odd-type asymptotics and interval comparisons over explicit rational bands.

### Late strongest voter and complementary bounds

```sh
(cd peak_bound && python3 -B check.py)
python3 -B minimum_peak/replay.py
python3 -B minimum_peak/replay.py --frontier --extended --diagnostics
python3 -B minimum_peak/replay.py --wide
```

The first command checks auxiliary inequalities for the all-size construction. The second includes the two 27-voter searches. The third includes the three-quarters theorem and zero-scale evaluation tests. The fourth covers additional low-voter and late-position tests plus the 2,638 local competitors. To include the separate examples at 29, 31 and 33 as well, run `python3 -B minimum_peak/replay.py --all --diagnostics` in place of the last three commands. Floating-point screens are documented in `minimum_peak/search/README.md` and `minimum_peak/search/folding/README.md`. They do not establish a minimum.

## Edition and scope

The distribution uses DADO in the paper, supplements and current reader-facing files. Earlier snapshots inside the historical archives under `tmp/n7/independent_audit/` retain the original bytes and terminology so that their published source digests can be checked. The edited stage tables reflect the terminology change in their prose references. Local user directories were stripped from launch descriptions and obsolete failure traces. Use the current manifest for this edition. Audit results and the preserved source archives can be reconciled with the commands above.

The independent deficit calculations for 27, 29 and 31 explicitly check that each corrected grid numerator is nonnegative before integer division. No endpoint clipping is needed. The three guarded runs reproduce the recorded comparisons. The calculations rely on the proofs, code, arithmetic and execution environment. They have not been formalized in a proof assistant. No inference about monotonicity in jury size enters the bound 9 through 27.
