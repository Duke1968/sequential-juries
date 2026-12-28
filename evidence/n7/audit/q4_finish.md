# Four weak voters, 19 to 6

**[Independent checker](q4_finish.py) passed** via `.venv/bin/python3 -B n7/audit/q4_finish.py`. Central interval replays pending at review.

| Command | Input | Coverage |
|---|---|---|
| sh n7/t4cba/run.sh | 2465310 | 6 slabs |
| sh n7/t4bca/run.sh | 2465130 | 6 slabs |
| sh n7/t4weak/run.sh | $01,02,03,12,13$ before $46,56$ | 4 panels, $2+2+3+3$ ranks |
| sh n7/t4zc/run.sh | 2346510 | 12 slabs |

[19](q4_19.md) uses [small openings](q4_small.md) already at s4two. [Ratio](../four_close/README.md) resolves $13a_6\le8M$. Otherwise strict exclusions leave [six](../four_weak/README.md), four if $16a_6\le13M$ or $3a_5\le2M$. Neither result requires uniqueness.

**[High swap](../t4bca/swap.cpp#L4).** Third and fourth active by $v\le5/8$, $K(v,1)\le13/16<w$. Confirmation forces copying as in [s4third](q4_19.md). Verified both logarithmic derivative bounds for $L$ by monotonicity of $-\partial\log B_w$ in $w^2$, and $B_w\ge B_1\ge(4-tX)(1-tX)$. Dissent uses margin $-im$, mass/magnitude ratio $pD^2/(4w)$, [weighted](../seven_first/high.cpp#L35) and [conditional](../seven_twohigh/verify.cpp#L7) slopes across copying. Both slab families span $26\le32w\le32$. The middle-first rival need only strictly improve.

**[Weak exchange](../t4weak/verify.cpp#L59).** Outside small panels swap $d$ with $r=x$ if $d<y$, otherwise $r=y$. Moment slope uses convex observation for first, $D_h^*\le4(1-tx^2/4)$ for second. Through-five remainder doubles [s4two](q4_19.md) units. [Sixth](../r4middle/verify.cpp#L13) restores confirming excess when $e>r$. For $r_U\le1/8$ dropping both new gains costs division by $\delta\ge1/64$. Tested exact copying with live seventh.

**[2346510](../t4zc/verify.cpp#L229).** [Small panels](q4_small.md) through $x=9/64$. Then direct, [centered and third–fifth](v3finish.md) tests. Fifth clipping preserves later gains since $d<z$. Verified repeated-$d$ derivatives, both center maps, eight-bin correction and $1,2,4,8,16,32$ closed ratio partitions. Signed outward grids $2^{-24}$ (high), $2^{-26}$ (weak), overflow traps and aborting guards checked.
