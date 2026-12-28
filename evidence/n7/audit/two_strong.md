# Uniform two-strongest theorem and selector hypotheses

[twostrong](../twostrong/README.md) is valid, including $19a_5=4a_6$. It establishes a uniform guarantee over the strongest-to-second ratio as well as the scale and lower abilities. Its independent derivation below needs no interval traversal. The regional selector uses a stronger fixed-ratio theorem. Confusing the two would leave many cases uncertified.

## Pair comparison and stopping

Let $p=a_6,\ t=p^2,\ C=a_7/p,\ h=a_5/p$, initially $h\le4/19$. Normalize by $p$. Use $W=4C[(\rho-1/2)/p-C/4]$. The two leaders have abilities $1,C$. Put $k$ weak voters before both and $j$ between, $k+j\le5$. The checker finds all 42 possible ordered placements with 120 assignments each. Allow all votes before imposing stopping. By the [gain identity](observation7.md), stopping removes the expected gains on the omitted observations. This is an exact accounting since the decisive ballot supports the terminal majority, including a deterministic decisive vote.

After $k$ weak ballots write $s$ for the squared bias. The magnitude is at most $(1-2^{-k})h$ since an informative confirmation is at most its simple average with the ability, dissent gives at most half the ability, and a copy retains the input. Also
$$
H_B(s)=s+\frac{(B-s)_+(1-ts)^2}{(2-ts)^2-t^2sB}
$$
is the next squared moment for squared ability $B$. On the active piece the denominator exceeds or equals $4(1-ts)^2$ by $ts(4-tB-3ts)\ge0$. Hence the conditional bound at any weak vote is $h^2/4+3s/4$, including copying as $s\le h^2$. Iteration gives $\mathbb Es\le(1-(3/4)^k)h^2$. This supplies the [late moment budget](../late/README.md) directly.

After the first leader the magnitude is at least $(1-h)/2>h$. Every intervening weak voter copies. An active vote by ability $b$ at input magnitude $u$ contributes $C(b-u)^2/b$ to $W$. At input to $C$ below $C$, the conditional score through that vote equals the squared incoming magnitude. Thus the forward order $1,C$ gives $H_1(s)$. Reversal gives at most $C+C H_{C^2}(s)-C^2$ since on copying at the unit voter $2z\le1+z^2$.

On $s<B$ and $tB\le1$,
$$
4\partial_BH_B(s)=\frac{1-ts}{(1-t^2s(B-s)/(4(1-ts)))^2}\le\frac{1-ts}{(1-ts/4)^2}\le1.
$$
The first inequality uses $t(B-s)\le1-ts$ and the second has slack $ts/2+(ts)^2/16$ after clearing. For $1<C\le2$, integrating in $B$ bounds the forward advantage from below by
$$
(C-1)[C(3-C)/4-H_1(s)]\ge(C-1)(1-3s)/4\ge dD,\qquad d=C-1,\quad D=(1-3h^2)/4 .
$$
Here $C(3-C)-2=(C-1)(2-C)$. This derivation up to the penultimate inequality is the input at [frontier §3](../frontier/README.md). It needs $s<1$ and $tC^2<1$, **not** $h\le4/19$. In frontier, $C\ge3(8C-4)/19$ follows from $5C\le12$ for $C\le2$, justifying intervening copiers on the reversed order. The comparator there is adjacent $1,C$. Neither its use of the derivative nor its reversal estimate requires the twostrong sufficiency conclusion.

## Residual and strict gaps

Only dissent at the second leader $w$ on an active input $v<w$ can generate later gains. A confirming posterior has magnitude at least $w/2>h$. At equality $v=w$ the voter copies. Put $r=(w-v)/2$ in the active case. Dissent has probability at most $r/w\le r$, and yields magnitude at least $r$. A weak suffix cannot raise a magnitude below $h$ past $h$ or extract a gain at or above $h$. Thus its unconditionally weighted contribution at fixed preceding history is
$$R\le2Cr(h-r)_+\le Ch^2/2.$$
The first leader $b$ has $v\le(b+\sqrt s)/2$. Consequently $r\ge(1-h)/4+(h-\sqrt s)/4$ forward, weakened by $d/4$ in reverse. As $(1-h)/4\ge15h/16$, the two bounds are $Ch^2/8$ forward and $Ch^2/8+Chd/2$ reversed. For $k\le2$, $\sqrt s\le3h/4$ removes the $Ch^2/8$ term in both. In particular the forward suffix copies even on the limiting equality.

