# Optimal Voting Orders in Sequential Juries under Honest and Strategic Voting

[Donglei Du](https://orcid.org/0000-0003-0111-8572) · [University of New Brunswick](https://www.unb.ca/) · v4.0.0

[Read the paper](main.pdf) · [Download the arXiv source](arxiv-submission.zip) · [Submission metadata](submission.md) · [Claim index](source/anc/claims.tsv) · [Verification guide](source/anc/verification.md)

**Which voter should act first?** With five voters of abilities (0.071, 0.072, 0.241, 0.374, 0.419), honest voting gives the orders 34512 and 34521. Strategic increasing rules give 43215 and 43251. Arbitrary measurable binary rules give 34215 and 34251. The ranks run from weakest (1) to strongest (5). Theorem 4.6 proves that the three sets of maximizers remain disjoint in a neighborhood.

| Question | Main text | Proof |
|---|---|---|
| How do the signal experiment, prior and allowed ballots affect optimal orders? | §§1–3 | A and K |
| Which families suffice at five? | §4 | A–B and L–O |
| Which honest orders are necessary at seven and nine? | §5 | C–D and P |
| What can be said about the strongest voter for general odd sizes? | §6 | E–J and P |
| What does honest ADO lose, in percentage points and relative to optimal accuracy? | §7 | Q–V |
| What remains open? | §8 | The questions include nine-voter sufficiency and the unrestricted limiting maxima. |

The paper runs to 313 pages. The main text ends on p. 25. The guide on p. 26 links to the appendices. At nine the 48 strict witnesses force all 48 orders into every sufficient family. Whether those orders suffice on the full domain remains open.

## Rebuild the paper

The [submission ZIP](arxiv-submission.zip) has a root `main.tex`, all TeX inputs and ancillary records. Extract it and run pdfLaTeX three times. No external bibliography, network access, shell escape or table download is needed. The build script automates packaging, CRC and source checks, clean extraction and compilation. Run from `v4/` with Python 3.11 or later and a full TeX Live installation, choosing a new destination.

```sh
python3 -B build.py ../v4-rebuild
shasum -a 256 -c SHA256SUMS
```

The published build used TeX Live 2023. Both the archive and the PDF matched byte for byte in two independent clean builds in that environment. Other TeX and compression library versions may produce different byte streams.

## Verify the evidence

Read [verification.md](source/anc/verification.md) before choosing a replay. The [claim index](source/anc/claims.tsv) links theorem labels, printed page numbers, proofs, reconstructed paths and [log files](checks/). The [manifest](SHA256SUMS) covers every file under this directory except itself. The [tagged repository](https://github.com/Duke1968/sequential-juries/tree/v4.0.0/v4) includes all 357 precomputed Model II tables. To reconstruct the complete evidence from this directory, run

```sh
python3 -B source/anc/unpack.py ../full-evidence --tables tables
python3 -B source/anc/check_routes.py ../full-evidence
```

The paper combines analytical and computer-assisted proofs. The v4 checks include fresh strategic and loss computations, the 48 strict witnesses, reconciliation with all 351 archived seven-voter routes and verification of the nine-voter ledger. The two inventories use the previous replays as documented. **[UNVERIFIED]** Lean verification was waived for this edition.

Earlier releases remain accessible in the [repository history](https://github.com/Duke1968/sequential-juries/tags). For the previous seven-voter audit see [v3.0.1](https://github.com/Duke1968/sequential-juries/tree/v3.0.1/audit).
