# Optimal voting orders for honest sequential juries

[Donglei Du](https://orcid.org/0000-0003-0111-8572) · Faculty of Management, University of New Brunswick

[Paper](paper/main.pdf) · [Exact symbolic proof](paper/five-symbolic.pdf) · [Optional analytic proof](paper/five.pdf) · [Reproduction guide](guide.md) · [Release v2.0.0](https://github.com/Duke1968/sequential-juries/releases/tag/v2.0.0)

**Version 2.** Section 3 uses the 28-page exact symbolic proof for five jurors. The 148-page hand-verifiable proof remains available unchanged. The theorem statements and candidate lists are unchanged. The [original paper and release files](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0) and the [v1 source tree](https://github.com/Duke1968/sequential-juries/tree/v1.0.0) remain available.

In the Alpern–Chen model, jurors observe earlier votes and their own private signals. Which fixed order maximizes the probability of a correct majority? Two orders suffice for five jurors and eight suffice for seven. Each candidate is uniquely optimal on an open set of ability profiles.

## Where to find each proof

| Result | Proof materials |
| --- | --- |
| Five jurors | The [symbolic proof](paper/five-symbolic.pdf) and [exact checks](evidence/symbolic/README.md) establish sufficiency of ADO (23410) and DADO (13420), with ranks numbered from zero in increasing ability. [Exact examples](evidence/examples.py) establish necessity. |
| Seven jurors | The [proof outline](evidence/n7/EIGHT_ORDERS.md) maps the analytic reductions and interval certificates. The [audit](evidence/n7/audit/CONCLUSION.md) records corrections and final checks. |
| Seven-juror ADO threshold | [Critical inequalities](evidence/n7/critical/README.md) and [scalar check](evidence/n7/sharp/verify.py) |
| Ordering restrictions | [Weakest voter last](evidence/weakest_last/README.md) and [three other restrictions](evidence/properties_2_4/README.md) |
| Strongest voter after the midpoint in every optimum | [27-juror certificate](evidence/minimum_peak/upper27/certificate.md) and [every odd size from 2,001 onward](evidence/peak_bound/README.md). The [smallest such odd size](evidence/minimum_peak/README.md) remains between 9 and 27 inclusive. |

## Reproduce the results

From the repository root, check the finite examples and replay the five-juror proof with Python 3, NumPy, SciPy and SymPy.

```sh
cd evidence
python3 -B examples.py
sh symbolic/run.sh --python-only
```

The replay checks all 120 orders and reconstructs the polynomial bounds on 2,578 pieces in Appendix I using integer arithmetic. Run `sh symbolic/run.sh` with Clang C++20 to regenerate the coefficient list as well. The [seven-juror rotation](evidence/n7/four_rotation/README.md) still uses individual lemmas K, AJ, AC and AH from the [analytic sources](evidence/abbreviated/).

The [guide](guide.md) gives dependencies and commands for each result. Code and data paths in the paper start at [evidence/](evidence/). The [manifest](evidence/SHA256SUMS) covers the 3,416 proof files. The [edition checks](edition-checks/) record selected verification runs.

## Download and compile

The [release](https://github.com/Duke1968/sequential-juries/releases/tag/v2.0.0) includes all three PDFs, the [arXiv source](https://github.com/Duke1968/sequential-juries/releases/download/v2.0.0/arxiv-submission.zip), the [standalone proof archive](https://github.com/Duke1968/sequential-juries/releases/download/v2.0.0/research-materials.zip) and [SHA-256 checksums](https://github.com/Duke1968/sequential-juries/releases/download/v2.0.0/SHA256SUMS). The arXiv ancillary files restore the same evidence as the standalone archive.

To typeset the paper from the checkout, run the following from the repository root.

```sh
cd paper
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
```

The [symbolic proof source](paper/five-symbolic.tex) and [analytic proof source](paper/five-proof.tex) each compile separately with pdfLaTeX.
