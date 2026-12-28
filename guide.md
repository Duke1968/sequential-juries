# Optimal voting orders for honest sequential juries

Donglei Du, University of New Brunswick

## Reading the proofs

The paper uses one-based positions. A rank word such as 13420 denotes abilities with subscripts 2, 4, 5, 3, 1, in that order. The tables of two-class counterexamples use one-based voter numbers as marked. ADO is 23410 at five and 3456210 at seven. DADO is 13420 at five.

The [paper](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/main.pdf) uses the [28-page symbolic proof](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/five-symbolic.pdf) for both five and seven jurors. Section 4.2 includes the strict four-observation comparison, also available as a [two-page note](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/seven-transfer.pdf). The standalone note uses the same Appendices F–H as the paper. These two PDFs are in `paper/` on GitHub, at the top level of the research archive and in `anc/` in the arXiv source.

## Restoring the files

The [GitHub repository](https://github.com/Duke1968/sequential-juries) contains the expanded proof tree. The [v3.0.1 release](https://github.com/Duke1968/sequential-juries/releases/tag/v3.0.1) fixes the edition used in the manuscript. From a checkout of this version or the extracted `research-materials.zip`, run `cd evidence` and skip to [Checks by result](#checks-by-result).

If using the arXiv source, run the following from the ancillary directory with Python 3.10 or later. Choose a new output directory. The command only writes the files and checks their SHA-256 digests.

```sh
python3 restore.py evidence
cd evidence
```

Restoration requires only the Python standard library. The two JSON Lines files store the complete proof tree as text and base64 records. No separate PDF is needed for restoration. Check the 3,362 evidence files against `SHA256SUMS` in the restored directory.

Use Python with NumPy, SciPy and SymPy for the complete set of commands below. The compiled checks require Bash and a C++20 compiler with signed 128-bit integers. A tested environment used Python 3.14, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0 and Apple Clang 17. The arithmetic proofs and exact checks do not depend on floating-point search outcomes. Some historical scripts assume a Unix shell or the macOS SDK. The integrated minimum-size driver selects its compiler from CXX or c++.

## Checks by result

Start from the restored directory. These commands use the current Python interpreter. A nonzero status, failed guard, overflow, unresolved terminal box or mismatch with a required transcript invalidates the corresponding run.

### Ballot formulas and five voters

```sh
python3 -B examples.py
sh symbolic/run.sh --python-only
```

The first command uses the Python standard library to check the stopped gain identity and all permutations at the example profiles. The second requires NumPy, SciPy and SymPy. It runs `scripts/verify.py` as a diagnostic and checks the symbolic reductions in A–H. For Appendix I, `symbolic/bitproof/replay.py` independently reconstructs all 62,376 integer coefficients on 2,578 pieces, including the 282 coefficients for the inactive cases. The final step, `symbolic/assembly.py`, checks termination and the reduction of all 120 orders against `symbolic/orders.csv`. The proof of sufficiency uses exact polynomial inequalities throughout the continuous domain. Point tests are diagnostics.

For a separate regeneration with Clang C++20, run `sh symbolic/run.sh` from the same directory. This also compares the regenerated coefficient list byte for byte with `symbolic/bitproof/terminal.txt`. The [version 2 replay](https://github.com/Duke1968/sequential-juries/blob/v3.0.1/edition-checks/five-symbolic.txt) records this run.

The [first release](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0) and [second release](https://github.com/Duke1968/sequential-juries/releases/tag/v2.0.0) preserve the earlier analytical proof. Version 3 has no mathematical dependence on that supplement.

### Seven voters

Start with the [version 3 proof map](https://github.com/Duke1968/sequential-juries/blob/v3.0.1/evidence/n7/PROOF-V3.md). The ordinary five-voter maximum in `n7/pair/gap.md`, `n7/single/README.md` and `n7/weak_search/insertion.md` follows from the symbolic theorem. For the strict comparison, see Section 4.2 and `n7/four_rotation/README.md`. These commands check the opening identities, transfer and weak-pair examples.

~~~sh
python3 -B n7/opening/identities.py
python3 -B n7/opening/check.py
python3 -B n7/four_rotation/check_transfer.py
python3 -B n7/pair/check.py
~~~

The new transfer check covers eight identities, 5,720 grid comparisons, 855 threshold and scale cases and 803 direct stopping comparisons. The proof in the paper supplies the continuous inequalities.

The next commands reconcile the archived seven-voter computations and test exact likelihoods. Historical ledgers describe the original proof and retain their original hashes. In particular, `n7/EIGHT_ORDERS.md` and `n7/README.md` are fixed inputs to the revision audit. The older five-voter stages in `proof_scope.py` describe the historical baseline. The version 3 proof uses the symbolic inputs above. Historical relative links to the earlier analytical derivation can be followed in the [v2 audit tree](https://github.com/Duke1968/sequential-juries/tree/v2.0.0/evidence/n7/audit).

```sh
python3 -B n7/audit/revisions.py
python3 -B n7/audit/receipts.py
python3 -B n7/audit/last_review.py bind23
python3 -B n7/audit/stage_status.py bind23
python3 -B n7/audit/proof_scope.py bind23
python3 -B n7/audit/repeat_checked.py bind23
python3 -B n7/audit/likelihood.py
python3 -B n7/audit/sharp_regions.py
python3 -B n7/audit/selector_cells.py
```

The inventory checks 351 accepted routes. It reads recorded outcomes. To recompute a subset or launch the full traversal, use a fresh destination label for each command. The complete run can take many hours and needs additional disk space.

```sh
python3 -B n7/audit/repeat_checked.py bind23 --dest subset01 --tasks py/moment/identities py/opening/identities
python3 -B n7/audit/repeat_checked.py bind23 --dest full01 --all
```

Seven programs append CPU time to 214 success markers. The checked launcher compares every mathematical field in order and verifies the number of timing fields in each program. Raw logs and their SHA-256 digests retain all timings. The original launcher remains available for the historical audit.

The audited driver compares every ordered result, ignoring only 214 final CPU-time fields emitted by seven shell jobs. The historical driver remains in the archive. Check the current files from this directory. Three logs of superseded failures contain shortened directory paths. All 351 accepted logs match their original hashes.

~~~sh
python3 -B n7/audit/history_checked.py
~~~

Six auxiliary suites require frozen identifiers or citations. The following optional commands check the substitutions against the original archive and run those suites in temporary copies. Choose unused batch names on a repeat run. The archival citation checks do not enter the v3 five-voter proof.

~~~sh
for group in bounds six witness-tests four-recheck strict-ties audit-bridges
do
  python3 -B n7/audit/v3_aliases.py --batch "history-$group" "$group" || exit 1
done
~~~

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

### Structural restrictions on the strongest voter

Sections 2 and 7 prove the two-ballot comparison, insertion inequality, probability bounds and the exact rule when the strongest ability is at least three times the second highest. Section 8 forces an early block for every odd size from 21. Section 10 forces an exact position in a growing range from the quota onward.

~~~sh
python3 -B general_order/verify.py
python3 -B general_order/check_final_pair.py
(cd opening_general && python3 -B exact_core.py && python3 -B check_original.py)
(cd peak_window && python3 -B check.py)
python3 -B peak_window/profile.py --k 1000 --ell 3 | cmp - peak_window/profile-2001.csv
~~~

The analytical arguments are in the paper. The scripts check identities, constants and finite witnesses. In `peak_window/profile-2001.csv`, retain the exact exponent representation. Rounding to double precision would destroy the profile. At this profile every optimum places the strongest voter at position 1,003.

### Late strongest voter and complementary bounds

```sh
(cd peak_bound && python3 -B check.py)
python3 -B minimum_peak/replay.py
python3 -B minimum_peak/replay.py --frontier --extended --diagnostics
python3 -B minimum_peak/replay.py --wide
```

The first command checks auxiliary inequalities for the earlier large-jury construction preserved as supporting material. The second includes the two 27-voter searches. The third includes the three-quarters theorem and zero-scale evaluation tests. The fourth covers additional low-voter and late-position tests plus the 2,638 local competitors. To include the separate examples at 29, 31 and 33 as well, run `python3 -B minimum_peak/replay.py --all --diagnostics` in place of the last three commands. Floating-point screens are documented in `minimum_peak/search/README.md` and `minimum_peak/search/folding/README.md`. They do not establish a minimum.

## Edition and scope

The distribution uses DADO in the paper, supplements and current reader-facing files. Earlier snapshots inside the historical archives under `tmp/n7/independent_audit/` retain the original bytes and terminology so that their published source digests can be checked. The edited stage tables reflect the terminology change in their prose references. Local user directories were stripped from launch descriptions and obsolete failure traces. Use the current manifest for this edition. Audit results and the preserved source archives can be reconciled with the commands above.

The independent deficit calculations for 27, 29 and 31 explicitly check that each corrected grid numerator is nonnegative before integer division. No endpoint clipping is needed. The three guarded runs reproduce the recorded comparisons. The calculations rely on the proofs, code, arithmetic and execution environment. They have not been formalized in a proof assistant. No inference about monotonicity in jury size enters the bound 9 through 27.