* For $k\le2$ reversal loses at least $d(D-Ch/2)>0$ since $D-h\ge9/1444$. In forward order the best unrestricted moment requires exactly the two largest weak voters in increasing order before the unit voter. For fewer than two, prepend an unused voter. The expected squared terminal bias strictly increases by [observation monotonicity](observation7.md) applied to the positive initial magnitude instead of zero. This proves the needed [third §1](../third/README.md) implication without any strongest-position theorem. For exactly two apply the [three-observation theorem](moment.md), then raise the larger weak voter first and the smaller second to the top available pair. These increases are strict whenever needed since each replaced voter is active. Thus the only possible optimal triple is 345. Any intervening weak voter now delays $C$ beyond fourth. Unanimity of the opening has positive probability, the intervening ballot copies, and the strictly informative $C$ gain is suppressed there. With $C$ fourth, all six suffixes copy and tie.
* For $k\ge4$ unanimity through four suppresses the first leader. Its probability is at least $1/8$, since along continued agreement each confirmation probability is at least half. The loss is at least $C(1-h)^2/8$ because $(b-h)^2/b$ increases for $b\ge1$. This covers the full possible excess $3h^2/4+Ch^2/2$ above $1/4$. After division by $C$ the margin is at least $65/2888$.
* For $k=3$, $\mathbb Es\le37h^2/64$. In 345 the input to the unit voter has second moment at least $h^2/4$, and the unit moment slope is at least $9/16$ by [moment §1](../moment/README.md). Thus the excess in $\mathbb EH_1(s)$ above the benchmark is at most $(3\cdot37/256-9/64)h^2=75h^2/256$. Forward, unanimity suppresses $C$, costing at least $(C-(1+h)/2)^2/8\ge C(1-h)^2/32$. After the residual bound and benchmark allowance the margin is at least $11/11552$.
* Reversed at $k=3$, $5/4\le C\le2$, the lower gap $dD-Ch^2/2-75h^2/256$ increases with $C$ since $D-h^2/2\ge281/1444$. Its minimum is $39/2888$. For $1<C\le5/4$, unanimity suppresses the unit gain of at least $C(1-h-d)^2/32\ge(1-h)^2/32-d/16$ since $h+d<1$. Adding reversal loss and subtracting the refined residual leaves the same $11/11552$ lower margin as forward plus $d[D-1/16-h^2/8-5h/8]$, with bracket at least $99/5776$. These bounds agree in sufficiency at $C=5/4$.

All displayed minima use $h=4/19$, the worst endpoint by monotonicity.

For $C\ge2$ the cited [weakfive/fourth theorem](../weakfive/fourth.md) applies since $a_4/p<h\le4/19$ implies $6+17a_4/p<16\le8C$. There is also a direct proof avoiding this input. The forward estimates and unanimity losses above are valid without $C\le2$. In reverse the strength-$C$ ballot scores $s$ through itself. It leaves magnitude at least $(C-h)/2$. For $C\ge2+h$ all following votes copy. Otherwise the unit voter can contribute at most $Ch^2/4$ since its positive active gap is at most $h/2$. The residual bound $Ch^2/2$ still applies. Thus even observing every vote gives at most
$$h^2[1+3(2+h)/4]\le1/4-3627/27436<1/4.$$
This argument avoids a dependency on weakfive for the standalone two-strongest sufficiency result.

## Uniform sharpness and guard checks

For $h>4/19$ approach $C=1$, $p=0$ and the four lowest normalized abilities $h$ from within the strict domain. On $+++-$ under 3456 the limiting bias towards the trailer is $u=1/4-3h/16>0$, with $u-h=(4-19h)/16<0$. Its confirmation by rank 2 has limiting magnitude $(u+h)/2<h$. The corresponding probabilities remain positive. Strict [last-pair sorting](../suffix/README.md) on that live history makes 3456210 beat 3456201 for nearby admissible profiles. This suffices to disprove the uniform six-tie conclusion. Equivalently $h\le4/19$ is the intersection over $C>1$ of $8C\ge4+19h$ from frontier. The proof above does not need that equivalence as an input.


