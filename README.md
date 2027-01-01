# Optimal Voting Orders in Sequential Juries under Honest and Strategic Voting

[Donglei Du](https://orcid.org/0000-0003-0111-8572) · Faculty of Management, University of New Brunswick

**[Manuscript v4.0.1](manuscript/v4.0.1/)** · [PDF](manuscript/v4.0.1/main.pdf) · [arXiv source](manuscript/v4.0.1/arxiv-submission.zip) · [Proof and replay guide](v4/source/anc/verification.md) · [Claim index](v4/source/anc/claims.tsv)

For the verification software and certificates, cite Donglei Du (2027), *Optimal Voting Orders in Sequential Juries under Honest and Strategic Voting*, version 4.0.0, Zenodo. [DOI 10.5281/zenodo.25870396](https://doi.org/10.5281/zenodo.25870396).

Manuscript v4.0.1 adds this citation on pp. 312–313. The [original v4.0.0 release](https://github.com/Duke1968/sequential-juries/releases/tag/v4.0.0) preserves the earlier paper, source and proof materials.

The paper compares honest ballots, strategic increasing thresholds and arbitrary measurable binary rules. At five voters the strategic models have the same 64 minimum candidate families, yet their optimal orders can be disjoint. The paper also gives honest-order results through nine voters and absolute and relative guarantees for ascending–descending order (ADO).

The main text occupies pp. 1–25. The guide on p. 26 links to 22 appendices. The results combine analytical and computer-assisted proofs. Lean verification was waived for this edition. The [verification record](v4/source/anc/verification.md) distinguishes fresh computations from earlier audits.

For exact earlier editions see [v1.0.0](https://github.com/Duke1968/sequential-juries/tree/v1.0.0), [v2.0.0](https://github.com/Duke1968/sequential-juries/tree/v2.0.0), [v3.0.0](https://github.com/Duke1968/sequential-juries/tree/v3.0.0) and [v3.0.1](https://github.com/Duke1968/sequential-juries/tree/v3.0.1). The earlier files retain their paths and zero-based rank notation. Version 4 uses one-based ranks.

---

## Archived guide to the honest-voting edition

The [v3.0.2 Zenodo snapshot](https://doi.org/10.5281/zenodo.25759949) preserves the same source commit as [v3.0.1](https://github.com/Duke1968/sequential-juries/releases/tag/v3.0.1), which hosts the original release assets. Use the v4.0.0 DOI above for the current manuscript.

**Version 3.0.1.** All 351 routes passed the [independent audit](audit/README.md). The corrections to Lemma 2.3 and Section 11 preserve all theorem statements. The updated replay script excludes only CPU times from the comparison.

[Donglei Du](https://orcid.org/0000-0003-0111-8572) · Faculty of Management, University of New Brunswick

[Paper](paper/main.pdf) · [Symbolic proof](paper/five-symbolic.pdf) · [Four-observation proof](paper/seven-transfer.pdf) · [Reproduction guide](guide.md) · [Release v3.0.1](https://github.com/Duke1968/sequential-juries/releases/tag/v3.0.1)

The 49-page manuscript uses the same 28-page symbolic supplement for five and seven jurors. Section 4.2 integrates the two-page strict comparison. Sections 7, 8 and 10 give new results on the strongest juror's position. Earlier releases [v1.0.0](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0), [v2.0.0](https://github.com/Duke1968/sequential-juries/releases/tag/v2.0.0) and [v3.0.0](https://github.com/Duke1968/sequential-juries/releases/tag/v3.0.0) remain available.

In the Alpern–Chen model, jurors observe earlier votes and their own private signals. Which fixed order maximizes the probability of a correct majority? Two orders suffice for five jurors and eight suffice for seven. Each candidate is uniquely optimal on an open set of ability profiles.

## Where to find each proof

| Result | Proof materials |
| --- | --- |
| Five jurors | The [symbolic proof](paper/five-symbolic.pdf) and [exact checks](evidence/symbolic/README.md) establish sufficiency of ADO (23410) and DADO (13420), with ranks numbered from zero in increasing ability. [Exact examples](evidence/examples.py) establish necessity. |
| Seven jurors | The [v3 proof map](evidence/n7/PROOF-V3.md) explains the [strict rotation](evidence/n7/four_rotation/README.md), symbolic inputs and interval certificates. The [historical audit](evidence/n7/audit/CONCLUSION.md) records the original corrections. |
| Seven-juror ADO threshold | [Critical inequalities](evidence/n7/critical/README.md) and [scalar check](evidence/n7/sharp/verify.py) |
| Ordering restrictions | [Weakest voter last](evidence/weakest_last/README.md) and [three other restrictions](evidence/properties_2_4/README.md) |
| Strongest voter in an arbitrary odd jury | [Insertion bound and ties](evidence/general_order/README.md). The strongest voter cannot be last. If the top ability is at least triple the second, the strongest voter must occupy the quota position. |
| Strongest voter forced before the quota | [Decreasing opening](evidence/opening_general/README.md). From 21 voters onward, some profiles force the strongest into positions 3 through k in every optimum. |
| Strongest voter forced after the quota | The [27-juror certificate](evidence/minimum_peak/upper27/certificate.md) and [small-jury exclusions](evidence/minimum_peak/README.md) give a minimum size between 9 and 27. |
| Prescribed position | For k ≥ 1,000 every position from k + 1 through k + 3 floor(k/1,000) is forced by some [strict rational profile](evidence/peak_window/README.md). The [2,001-voter example](evidence/peak_window/profile-2001.csv) forces position 1,003. |

## Reproduce the results

From the repository root, check the finite examples, replay the five-juror proof and test the strict comparison for seven jurors with Python 3, NumPy, SciPy and SymPy.

```sh
cd evidence
python3 -B examples.py
sh symbolic/run.sh --python-only
python3 -B n7/four_rotation/check_transfer.py
```

The replay checks all 120 orders and reconstructs the polynomial bounds on 2,578 pieces in Appendix I using integer arithmetic. Run `sh symbolic/run.sh` with Clang C++20 to regenerate the coefficient list as well. The strict seven-juror comparison uses the bounds in Appendices F–H. Its diagnostic tests are separate from the proof.

The [guide](guide.md) gives dependencies and commands for each result. Code and data paths in the paper start at [evidence/](evidence/). The [manifest](evidence/SHA256SUMS) covers 3,362 proof files. The [edition checks](edition-checks/) record selected verification runs.

## Download and compile

The [release](https://github.com/Duke1968/sequential-juries/releases/tag/v3.0.1) includes all three PDFs, the [arXiv source](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/arxiv-submission.zip), the [standalone proof archive](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/research-materials.zip), the [audit archive](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/v3-audit.zip) and [SHA-256 checksums](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/SHA256SUMS). The arXiv ancillary files restore the same evidence as the standalone archive.

To typeset the paper from the checkout, run the following from the repository root.

```sh
cd paper
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
```

The [symbolic proof](paper/five-symbolic.tex) and [four-observation comparison](paper/seven-transfer.tex) each compile separately with pdfLaTeX.
