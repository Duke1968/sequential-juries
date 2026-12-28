# Seven voters under honest sequential majority

**The [eight-order theorem](EIGHT_ORDERS.md) holds on the full strict domain. The family is minimal.** The proof uses integer interval certificates. The [short selector](v3quarter/choose.py) gives one optimum and the [full selector](core/README.md) recovers ties. Each row below is a strict global winner on an [explicit region](regimes/neighborhoods.md). The model has two equiprobable states, independent signals conditional on the state with densities $(1\pm a_i s)/2$ on $[-1,1]$, and $0<a_1<\dots<a_7<1$. All votes are public. A voter names the posterior favorite after observing the history and their signal. A fixed permutation maximizes the probability $\rho$ that four votes favor the true state. Digit $j$ means $a_{j+1}$.

| Order | Ability vector witnessing a unique maximum |
|---|---|
| 3456210 (ADO) | $(1,6,7,10,11,12,13)/19$ |
| 2456310 | $(1,2,3,4,5,6,7)/13$ |
| 2356410 | $(1,8,9,13,14,15,16)/25$ |
| 3456120 | $(18,19,20,30,49,52,53)/57$ |
| 3465210 | $(2,3,4,12,14,15,16)/62$ |
| 3564210 | $(10,13,14,104,105,106,118)/1237$ |
| 4563210 | $(4,5,6,1076,1077,1088,1367)/4222$ |
| 3465120 | $(56,57,58,137,177,178,192)/1127$ |

The fourth example rules out a necessarily decreasing suffix after the strongest voter. The last four rule out compulsory placement of the strongest voter fourth. [Exact comparisons](search/README.md) check the full set of 5,040 orders at each witness. They are finite computational results. The eighth order disproves the original seven-order conjecture. With ratios fixed, the winner can change [at least five times](adversarial/README.md) as abilities increase proportionally. Even ADO can lose optimality and regain it.

## Where the order is known

**Position theorem.** Every optimum, including every tied one, puts the strongest voter **third or fourth**. At $a_7/a_6\ge3/2$ every optimum puts that voter **fourth**. The [proof and selection table](positions/README.md) give at most **eight orders** for the maximum before tie recovery, falling to four at $3/2$ and three at $2$. The proof uses integer interval certificates.

**Fourth voter.** If $2a_5\le a_7$, the [ten-opening theorem](seven_twohigh/top.md) forces an increasing pair followed by $a_6,a_7$ at every ratio. If the strongest is third, [both adjacent voters exceed $a_7/2$](high_second/README.md), including all ties. If the strongest is fourth, [two endings suffice](positions/final_three.md) for every opening. If the strongest is fourth and all three later abilities are at most $a_7/2$, the opening pair increases. Writing $q$ for the number of abilities at most $a_7/2$, the [counting proof](positions/openings_seven.md) leaves at most [six representatives](four_weak/README.md) for $q=4$ and [four](half_four/README.md) for $q\ge5$. Each of the four wins uniquely somewhere with $q=5$.

**Two orders.** For $q=4$, [two scores suffice](r4small/README.md) if $16a_6\le13a_7$ and $16a_3\le3a_7$, or if $3a_5\le2a_7$ and $64a_3\le9a_7$. Compare $3456210$ and $2456310$. A [unique optimum](r4small/checks.md) for the latter beats every six-list.

**Every ability ratio.** If any optimum has at most five informative voters, [six representatives suffice](five_last/README.md). They are $34562,24563,23564,34652,35642,45632$ followed by $10$. Each prefix is necessary even for exactly five informative voters. The [exact rule](core/select_order.py) compares six scores through five and retains all five-vote ties. A [mixed tie](five_last/mixed.md) shows that orders using more informative voters can attain the same maximum. The proof uses integer interval certificates. For fixed top five abilities, the [exact radical threshold](six_positions/threshold.md) determines when a sixth observation strictly improves reliability.

* **Six observations.** The [representative theorem](six_positions/seven.md) reduces 720 orders to six scores before tie recovery, three from $C=a_7/a_6=3/2$ and two from $C=2$. Each representative appends rank 1 to a five-voter representative above. The strongest votes third or fourth. The proof uses integer interval certificates.
* **Seven informative voters.** The [exclusion of second place](seven_highfour/README.md) combines successor bounds, insertion, an adjacent exchange and direct comparisons. The [exclusion of fifth](seven_nofifth/README.md) uses different rotations according to the initial agreement magnitude.
* **At least one copier.** In each such seven-voter optimum the [first two informative voters](six_positions/transfer.md) increase. The strongest acts third or fourth in the actual order and must act fourth from $C=3/2$. A deterministic vote between informative ones can change their positions.

