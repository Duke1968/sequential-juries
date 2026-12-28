# Upper bound for any ordering of the last three

For fifth-ability intervals below the sixth upper endpoint see the [tighter bounds](box.md).

**Theorem.** At any live four-vote history, a decreasing triple $(C,D,E)$ with $C\ge c$, $D\ge d$, $E\ge e$ weakly dominates $(c,d,e)$. The latter need not be decreasing.

First [sort the last pair](../suffix/README.md#two-consecutive-votes-against-the-leader). When $d<e$, the replacement $(e,d)$ still obeys the last two bounds. For $c<d$ after sorting, replace $c$ by $d$ as proved below. The [decreasing-triple theorem](README.md) finishes the comparison.

Thus if $H\ge J\ge L$ are the unused abilities, $(H,H,J)$ bounds **every permutation**. The repeated ability is only a numerical upper bound. No such repetition occurs in a proposed voting order.

## Replacing $c<d$ by $d$

Fix $d\ge e$. Write $Q_m(c)$ for the [conditional score](triple.md). If $v\ge d$, every remaining ballot copies. Suppose $v<d$.

* **$m=2$.** For $c\le v$, immediate confirmation decides. At $c=v$ the active limit agrees, since dissent probability vanishes. On $c>v$ the [derivative estimate](triple.md) uses $J_+'(K_-)\ge-35/16$, valid [also at zero](positive.md). Thus $Q_2$ is nondecreasing up to $d$.
* **$m=0$.** Use the [tie argument](cap_tie.md).
* **$m=-2$.** Use [convexity in the fifth ability](cap_trailer.md).

An intermediate increase below $d$ can reduce the score. In physical units take $(40,50,30,23,k,99,98)/100$. Changing $k$ from 1 to 2 lowers correctness by more than $4\cdot10^{-8}$ with all seven voters informative at both profiles. Setting $k=99$ increases correctness above both. The [exact likelihood checks](cap_check.py) also test all six tail permutations.
