# Optimal voting orders by voter ability in the Alpern–Chen sequential jury model

Donglei Du, University of New Brunswick

## Proofs and dependencies

The single manuscript contains the analytical proof for five voters in Appendix B and the proof for seven in Appendix C. Numerical digits in a rank word start at zero. Position counts start at one.

The supporting files preserve the v3.0.0 evidence. Its historical summaries describe an earlier proof. The current five-voter theorem and the strict four-observation comparison are proved in the manuscript. The historical symbolic engine and the standalone transfer note are unnecessary for these arguments. The seven-voter and larger-jury certificates retain their original assumptions and computational dependencies.

## Checks specific to this manuscript

From the ancillary directory, run `python3 -B check_consolidation.py` with SymPy. It tests the five-voter tie rule directly against all 120 orders at each of 256 profiles, checks the ordering of observed triples and quadruples, and verifies 17 algebraic identities. These are diagnostics. Appendices A to C give the arguments.

## Restore the evidence

Run the following from the ancillary directory with Python 3.10 or later and a new destination.

```sh
python3 restore.py evidence
cd evidence
```

Restoration requires only the Python standard library. The two JSON Lines files store the complete proof tree as text and base64 records. No separate PDF is needed for restoration. Check the 3,359 evidence files against `SHA256SUMS` in the restored directory.

Use Python with NumPy, SciPy and SymPy for the complete set of commands below. The compiled checks require Bash and a C++20 compiler with signed 128-bit integers. A tested environment used Python 3.14, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0 and Apple Clang 17. The arithmetic proofs and exact checks do not depend on floating-point search outcomes. Some historical scripts assume a Unix shell or the macOS SDK. The integrated minimum-size driver selects its compiler from CXX or c++.

## Checks by result

Start from the restored directory. These commands use the current Python interpreter. A nonzero status, failed guard, overflow, unresolved terminal box or mismatch with a required transcript invalidates the corresponding run.

### Ballot formulas and five voters

Run `python3 -B examples.py` to check the stopped gain and the rational examples. The mathematical comparisons in Appendix B require no external code.

### Seven voters

Use Appendix C for the derivation. The historical [route inventory](https://github.com/Duke1968/sequential-juries/blob/v3.0.0/evidence/n7/PROOF-V3.md) and its cited files supply the detailed computer-assisted reductions. The quota-three input now comes from Appendix B. Its Parts C through E give the strict comparisons in the four-observation argument. The benchmark after copied agreement is handled directly in Appendix C.

~~~sh
python3 -B n7/opening/identities.py
python3 -B n7/opening/check.py
python3 -B n7/pair/check.py
~~~

The next commands reconcile the archived seven-voter computations and test exact likelihoods. Historical ledgers describe the original proof and retain their original hashes. In particular, `n7/EIGHT_ORDERS.md` and `n7/README.md` are fixed inputs to the revision audit. The older five-voter stages in `proof_scope.py` describe the historical baseline. The version 3 proof uses the symbolic inputs above. Historical relative links to the earlier analytical derivation can be followed in the [v2 audit tree](https://github.com/Duke1968/sequential-juries/tree/v2.0.0/evidence/n7/audit).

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

### Structural restrictions on the strongest voter

Section 5 and Appendices A and F give the final-pair, insertion and dominant-voter results. Appendix G forces an early block for every odd size from 21. Appendix I prescribes the strongest voter’s position for sufficiently large juries.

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

The evidence retains the filenames and digests of the archived edition. Historical labels and older derivations in those records identify the computations that were checked. Use the proof dependencies given in this manuscript.

The independent deficit calculations for 27, 29 and 31 explicitly check that each corrected grid numerator is nonnegative before integer division. No endpoint clipping is needed. The three guarded runs reproduce the recorded comparisons. The calculations rely on the proofs, code, arithmetic and execution environment. They have not been formalized in a proof assistant. No inference about monotonicity in jury size enters the bound 9 through 27.
