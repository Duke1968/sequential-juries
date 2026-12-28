# Optimal voting orders for honest sequential juries

[Donglei Du](https://orcid.org/0000-0003-0111-8572) · Faculty of Management, University of New Brunswick

[Paper](paper/main.pdf) · [Analytic supplement](paper/five.pdf) · [Reproduction guide](guide.md) · [Release v1.0.0](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0)

In the Alpern–Chen model, jurors observe earlier votes and their own private signals. Which fixed order maximizes the probability of a correct majority? Two orders suffice for five jurors and eight suffice for seven. Each candidate is uniquely optimal on an open set of ability profiles.

## Where to find each proof

| Result | Proof materials |
| --- | --- |
| Five jurors | The [analytic supplement](paper/five.pdf) proves sufficiency of ADO (23410) and DADO (13420), with ranks numbered from zero in increasing ability. [Exact examples](evidence/examples.py) establish necessity. |
| Seven jurors | The [proof outline](evidence/n7/EIGHT_ORDERS.md) maps the analytic reductions and interval certificates. The [audit](evidence/n7/audit/CONCLUSION.md) records corrections and final checks. |
| Seven-juror ADO threshold | [Critical inequalities](evidence/n7/critical/README.md) and [scalar check](evidence/n7/sharp/verify.py) |
| Ordering restrictions | [Weakest voter last](evidence/weakest_last/README.md) and [three other restrictions](evidence/properties_2_4/README.md) |
| Strongest voter after the midpoint in every optimum | [27-juror certificate](evidence/minimum_peak/upper27/certificate.md) and [every odd size from 2,001 onward](evidence/peak_bound/README.md). The [smallest such odd size](evidence/minimum_peak/README.md) remains between 9 and 27 inclusive. |

## Reproduce the results

From the repository root, check the finite examples with the Python standard library.

```sh
cd evidence
python3 -B examples.py
```

The [guide](guide.md) gives dependencies and commands for each result. All proof paths in the paper are relative to [evidence/](evidence/). The [manifest](evidence/SHA256SUMS) covers the 3,381 proof files. The [edition checks](edition-checks/) record selected verification runs.

## Download and compile

The [release](https://github.com/Duke1968/sequential-juries/releases/tag/v1.0.0) includes both PDFs, the [arXiv source](https://github.com/Duke1968/sequential-juries/releases/download/v1.0.0/arxiv-submission.zip), the [standalone proof archive](https://github.com/Duke1968/sequential-juries/releases/download/v1.0.0/research-materials.zip) and [SHA-256 checksums](https://github.com/Duke1968/sequential-juries/releases/download/v1.0.0/SHA256SUMS). The arXiv ancillary files restore the same evidence as the standalone archive.

To typeset the paper from the checkout, run the following from the repository root.

```sh
cd paper
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
```

The [supplement source](paper/five-proof.tex) compiles separately with pdfLaTeX.
