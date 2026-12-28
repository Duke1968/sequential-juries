# Six orders suffice through five votes

**Theorem.** Let $0<a_1<\cdots<a_7<1$ in the [honest sequential model](../README.md). Use ranks $j$ for $a_{j+1}$. Observe the strongest five, stopping at four votes on one side or at the end, and choose the posterior favorite. Write $V_4$ for correctness. Every maximizing order belongs to
$$
 \mathcal F=\{34562,24563,23564,\ 34652,35642,45632\}.
$$
Each is necessary by [strict rational examples](witnesses.md). Compare the six exact scores, retaining all ties. For $8a_7\ge13a_6$ the [two-order theorem](../five_close/README.md) leaves just $34562,24563$. The global reduction uses computer-assisted inequalities.

## Proof by elimination

The [position theorem](../five_positions/README.md) puts the strongest third or fourth. The [opening inequality](../five_pair/README.md) excludes a first voter stronger than both the second and fourth. This leaves 16 and 24 orders respectively.

**Strongest fourth.** A [decreasing initial pair](../five_inc/README.md) loses strictly. If the first two increase, [sorting the triple](../five_mid/README.md) strictly improves every inversion involving the third. The four possibilities are $23465,23564,24563,34562$. The [fifth-voter comparison](last.md) eliminates $23465$.

**Strongest third.** Write the order as $xy6we$. The following disjoint rows exhaust the 16 words. The inequalities compare ranks.

| Condition | Orders | Strict improvement or retention |
|---|---|---|
| $w>\max(x,y),\ e>\min(x,y)$ | 23645, 23654, 24653, 32645, 32654, 42653 | [Exchange three and four](../five_third/README.md) |
| $y<x<w,\ e<y$ | 43652 | [Exchange one and two](pair.md) |
| $w<x<y,\ w<e$ | 34625, 35624, 45623 | [Move four to first](../five_tail/README.md) |
| $x<w<y,\ x<e$ | 24635, 25634, 25643 | [Move four to second](../five_inner/README.md) |
| $x<y,\ e<\min(x,w)$ | 34652, 35642, 45632 | Retain |

Thus both branches leave exactly the displayed family. The [partition check](check.py) independently enumerates the 120 words, and compares the selector with direct state likelihoods.

## Consequence for seven voters

Let $B_5=\max_{\mathcal F} V_4$ and let $B_7$ be optimal seven-voter reliability. Then
$$
 B_5=B_7\quad\Longleftrightarrow\quad
 \text{some optimum has at most five informative voters}.
$$
Indeed, appending observations can only add nonnegative gains. If equality holds, any maximizing five-vote word followed by $10$ attains $B_7$ with zero further gains. Conversely, by [deferral and the rank theorem](../six_all/README.md), any such optimum has four or five informative voters, the strongest of those ranks. For four, put rank 2 immediately after them. The resulting five-vote score already equals $B_7$, so its word belongs to $\mathcal F$. For five the same holds directly.

Consequently the [eight-order conjecture](../README.md) holds whenever even one optimum has at most five informative voters. Six of the eight, precisely $\mathcal F$ followed by $10$, suffice on this set. To reconstruct all optima with at most five informative voters, remove any always-copying fifth ballot from each maximizing word and apply the [slot rule](../six_all/slots.md). Use this reconstruction only when $B_5=B_7$. There may also be tied optima with more informative ballots. A counterexample to the conjecture must satisfy $B_7>B_5$.

A [certified tie](mixed.md) occurs at $(1,h,59,93,97,99,187)/2000$ for an explicitly isolated quadratic root $h$. Two orders use five informative voters and another uses six. All three attain the global maximum.

## Exact computation

In [the selector](../core/select_order.py), call `five_orders((a3,a4,a5,a6,a7))` with rational abilities. The return value is the tuple of all maximizing five-vote words and their common probability. At magnitude $v$ and ability $h$, a voter adds $(h-v)_+^2/(4h)$ times the live history mass. At $v=h$ they copy. Histories reaching four stop immediately.

Run `sh n7/run.sh` for all dependencies. The new components are `five_inc`, `five_mid`, `five_third`, `five_tail`, `five_inner` and `five_last`. The integer checkers and analytical arguments certify continuum coverage. The likelihood scans test the implementation and establish finite witnesses.
