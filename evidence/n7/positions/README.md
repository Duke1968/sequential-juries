# Where the strongest voter can act

**Theorem.** Put $C=a_7/a_6$. The following necessary position restrictions apply to **every** optimal fixed order of the seven voters, including all ties. Positions count from one. The candidate count bounds the number needed to obtain the maximum before recovering ties and before further screening.

| Ratio | Positions left by these bounds | Orders for the maximum |
|---|---|---:|
| $1<C<3/2$ | 3, 4 | 8 |
| $3/2\le C<13/8$ | 4 | 4 |
| $13/8\le C<2$ | 4 | 4 |
| $2\le C$ | 4 | 3 |

The table uses only $C$. If $2a_5\le a_7$, the [two-strongest comparison](../seven_twohigh/README.md) forces fourth even in the first row. Let $q$ count voters of ability at most $a_7/2$. The [opening restrictions](openings_seven.md) give bounds of $7,7,6,8,6$ for $q=0,1,2,3,4$ in the first row. When fourth is forced, the corresponding bounds are $3,3,3,4,4$. For $q=4$, [fourth is forced](../r4third/README.md) when $16a_6\le13a_7$ or $3a_5\le2a_7$. The [small-ability theorem](../r4small/README.md) reduces four to two under additional bounds on $a_3$. For $q\ge5$ the [ten-opening theorem](../seven_twohigh/top.md) and [suffix comparison](../suffix_half/README.md) leave 20, and the [four-order reduction](../half_four/README.md) leaves four. Every strongest-third optimum has a fourth voter strictly above this threshold. The proofs include copier ties.

**Proof.** Across the strict domain, the [opening comparison](../seven_first/README.md) excludes first, the [adjacent exchange and insertion proof](../seven_highfour/README.md) excludes second, the [fifth-position theorem](../seven_nofifth/README.md) excludes fifth and the [rotation](../seven_latest/README.md) excludes sixth and seventh. The [third-position theorem](../third_halves/README.md) excludes third from $3/2$, including equality. All exclusions are strict and use integer interval proofs. The sufficient ratio need not be sharp.

The [last-pair comparison](../suffix/README.md) permits a descending pair at the end. Before the [full rank reduction](../EIGHT_ORDERS.md) this leaves $6!/2=360$ orders with the strongest third. The [two-suffix theorem](final_three.md) leaves 240 with the strongest fourth. From $13/8$ the [ten-opening theorem](threshold.md) alone reduces 360 to 30 and the [four-order theorem](../four_close/README.md) reduces 30 to four. The [three-order theorem](../three/README.md) applies from two.

For $C\ge3/2$ each of the first three voters must be informative on some positive-mass history. Otherwise [deferral](../opening/README.md) gives a weakly better order with the strongest third, contradicting strict exclusion. This need for information does not prescribe the ranks of those voters.

**Converse information.** For every ratio strictly between one and $C_0\approx1.28420331$, there are strict profiles for which **all** optima put the strongest third. The [analytical construction](boundary.md) places the three intermediate abilities close to equality and the three smallest close to zero. The infimum of universal fourth-place cutoffs therefore lies in $[C_0,3/2]$.

## Selection and audit

**Conditional on information use.** With at most six informative voters the [six-vote theorem](../six_second/README.md#transfer-to-seven-and-ties) forces third or fourth across the full domain. The [increasing opening argument](../six_positions/transfer.md) forces fourth when $C\ge3/2$ in this case. The table does not require the number of informative voters as input.

For every $1<C<C_0$ there is a [one-variable family](vary_fourth.md) where changing only $a_4$ realizes fourth alone, third alone and a tie between the two positions. All six other abilities stay fixed.

At every ratio, $19a_5\le4a_6$ [forces 3456](../twostrong/README.md) independently of the table. Thus for every $1<C<C_0$, even holding $a_6,a_7$ fixed at the values in the third-place construction, varying the weaker abilities can force either position.

The [selector](../core/select_order.py) implements the table in **strongest_positions(a)**. To obtain the maximum one can compare the remaining orders by the exact [posterior recursion](../core/README.md). The implemented prefix and informative-rank bounds can reduce that work further. Each transformation to an optimal representative preserves optimality, so the position test remains valid at every intermediate step, including when reversing deferrals or restoring tied suffixes. Disabling regional results omits these restrictions.

* [Cutoff tests](check.py) compare both 32-bit and 90-bit screening with 5,040-order scans on 83 rational profiles. They include copying equalities, ties, different scales, and points on both sides of the $3/2$ cutoff and the earlier $a_5/a_6=7/8$ split. The nine additional profiles probe $5a_5=2a_7$. For $6/5\le C<5/4$ the fifth-position benchmark is full ADO. Below $6/5$ it is the exact global maximum.
* The [late audit](../late_close/audit.md) and [third audit](../third_close/audit.md) review certificate arithmetic and coverage.
* The [second-place audit](../seven_highfour/audit.py) checks 1,160 rational secants and enclosures. The [third-place audit](../third_halves/audit.py) checks both upper bounds on 3,360 continuations. The [threshold regression](../seven_deep/cuts.py) checks 138 complete scans.
* [Boundary tests](boundary.py) check the algebraic constant by rational arithmetic, verify a family forcing 4563, and compare the full set of optimizers at an explicit instance.
* Independent internal reviews checked each mathematical reduction, the interval directions, mask accounting, stopping histories, copying cases and coverage. The analytical late-position proof counts both potentially informative signs before dropping any stopped branch. The rational zero-scale test uses exact inputs.

The [eight-order theorem](../EIGHT_ORDERS.md) gives a fixed family for the entire domain. The sharp ratio forcing the strongest to vote fourth remains open.
