# Verification of the integrated edition, v4.0.0

The [versioned repository](https://github.com/Duke1968/sequential-juries/tree/v4.0.0/v4) contains the [replay outputs](https://github.com/Duke1968/sequential-juries/tree/v4.0.0/v4/checks), the [large tables](https://github.com/Duke1968/sequential-juries/tree/v4.0.0/v4/tables) and the [SHA-256 manifest](https://github.com/Duke1968/sequential-juries/blob/v4.0.0/v4/SHA256SUMS). Each row in [claims.tsv](claims.tsv) identifies a claim, its page, proof, inputs, checks and extent of replay. The appendix guide is on p. 26.

**[UNVERIFIED] Lean.** Formal verification was waived for this edition. The paper uses analytical arguments, rational and symbolic calculations and computer-assisted inequalities. A successful executable checks its stated inputs. It does not certify a reduction in the surrounding mathematics.

## Reconstructing the evidence

From the top level of the extracted submission run the following commands. Use a fresh destination outside the source tree. Python 3.11 or newer is recommended.

```sh
python3 -B anc/unpack.py ../evidence
python3 -B anc/check_routes.py ../evidence
python3 -B anc/profile.py
python3 -B anc/neighborhood.py
```

The submission includes all TeX inputs, code and proof records. Restoration first checks 3,360 historical files, then overlays the v4 records. It also installs a copy of `check_consolidation.py` beside the supplementary audit scripts under `audit/anc/`. The 357 large precomputed Model II tables are separate. Omitting them prints an explicit warning and permits the inventory check. To include them, run the following from the **repository's v4 directory**, with another new destination.

```sh
python3 -B source/anc/unpack.py ../full-evidence --tables tables
python3 -B source/anc/check_routes.py ../full-evidence
```

Each JSON Lines record authenticates the restored bytes by SHA-256. [proof-sources.tsv](proof-sources.tsv) identifies the original TeX inputs to the added derivations. Their digests refer to the texts before editorial integration. The source edition and the restored archives serve different purposes. Do not combine files from different restorations. To reproduce the earlier honest-only checks exactly, use `python3 -B anc/restore.py ../historical` and [guide.md](guide.md). An inherited checksum list describes its own snapshot.

**Conventions.** The manuscript ranks the weakest voter 1. Some historical programs rank the weakest 0 and use ALT for DADO. Thus their 23410 and 13420 denote 34521 and 24531. In strategic work, a pair refers to the two orders obtained by interchanging the final voters. Never infer interchangeability for honest ballots from a strategic result.

## Running the checks

Work from the restored evidence root unless a command changes directory. Use Bash, Python with NumPy, SciPy and SymPy, and a C++20 compiler with signed 128-bit integers. The v4 reruns used Python 3.14.11, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0 and Apple clang 17. Some complete replays require several GB of scratch space. When macOS cannot find the standard C++ headers, set `CPLUS_INCLUDE_PATH="$(xcrun --show-sdk-path)/usr/include/c++/v1"` and export it. Preserve the flags in each numerical checker, including the restrictions on fast math and contraction.

```sh
set -e
python3 scripts/verify.py
python3 -B audit/audit_math.py
python3 -B audit/check_details.py
python3 -B audit/exact_supplement.py
(cd strategic3 && for entry in certificate replay prior prior_replay; do python3 -B "$entry.py"; done)
(cd strategic5/six-prefixes && python3 -B certificate.py && python3 -B replay.py)
bash strategic5/twelve/openroot/replay.sh quick
bash strategic5/twelve/transfer/replay.sh
(cd strategic5/common-order && python3 -B verify.py)
```

Longer replays have distinct scopes. The first command below rebuilds the central increasing-threshold comparison. The second rebuilds the measurable proof and runs its independent verifiers. The third compares each strict nine-voter witness with all 9! permutations by two implementations.

```sh
bash strategic5/twelve/openroot/replay.sh full
(cd strategic5/short-audited && WORKERS=3 bash audit.sh)
python3 -B n9/discovery/replay.py --workers 3
sh n9/twohigh/joint/full/run.sh
python3 -B -m n9.sharp.check
python3 -B -m n9.mixed.independent.check
```

## Scope and dependencies

* **A–J.** The analytical five-voter proof supplies both inputs to the seven-voter reduction. The independent v3.0.1 audit supplies the interval traversals. For v4, the identity, stage, comparison markers and reference digest of all 351 routes were reconciled with that audit. The 356 receipts include retries. The revised graph contains 255 stages and 749 edges. This edition reran algebraic, arithmetic and dependency checks, without repeating every interval traversal. See `audit/verified-routes.tsv`, `audit/records/` and `n7/audit/README.md`. Historical line numbers identify the pre-integration review copy. Use claim labels for the current PDF.
* **K–O.** K treats the prior explicitly. L proves necessity. M and N have separate sufficiency arguments. The complete increasing-threshold audit, including the earlier weak-region work, is in `strategic5/audit/README.md`. The v4 runs cover the six witnesses, central comparison and transfer checks. See `strategic5/short-audited/AUDIT.md` for the corrected measurable argument. O uses the two strategic computations and the additional honest checks in this directory. The separation for one profile and its neighborhood does not depend on the global six-pair classification.
* **P.** See `n9/STATUS.md` for regional proofs. The strongest-voter result also uses `minimum_peak/nine/audit9/README.md`. Its ledger has 195 entries across 31 routes, comprising 183 earlier replays, two matches, nine reports and one static check. The v4 inventory check preserves those distinctions. The new scans of the 48 strict winners prove necessity. General sufficiency remains open.
* **Q–V.** See `five_short/ado_performance/README.md` for five and `ado_performance/VERIFICATION.md` for seven. The latter uses the eight-order result and strongest-voter exclusions. Under `ado_performance/`, follow `large_juries/VERIFICATION.md` for uniform bounds and lower witnesses, `large_juries/extremal/VERIFICATION.md` for at most four leaders, `analytic/VERIFICATION.md` for tails and `analytic/joint/VERIFICATION.md` for finite attainment in the limiting problem. The restricted maxima give lower bounds for the unrestricted problem. Equality there remains open.

Some source documents record failed intermediate claims or earlier open problems. The repaired arguments and their hypotheses in this edition govern the conclusions. Exit status, unresolved boxes and comparison signs matter. Elapsed times and temporary filenames can vary.
