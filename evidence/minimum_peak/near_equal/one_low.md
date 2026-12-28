# One arbitrary voter

**Theorem.** Let $n=2k+1$, $M=a_n$, $Q=k+1$. Every optimal order puts voter $n$ by $Q$ if $1-a_2/M\le2^{-e}$ in the corresponding row. No additional bound is imposed on $a_1$.

| $n$ | $e$ | $d$ | Accepted boxes | Smallest gradient margin in ticks |
|---|---:|---:|---:|---:|
| 9 | 6 | 5 | 2283 | 19113 |
| 11 | 7 | 5 | 2637 | 952079 |
| 13 | 7 | 6 | 4606 | 668500 |
| 15 | 8 | 7 | 5556 | 125991 |

The [common-band proof](band.md) already gives this conclusion if $a_1/M\ge1-2^{-d}$. In the complementary region put $w=a_1/M$, $t=M^2$. The [integer checker](one_low.cpp) covers every location of the weak voter and the rectangle $0\le w\le1-2^{-d},\ 0\le t\le1$. All other normalized abilities vary independently on $[1-2^{-e},1]$. The common endpoint of the two regions is covered twice.

**Exchange.** Keep $M$ as a fixed normalization during interpolation. Choose position $Q$, or $Q-1$ if the weak voter occupies $Q$. The derivative of expected terminal normalized magnitude at this chosen position exceeds the derivative at every late position occupied by a high voter. Swapping a late maximum into the chosen position strictly improves the score by integration. The [transcript](one_low.log) has zero direct-comparison boxes. Thus the optional comparison of a weak first voter against a weak last voter is unnecessary.

**Enclosures.** Use the conditional derivatives and orientation of the [common-band calculation](band.md). Every high voter is active because a live run has length at most $k$ and $e>k$. A reversal leaves magnitude at most $1/2$, and confirmations, including copies, leave magnitude at most the midpoint of one and the incoming magnitude. This gives $x\le1-2^{-k}$ on entry. A weak opening leaves $w/2$. On entry to a later weak voter, the input magnitude is positive since all previous voters are high and fully active.

For a weak vote, let $X$ and $W$ denote incoming magnitude and ability intervals. If $\inf X\ge\sup W$, the vote copies. Otherwise enclose the active part using $z\in X$ capped above at $\sup W$ and $h\in W$ bounded below by $\inf X$. The latter bound is strictly positive here and is checked. At a mixed threshold the lower dissent magnitude is zero, the upper confirmation probability one, and the confirming magnitude includes the copying input via the maximum at the upper endpoint. Confirmation magnitude is at least its input, giving the same lower bound under copying. Mix the two child intervals, each computed with the reach-mass bounds. On a possible copy the derivative with respect to the input additionally includes the derivative of the confirming child. The final voter uses $(h+z^2/h)/2$ and derivative $z/h$ on the active side, and the input with derivative one on the copying side.

Along the swap segment the finite tree is continuous in value and piecewise rational. At an isolated threshold the zero-probability branch contributes nothing and the confirming branch joins the copying value. On a segment of equality use the copy derivative. The certified inequalities thus apply on all open pieces and integrate over the whole segment.

**Arithmetic.** The checker uses the integer helpers in [band.cpp](band.cpp), rounding outward on mesh $2^{-35}$ with signed 128-bit intermediates and overflow traps. It bisects $t$ or $w$ with common endpoints and fails on an unresolved depth-23 cell. Run the [regional replay](../replay.py) with the extra checks enabled.