* **Optimal orders with a copier.** [Deferring copies](six_all/README.md) shows that some optimum contains a copier exactly when $B_7=B_6$, the stopped optimum on the six strongest at quota four. Append rank 0 to a winning [six-voter representative](six_positions/seven.md). [Six examples](six_second/tail.md) force distinct representatives even in this case. Fully informative orders can tie.

* **Four candidates suffice for $C=a_7/a_6\ge13/8$.** The [four-order theorem](four_close/README.md) gives $3456210,2456310,2356410,3456120$. Each [wins uniquely](four_close/witnesses.md) with the same top three abilities at $C=13/8$. Every optimum opens $3456,2456$ or $2356$. The [selector](core/select_order.py) compares at most four scores and restores all ties by threshold comparisons. The proof uses integer interval certificates.

* **Five switches with only the weakest ability varying.** The [exact example](four_close/switches.md) alternates between $2456310$ and ADO with five isolated crossings. Holding the six strongest abilities fixed gives at most [37 interior copying thresholds](four_close/pieces.md) for the four scores at $C\ge13/8$ and [36](four/README.md) from $7/4$. Both bounds are attained.

* **Sharp six-way tie threshold with three ratios fixed.** For $C=a_7/a_6\ge13/8$, fix $C,H=a_5/a_6,Q=a_4/a_6$. Exactly the six completions of $3456$ maximize reliability for every remaining choice of scale and weaker voters if and only if $8C\ge4+2H+17Q$. The [proof](weakfive/joint.md) and its [extension](positions/threshold.md#2-tie-threshold-and-second-ability) account for stopping after dissent. The result implies both fixed-ratio thresholds below in this range.

* **Opening structure.** The [first reduction](positions/openings.md) forces $(a_i,a_j,a_6,a_7)$ with $i<j\le5$. The [ordered suffix comparison](suffix_ordered/README.md) then leaves at most two completions of each prefix, even when another voter can overturn confirmation by the strongest. These are intermediate steps of the four-order proof.

* **Sharp uniform threshold for six ties.** Fix $h=a_5/a_6$. Precisely the six orders starting with 3456 maximize correctness for every admissible profile at this $h$ if and only if $h\le4/19$. The [hand proof](twostrong/README.md) and the [third-place construction](positions/boundary.md) show that for each fixed $1<C<C_0$ the strongest voter can be forced into either third or fourth place by varying the weaker abilities.

* **How sharp is the fourth-place condition?** The [uniform bound](third_halves/README.md) gives $C\ge3/2$. Conversely, [for every ratio](positions/boundary.md) $1<C<C_0\approx1.28420331$ there are profiles where all optima put the strongest third. The sharp cutoff lies in $[C_0,3/2]$.

* **Changing only the fourth ability.** For every $1<C<C_0$ a [hand proof](positions/vary_fourth.md) gives six fixed abilities for which varying $a_4$ forces fourth at one endpoint and third at the other. Somewhere between, the two positions tie.

* **Exactly three candidates for $a_7\ge2a_6$.** The [three-order theorem](three/README.md) reduces the maximum to $3456210,2456310,3456120$. All three are indispensable. Every optimum opens $3456$ or $2456$, and posterior thresholds recover every other maximizing suffix with no further scores. The proof uses integer interval certificates. The [implementation](core/select_order.py) exposes this rule directly as `three_orders(a)`. The general selector uses the one- and two-order shortcuts below where available. With $a_2,\ldots,a_7$ fixed, [three piecewise quadratics](three/README.md#6-a-symbolic-rule-as-the-weakest-ability-varies) give the choice as $a_1$ varies. The sharp bound on the number of interior copying thresholds is 18.

* **Sharp ADO threshold.** Put $C=a_7/a_6$. The least ratio guaranteeing ADO is the [algebraic constant](sharp/README.md) $2.465197359983933846<C_*<2.465197359983933847$. The [global proof](critical/README.md) establishes optimality at equality and gives all ties. It uses finite rational coefficient checks without subdivision. At $C\ge2.46$, varying only the weakest ability gives at most [one open interval of strict ADO failure](critical/interval.md), with quadratic endpoints. A [hand proof](late/quarter.md) covers $C\ge21/8$, with sharp threshold $23/8$ for guaranteeing six tied suffixes.
* **Two candidates for $C\ge2.46$.** [Every optimum opens 3456](lower_open/README.md). Compare $3456210$ and $3456120$ for the maximum. Every $2.46\le C<C_*$ admits a strict profile with $3456120$ uniquely optimal. An [exact witness](sharp/README.md) places a failure of ADO within $10^{-15}$ of $C_*$.
* **Sharp condition for six suffix ties at fixed top ratios.** Hold $C>1$ and $h=a_5/a_6$ fixed. Exactly the six completions of $3456$ are optimal for every admissible profile with these ratios if and only if $8C\ge4+19h$. The [analytical proof](frontier/README.md) covers the entire ratio range, including equality. At $C=2$ the threshold is $h=12/19$.
* **Sharp condition with $a_4$ fixed relative to $a_6$.** For fixed $C\ge13/8$ and $Q=a_4/a_6$, the same six completions are exactly the maximizing set for every admissible profile if and only if $8C\ge6+17Q$. The [hand proof](weakfive/fourth.md) covers $C\ge2$. The [joint threshold](positions/threshold.md#2-tie-threshold-and-second-ability) gives $Q=7/17$ at $C=13/8$ and $Q=8/17$ at $C=7/4$, uniformly over $a_5$.
* **Analytical ADO region.** At $C\ge2$ and $8C\ge4+17h$, every optimum begins $3456$ and ADO wins. The [proof and tie rule](weakfive/wedge.md) use no polynomial certificates. The line is sharp for excluding gains after a split opening pair under $3456$. At $C=2$ this gives $h\le12/17$, extending the [two-thirds theorem](weakfive/README.md).
* **Fully informative orders.** The [rank proof](EIGHT_ORDERS.md) reduces $q=0,1$ to seven representatives. The [suffix comparison](suffix_all/gap.md) bounds what a weakest-first suffix can gain over stopping after six. A [monotonicity theorem](sorted_three/README.md) gives bounds for decreasing suffixes. The [refined test](suffix_refined/README.md) bounds any weakest-first exception using the actual tied biases. If the strongest acts third, the [opening condition](third_pair/README.md) requires $3y>a_7$ or $x+2y>a_7$ for the first two abilities $x,y$.
* [Four informative positions](four_rotation/README.md). In an optimal representative with only four informative positions, the possible openings are $3456,3465,3564,4563$. This reduction invokes the n=5 analytical rotations. The [small-tail criterion](four_rotation/tails.md) gives full seven-voter families realizing each opening. It can be applied independently by comparing all 24 four-observation values.
* **Informative voters.** In every optimum with $k$ informative voters, these are [exactly the $k$ strongest](six_all/README.md). The six-vote case uses integer interval comparisons. [Tally and copying thresholds](six_all/slots.md) recover every placement of the remaining voters without scoring interleavings.
* **Full-domain restrictions on the last three.** For unused abilities $a<b<c$, the [suffix test](suffix_all/README.md) rules out informative $acb$ whenever $15b\ge7a+8c$. With $a_5\le2a_7/5$ the strongest [cannot act sixth or seventh](late_all/README.md).
* [One sufficiently weak voter](single/README.md). For any fixed six strongest the optimal value and the entire set of ties are independent of $a_1$ once it is sufficiently small. For the stopped six-voter maximum, three representatives suffice from $C=3/2$ and two from $2$. The exact insertion test permits nonconsecutive positions for the weakest voter.
* [Two sufficiently weak voters](pair/README.md). For any fixed five strongest, their optimum through vote five settles the optimum for all sufficiently small $a_2$. The [five-observation theorem](five_last/README.md) leaves six orders. From $C=13/8$ the [derivative comparison](five_close/README.md) reduces the maximum to $34562$ and $24563$. The analytical implementation retains all 120 for computing the sufficient range. An insertion test recovers every tie.
* **[Three weak voters](weak_threshold/uniform.md).** The eight candidates suffice for all sufficiently small $a_3$ uniformly with $(a_4,a_5,a_6,a_7)$ in any compact subset of the strict interior. The comparison handles moving copying thresholds and arbitrarily small weak gaps. The [earlier finite rule](weak_search/boundary.md) gives explicit profile-specific tests and full tie recovery.
* [Single crossing](regimes/cluster.md). If $a_1\ge.996a_7$, for each fixed profile of ability ratios there is one threshold in $t=a_7^2$ between $1/3$ and $3/4$. Below it $2456310$ wins. Above it ADO wins. At the threshold these two tie. If $a_1\ge.99a_7$ and $t\ge1/4$ the same two candidates suffice. This theorem uses rigorous interval arithmetic for position derivatives.
* [Open winning regions](regimes/neighborhoods.md). A common bound on changes in reliability converts each strictly positive exact gap to a neighborhood where optimality persists, including across herding switches.

### Additional restrictions with seven informative votes

Let $q$ count abilities at most $M/2$. With $q\le3$ in a seven-informative optimum, positions two, three and four all exceed half. The [rank bounds](positions/openings_seven.md) for $q=0,1,2,3$ are $7,7,6,8$. With [one weak voter](positions/one_weak.md), each representative ends in zero and starts with an increasing pair. With [two weak abilities](positions/two_weak.md), the six-list representatives suffice and end in $10$. The [three-weak list](positions/three_weak.py) has four words with the strongest fourth and four with the strongest third. The [middle](q3mid/README.md) and [upper](q3top/README.md) bounds remove $3564120$. The weak-opener comparisons for [a higher third voter](q3down/README.md) and [a higher fifth voter](q3up/README.md) complete the strongest-fourth exclusions.

**At least two weak voters.** The [eight-order proof](v3quarter/README.md) and [short selector](v3quarter/choose.py) apply when $2a_2\le M$. The [eight strict witnesses](positions/q3sharp.py) already lie in $2a_3<M<2a_4$, so this fixed family is minimal. For exactly four weak voters [six suffice](four_weak/README.md), and for five or more [four suffice](half_four/README.md).

All quantities below are in units of $M=a_7$. These strict comparisons preserve every maximizer.

* A putative strongest second would require [third ability above $5/6$](seven_middlez/README.md) and [fourth ability above $5/8$](seven_midlows/README.md). The [remaining region](seven_highfour/coverage.md) admits a strict improvement using the [posterior moment inequality](seven_moment/README.md) or a fixed prefix.
* When the strongest is [third](seven_thirdinc/README.md) or [fourth](seven_fourinc/README.md), decreasing openings are excluded in several regions. Sorting the first pair alone can lose even when all seven voters are informative. See the [exact obstructions](seven_thirdinc/obstructions.py).
* A [strongest fifth](seven_nofifth/README.md) always loses. The proof uses fixed comparisons selected by the first pair's agreement magnitude. A [rational counterexample](seven_nofifth/obstructions.py) shows why keeping both openers among the first three cannot always work.

## Selecting an order for arbitrary input

The [short proof and exact rule](core/order.md) give an explicit comparison for every fixed prefix and fifth voter. The [compact implementation](core/pair_rule.py) uses at most 240 prefixes with the certified restrictions, or 840 using only the analytical proof. Both recover all ties.

The [prefix rule](core/README.md) returns all maximizers at a given rational input. It uses [deferral and the four-vote benchmark](opening/README.md) and [conditional suffix dominance](suffix/README.md). The main bound treats six completions together. The [eight-score rule](EIGHT_ORDERS.md) gives one winner with at most eight exact evaluations. The [slot rule](six_all/slots.md) restores tied placements of copying voters.

From the project root, run

~~~sh
python3 n7/core/select_order.py 1/13 2/13 3/13 4/13 5/13 6/13 7/13
~~~

Use seven increasing decimal or fraction strings. The displayed probability is rounded. The function `solve` returns an exact fraction. Setting `regions=False` disables the special regimes, including the computational cluster argument. This fallback works independently of the eight-order theorem. The separate rules for [one](single/rule.py), [two](pair/rule.py) or [three](weak_search/small_rule.py) sufficiently weak voters return all maximizing orders and the exact value when their sufficient conditions hold. Otherwise they return no decision.

## Verification

Run `sh n7/run.sh` from the project root with Python 3, NumPy, SciPy, SymPy and clang++ with C++17 support. This includes the workspace verification gate when available. The general selector itself uses only the Python standard library. [Progress and open problems](PROGRESS.md) distinguish analytical proofs, computer-assisted results and searches. No external referee has reviewed these proofs.
