# Optimal Voting Orders in Sequential Juries under Honest and Strategic Voting

[PDF](main.pdf) · [Complete arXiv source](arxiv-submission.zip) · [Metadata](submission.md) · [Checksums](SHA256SUMS)

Manuscript **v4.0.1** adds the software citation on p. 312 and in reference 7 on p. 313. The [original manuscript](../../v4/main.pdf), its [GitHub release](https://github.com/Duke1968/sequential-juries/releases/tag/v4.0.0) and the mathematical results are unchanged.

## Software citation

Du, D. (2027). *Optimal Voting Orders in Sequential Juries under Honest and Strategic Voting* (v4.0.0) [Computer software]. Zenodo. [https://doi.org/10.5281/zenodo.25870396](https://doi.org/10.5281/zenodo.25870396)

The DOI identifies the verification software. The manuscript has no separate DOI assigned here.

| Provenance | Verified value |
|---|---|
| Software tag | [v4.0.0](https://github.com/Duke1968/sequential-juries/tree/v4.0.0) |
| Tagged commit | [1e9619ad6dd21fb608589465a001115fdef795c8](https://github.com/Duke1968/sequential-juries/commit/1e9619ad6dd21fb608589465a001115fdef795c8) |
| [Zenodo record](https://zenodo.org/records/25870396) | 176,825,353 bytes, MD5 `2b256a7356754f11cdf901a637a51de4` |
| GitHub tag archive SHA-256 | `55f53941e0ba53204a96f9a59e0833a490e9895f989680a3508a58e60d4d9095` |

The GitHub tag archive matched the published Zenodo checksum. Its ZIP comment identified the commit. All 3,889 paths, file contents and executable flags matched the tagged tree.

## Reproduce the revision

Extract [arxiv-submission.zip](arxiv-submission.zip) and run pdfLaTeX three times on its top-level `main.tex`. The stand-alone [main.tex](main.tex) here is the only changed input. To reconstruct the package from the archived sources, run these commands at the repository root.

```sh
set -e
work=$(mktemp -d)
git archive v4.0.0:v4 source build.py | tar -xf - -C "$work"
cp manuscript/v4.0.1/main.tex "$work/source/main.tex"
python3 -B "$work/build.py" "$work/result"
(cd manuscript/v4.0.1 && shasum -a 256 -c SHA256SUMS)
```

Two clean builds produced identical archives and PDFs. Pages 1–311 matched the original rendering. Both evidence restorations matched the archived logs. See the [verification guide](../../v4/source/anc/verification.md) for the scope of the earlier mathematical checks.

**[UNVERIFIED]** Lean verification was waived for this edition.
