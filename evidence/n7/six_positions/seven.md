# The copier case on the full ability domain

The [sixth-voter threshold](threshold.md) determines exactly when $B_6>B_5$ for fixed top five abilities.

**Theorem.** Use digits $0,\ldots,6$ for abilities in increasing order. Let $B_j$ be the best stopped reliability on the strongest $j$ at quota four, taking the posterior favorite at exhaustion. Define
$$
 S=\{235641,245631,345621,346521,356421,456321\}.
$$
Then $B_6=\max_{s\in S}V(s)$, where $V$ is stopped correctness. If any seven-voter optimum contains a copier, some $s0$ attains the seven-voter optimum. The proof depends on integer interval certificates.

**Proof.** The [six-vote comparisons](README.md) leave two cases.

* Strongest fourth. Orient the tail decreasingly. The first three increase through rank 5, rank 1 comes last, and any two of ranks $2,3,4$ fill the first pair.
* Strongest third. The top four occupy the first four positions with increasing first pair. Among six possibilities discard $356412,456312$ by [tail comparison](../six_tail12/README.md) and $346512$ by its [extension](../six_tail12/third.md).

Every omitted six-vote maximizer reverses the final pair of a retained maximizer and has an inactive fifth ballot. Test those reversals for equality.

By [deferral and rank separation](../six_all/README.md), a copier occurs in some optimum exactly when $B_6=B_7$. Then any winning six-list followed by rank 0 attains $B_7$.

**All ties.** Every optimal informative subsequence with length at most six occurs among winning $s0$. At length six use the strictness above. At lengths [five](../five_last/README.md) and [four](../six_all/README.md), all possible words start members of $S$. Appended ballots cannot improve on $B_7$. The [slot test](../six_all/slots.md) recovers all placements, including equality at copying thresholds. Fully informative orders can tie separately.

**Sharpness.** [Six strict winners](../six_second/tail.md) force all six. Even allowing arbitrary copier placements, the [paired examples](copiers.py) force six distinct relative orders after deleting rank 0. Thus no five fixed seven-voter permutations suffice on this class.
