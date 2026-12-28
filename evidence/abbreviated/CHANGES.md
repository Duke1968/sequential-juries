# Five voters and three comparisons

The [two-page argument](ordering-argument.pdf) gives the ordering reduction and identifies its assumptions. The [complete manuscript](ordering-proof.pdf) includes the estimates behind those assumptions. Its index retains the identifiers of the original hand proof.

## What changes

| Original sections | Current argument |
|---|---|
| Several successive rank and scale reductions | Sort the positive advantage over ADO. Once the strongest is third and the outside pairs are sorted, compare positions 2 and 5, then 1 and 5, then 2 and 4. |
| A–D | Use a common posterior calculation and combine the copying cases. |
| E, J, K | K rotates the strongest voter when opening agreement forces copying. One chord bounds both possible orders of the third and fourth abilities, leaving two endpoints. |
| Y, AA, AD | The unrestricted rotation subsumes the separate small-scale arguments. AA retains the identities needed by AG. |
| G, H, M, AB | Q, N and P handle the second–fifth comparison. R, X, AF, AQ and BP cover the cases of the second–fourth comparison that formerly needed separate arguments. |
| I, V, T, W, AT, BD | I and V share the fifth-vote cost estimate. BD proves one baseline derivative bound on either side of the diagonal. Z retains the transition through the fourth-vote threshold. |

The full manuscript runs 148 pages, down from 199. The 57 technical sections replace 68. The source decreases from 52,916 to 45,426 whitespace-separated units, including mathematics, a 14.2% reduction. This counts the introduction and all Markdown files in manuscript order once. The page count also reflects fewer forced page breaks.

## Where further simplification is needed

The first–fifth exchange can reduce reliability. Page 2 proves this on an open set by a derivative limit of $-3/512$. Two exact examples, with digits in increasing ability rank starting at zero, illustrate the obstruction.

| Physical abilities | Strict descending order of reliability |
|---|---|
| $(1,2,3,11,12)/13$ | $23410>02431>12430$ |
| $(1,2,27,28,29)/30$ | $23410>03421>13420$ |

The principal remaining estimates concern the strongest voter in second position (pp. 22–69), the first–fifth exchange (pp. 78–117) and the second–fourth exchange (pp. 118–148). A stronger reduction would directly bound the advantage over ADO across the copying thresholds.

## Verification and sources

The revised arguments were checked for branch coverage and selected identities were verified independently. An adversarial screen covered 5,101 vectors with 778 exact comparisons, including six complete permutation scans. These diagnostics are separate from the analytic proof. The revised manuscript has no external referee report.

The package includes Markdown and standalone LaTeX sources. From this directory run `latexmk -pdf ordering-proof.tex` to compile the manuscript. To regenerate the LaTeX after editing Markdown, run `python3 manuscript.py` with Pandoc 3 installed first.