For [solve lines 441–540](../core/select_order.py), put $M=a_7$, $q=\#\{i\le6:2a_i\le M\}$, $Q=a_4/p$. I checked the hypotheses at the dispatch sites. The proofs of those separate regional results remain external inputs.

| Guard | Required consequence and boundary |
|---|---|
| $2a_2\le M<2a_3$ | Exactly $q=2$. [Two weak](../positions/two_weak.md) leaves the six ending in 10, only the first three at $2M\ge3p$. This cannot preempt either six-tie shortcut since $Q,h>C/2$. |
| $8C\ge13$ and $4+2h+17Q\le8C<4+19h$ | [Joint rule](ratio_assembly.md) gives exactly six. The upper strict test just defers stronger cases. |
| $C<2$ and $8C\ge4+19h$ | The stats key twostrong covers more than the standalone theorem. The [full frontier](../frontier/README.md) is required. Here $h<C/2$. Thus the earlier $q=2$ guard cannot intervene. |
| $C\ge2$ and $8C\ge\min(4+17h,6+17Q)$ | Every profile reaching this branch satisfies the [wedge](../weakfive/wedge.md). Otherwise $4+2h+17Q<6+17Q\le8C<4+17h<4+19h$, already handled by the joint guard. The unanimous-bias tests match its §5, including equality at ranks 0 and 1 and after confirming rank 2. In the overlap $8C\ge4+19h$, the unanimous magnitude divided by $p$ is at least $C/2-1/4-h/8-Q/16>h$, so all six are returned. |
| $50M\ge123p$ | [Critical ratio audit](critical_ratio.md) covers the two-score comparison and use of its upper rational cutoff. |
| $250a_1\ge249M$ or $100a_1\ge99M$ and $4M^2\ge1$ | Both tests are in [cluster](../regimes/cluster.md), with $M$ as unit. Only two orders can win. Uniqueness of the crossing is unnecessary here. |
| $2a_2>M$ | $q=0,1$. [High case](../EIGHT_ORDERS.md) leaves seven representatives after omitting 3456120, three for $2M\ge3p$. |
| $2a_4\le M<2a_5$ plus the small-four tests | Exactly $q=4$. [r4small](../r4small/README.md) needs $(p/M,a_3/M)\le(13/16,3/16)$ or $(a_5/M,a_3/M)\le(2/3,9/64)$ componentwise. Both alternatives and equality are implemented. It strictly excludes the other fully informative orders and extra copier representative. |
| $8M\ge13p$ or $2a_5\le M$ | [Ratio](ratio_assembly.md) and [half](../half_four/README.md) together justify four_orders. At $M\ge2p$ it uses three_orders. The remaining profiles use general screening. |

The two-weak, high and small-four exits also need [copier representatives](../six_positions/seven.md) and [interleaving](../six_all/slots.md) for exact tie recovery. The all_ties false path needs only one maximizing fixed order. I found no missing regional precondition. The dispatch audit does not replace the separate proofs of the general rank screen, copier recovery or frontier §§2–3.

## Evidence

    .venv/bin/python3 -B n7/audit/two_strong.py --global tmp/n7/independent_audit

[PASS] The checker verified the identities and positive margins, all 42 placements, the 64 diagnostic profiles by direct state likelihoods for 384 tied scores, and four strict failures beyond the uniform threshold. It matched 12 source files to the initial archive and checked the clean pyextra01/twostrong--check receipt, driver, exit code, evidence and log digest. The [original diagnostics](../twostrong/check.py) compare the universal six values exactly and use the global grid upper bound $H+35$ at 140 bits on all outsiders. The variable rest maximizes their lower endpoints, which suffices for an upper bound since all widths are identical. No exact runner-up claim is needed.

The global option separately tested 20 boundary profiles across ten dispatch cases by [two-state enclosures](state_enclosure.py). It enumerated 100,800 fixed orders and refined every overlapping score with [direct state integration](ratio_assembly.py). All maximizing sets and values agreed. These finite tests supplement the analytical argument.
