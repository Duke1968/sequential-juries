# Version 3 audit

All 351 verification routes passed. The [audit archive](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/v3-audit.zip) contains the original [v3.0.0](https://github.com/Duke1968/sequential-juries/tree/v3.0.0) sources, corrections, independent checks and execution records. Its source line numbers and hashes refer to the audited snapshots. Version 3.0.1 updates the publication metadata and links.

## Proof corrections

- **Lemma 2.3.** For $-x<r\le -y$, after support by the stronger voter put $v=K(r,x)$. If $v<y$, the second voter still observes. Thus $U_{xy}=p(r,x)[v+(y-v)_+^2/(4y)]\ge q(r,x)$. The insertion bound follows.
- **Section 11.** Apply the chord comparison to posterior magnitudes. Both scales have mean magnitude $(h^2+x^2)/(2h)$, and the positive-scale magnitudes lie between the zero-scale endpoints. The computation already used magnitudes.

Both corrections preserve all theorem statements.

## Evidence

| Record | Scope |
|---|---|
| [Claim review](claim-review.tsv) | 34 numbered statements |
| [Fresh executions](verified-routes.tsv) | 199 shell jobs, 147 Python jobs and five controls |
| [Dependencies](dependencies.tsv) and [coverage](coverage.tsv) | 217 stages after the symbolic replacement |
| [Auxiliary suites](suites.tsv) and [additional checks](review-checks.tsv) | Source hashes and verification results |

The independent comparison matched 2,585 ordered results. Seven original runs failed only because the launcher compared CPU times. All seven passed fresh execution with [the amended driver](../evidence/n7/audit/repeat_checked.py), which excludes only 214 specified timing fields.

The [reproduction guide](../guide.md) explains the computations. The interval proof relies on the published programs, integer ranges and rounding arguments. The audit independently checked execution and coverage and implemented separate tests for key reductions.
