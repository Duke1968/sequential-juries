# Evidence for deletion and completion

[Copier transfer](copier_transfer.md) uses the strongest-third and strongest-fourth six-voter alternatives after [rank elimination](six_ranks.md). Append missing voters before comparing values. For a tie, check the original insertion slots as well.

The [closure check](copier_closure.py) walks the ledger in topological order. It verifies 86 stage references and an explicit partition of 87 primary drivers.

| Dependency | Required | Matched at bind19 |
|---|---:|---:|
| [Large ratio](ratio_closure.py) | 47 | 47 |
| Further Python identities and comparisons | 8 | 8 |
| Five-voter and extension shell drivers | 10 | 10 |
| Six-voter shell drivers | 22 | 4 |

The 22 divide into ten [rank, position and slope checks](six_receipts.md), six [third-place checks](six_third_products.md) and six [fourth-place checks](six_four_products.md). For each, compare the archived and live driver, actual interpreter and arguments, the transcript and every product with its reader. The first version of the closure check confused the optional active.py with the required active.sh in six_front. The reader now distinguishes their roles.

At bind19 the incremental checks beyond large ratio match 74 markers and 54 products with 372,400,104 reported or reconstructed visits. The strict invocation rejects the snapshot with exactly 18 missing jobs. Use `python3 -B n7/audit/copier_closure.py bind19 --partial` for this intermediate snapshot. Omit `--partial` to require all 87. The check establishes replay coverage. It does not discharge an analytic premise by counting output lines.
