# Independent audit of the seven-voter theorem

**The eight orders suffice and are necessary** for $0<a_1<\cdots<a_7<1$ in the [stated model](../EIGHT_ORDERS.md). Digits count from zero. The fixed family is
$$
\{3456210,2456310,2356410,3456120,3465210,3564210,4563210,3465120\}.
$$

[Strict witnesses](likelihood.md) force each order independently. The [selector](selector.md) can recover additional ties. Every optimum places the strongest voter third or fourth. At $a_7/a_6\ge3/2$ the strongest must vote fourth and four representatives suffice. At $a_7/a_6\ge2$ three suffice. [Sharper bounds](sharp_regions.md) include the equality cases.

## Evidence

[Bind23](evidence-bind23.tsv) covers 199 shell and 147 Python jobs plus five controls. The [214-stage ledger](stages-bind23.tsv) has no pending drivers. [Dependency checks](proof_scope.md) include 70 earlier parts and distinguish auxiliary tests. [Corrections](revisions.tsv) include a missing derivative argument, clipping and strictness qualifications, a stale selector test and a chart parser. The corrected conclusions retain the original family.

## Limits

The proof is computer-assisted. It relies on analytic reductions, exact symbolic calculations, correctly rounded integer subdivisions and the recorded compiler and runtime. No proof assistant checked the whole argument. Eight historical [launcher or reader versions](dispatch_history.tsv) survive by digest only. The mathematical sources, raw outcomes and [current replay launcher](repeat.py) are included. Original failures remain visible alongside replacements. Earlier progress notes describe their own snapshots.

Use [reproduction instructions](README.md#reproduction) and the archive's AUDIT-STATUS.md.
