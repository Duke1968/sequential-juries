# Excluding the strongest third at $2a_7\ge3a_6$

[PASS] `.venv/bin/python3 -B n7/audit/third_cut.py tmp/n7/independent_audit` checked 720 rank words, stopping paths, rational inequalities, 17 archive matches and five fresh [replays](runs.tsv).

| Closed range $C=a_7/a_6$ | Driver | Leaves |
|---|---|---:|
| $[2,5/2]$ | [third](../third/verify.cpp#L91) · pos01 | 1,049,400 |
| $[7/4,2]$ | [third_below](../third_below/verify.cpp#L105) · red01 | 16,506,189 |
| $[13/8,7/4]$ | [third_close](../third_close/verify.cpp#L129) · pos01 | 23,348,657 |
| $[3/2,13/8]$, $a_5/a_6\le7/8$ | [third_lower](../third_lower/verify.cpp#L5) · pos01 | 8,536,450 |
| Same, $a_5/a_6\ge7/8$ | [third_halves](../third_halves/verify.cpp#L17) · pos01 | 113,499,206 |

* [Hand proof](../third/README.md#L36). Raise four observations to $b$. Iterate $\mathbb E[u'^2\mid u]\le b^2/4+3u^2/4$. Thus the final expected deficit before ballot seven is at least $(3/4)^3(b^2-k^2)$ for $k<b$. [Late/early](../late/early.md#L14) gives $F$. All three rows satisfy $AF(z_0)<9/64$ and $A[3/5-F(z_0)/8]>3/32$, including $C=12/5$.
* [Moment](../moment/README.md#L7). Jensen twice compares prepending to deterministic first magnitude $x/2$. Sorting requires the three-observation theorem. Both rank comparators dominate the sorted augmented triple coordinatewise. [Observation monotonicity](../opening/README.md#L38) permits enlargement. Only fixed-order bounds compete.
* [Tail](../third_close/verify.cpp#L177). The base visits distinct upper-endpoint permutations. Others use twelve by [last-pair dominance](../suffix/README.md). [Positive-scale](../early_two/verify.cpp#L94) and zero-scale bounds enclose the same convex gain from above. The second chord decreases after multiplication by magnitude precisely when $q(G_q-G_H)\ge(H-q)G_q$. [Penalties](../third_close/verify.cpp#L113) deduct disjoint suppressed gains using the original abilities.
* Rounding uses 24 then 26 fractional bits, multiples of eight, closed cuts and signed overflow traps. Move the input at physical $tC^2<1$ before varying $C,t$. Confirmation denominators increase through $u\le3/4\le C/2$. Dissent denominators stay positive. Vanishing masses cost zero.

Forcing fourth place additionally requires the separate early- and late-position exclusions.
