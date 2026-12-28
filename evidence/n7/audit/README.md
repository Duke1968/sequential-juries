# Independent eight-order audit

**The [corrected proof](../EIGHT_ORDERS.md) passed the computer-assisted audit.** Read the [conclusion and limitations](CONCLUSION.md), [twelve amendments](revisions.tsv), [stage ledger](stages-bind23.tsv) and [execution evidence](evidence-bind23.tsv). The preserved source is `tmp/n7/independent_audit/initial/baseline.zip`, SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`.

[Bind23](last_review.py) closes every pending row of [bind22](after_bind22.md). All 214 stages have zero outstanding primary drivers. The ratio, copier and secant checks passed without partial options. The [shift review](shift_review.md) supplements the 375 compiler checks. The notes below preserve intermediate results, including incomplete snapshots and superseded errors. Use bind23 for current status.

## Evidence

* [Independent likelihood derivation](likelihood.md). All 75,600 exact scores agreed across the eight strict witnesses and seven additional profiles. The calculation exercised 138 live threshold equalities. It recovered both six-way ties. It does not establish sufficiency.
* [Copier and six-vote dependencies](copier.md), [positions and suffixes](positions.md), [weak-ability cases](weak.md). Trace all imported five-voter results in `abbreviated/` even if a shorter proof becomes available.
* [Replay ledger](runs.tsv). PASS means a fresh process returned success and emitted the expected results. INCOMPLETE includes running or interrupted jobs. QUEUED is unstarted. The ledger covers the registered batches only. Source and mathematical review are tracked separately.
* RECHECKED on q0down preserves the initial checker failure. The driver produced all 16 labels, with 14 nonempty panels. For $x\ge3/4,w\ge7/8$ it defers two panels to [opening reversal](thirdinc.md) and [suffix spacing](suffix_base.md). [Reconciliation](deferred.tsv) checks the 17 chart traversals including all six chart 10 pieces. For these older runs the comparison matched every stored success line and hashed the logs at reconciliation.

## Source coverage

[Proof obligations](obligations.tsv) assign 219 original invocations and 127 additional Python checks. The additional_python column relates checks to their subjects without using diagnostics as premises. It separates six_front/active.py from six_front/active.sh. [Python sources](python_sources.tsv) inventories all 389 archived Python files under n7, including the 142 catalogued invocations, five additional checks, libraries and search tools. Additional diagnostics and revision replays have separate records. Check individual edges and the attached analytic arguments before inferring mathematical closure.

[Source and log reconciliation](evidence-bind04.tsv) records all 199 shell invocations, 147 Python invocations, five control jobs and five original failures or superseded attempts. [The checker](bind.py) verifies the driver, arguments, baseline or revision, hash timing and transcript before including a completed job. For logs hashed later, every nonblank line had to match a stored success marker. The table is a snapshot. An invocation still requires mathematical review after execution.

At bind04, 78 of 199 shell invocations had completed, 2 were running and 119 were queued. The Python ledger includes 31 checked products and 116 executions still requiring classification or review. In particular [q4opener](q4_weakthird.md) completed all 48 panels with 22,729,058 visits and 11,364,461 accepted leaves. The full selector theorem is still under audit.

The 2026-12-27 [checkpoint](../../ado-n7-audit-in-progress-2026-12-27.zip) freezes bind04. Its SHA-256 is `3d9b55dfca48d97eb02a2499557292d4ae85531acb55392a61435156c53789e4`. The manifest, receipt checks and evidence reconciliation passed after extraction. This is an incomplete snapshot.

[Bind05](evidence-bind05.tsv) adds the 16 [promotion](v3finish.md) charts, four [first_b](first_sixth.md) tests and two [q4suffix](q4_suffix.md) aggregates, for 81 completed shell invocations. The latter also passed the independent check with 39,747,715 visits and 19,869,134 leaves. Reproduce with `.venv/bin/python3 -B n7/audit/q4_suffix.py tmp/n7/independent_audit q4suffix/obstruction q4suffix/run`. The related t4leader and q4credit certificates remain separate obligations.

For an incomplete portable snapshot, bind the current ledger, run `.venv/bin/python3 -B n7/audit/stage_status.py current`, then `.venv/bin/python3 -B n7/audit/checkpoint.py --snapshot current --out audit-in-progress.zip`. This preserves the original zip, ten targeted revisions, the earlier index and root gate, closed logs, independent checks and open obligations. The procedure extracts the package into a temporary directory and checks the evidence there.

The [strongest-fourth opening](../positions/openings_seven.md) references u7bca. The five other supplemental shell drivers have their own stages. The [half-fifth comparison](../seven_halffifth/README.md) supersedes seven_fifth. The former seven_second and u3thirdedge restrictions, [refined spacing screen](../suffix_refined/opening.md) and [small-ability separation](../weak_threshold/separation.md) have separate scope. Their results are not used to discharge an unrelated proof obligation.

[Independent results](standalone-stand01.tsv) record 16 checkers, their digests, Python version and log evidence. [Gap](gap.md), [moment](moment.md) and [suffix](suffix_all.md) address earlier strict comparisons.

[Driver inventory](scope.py) reconciles 199 nested shell files. The schedule includes 179 earlier and 20 high invocations. Three search programs and their build scripts are exploratory. The helper `low_b_below/open.sh` runs inside its parent. In particular, 23 additional q1–q3 invocations do not appear in the main suite. The 142 Python entries include probes and diagnostics. Classify those separately from proof obligations.

[Source dependencies](includes.tsv) list 347 local include sites over 365 C++ files, acyclic with longest path ten. This does not establish acyclicity of mathematical implications. [Section map](inherited.tsv) reconciles all 65 earlier mathematical source files with 57 sections. The archive omits the [editorial index](../../abbreviated/manuscript.py#L7). Its workspace SHA-256 is `67f3dfc6895f5e1753ba870a5857cb4bb28f372037be5062156f56b350f8d0fd`. Retain it and the generated map in the release.

* [Five-voter assembly](five.md) links the five inherited blocks.
* [Exact selector and copy recovery](selector.md) identify the domain obligations behind each branch.
* [Centered bounds](centered.md) and [opening comparison](thirdinc.md) cover two methods in q0down. The latter depends on the full spacing inequality.

## Independent evidence and corrections

* [All 20 high replays](high_replays.tsv) cover 202 products, of which 200 are nonempty, with 417,577,474 visits. Two q0down products defer to the opening argument. The source reviews distinguish [strongest third](high_third.md), [upper exchanges](upper_exchange.md), [strongest fourth](high_four.md), [full q0 partition](q0_pruning.md) and [promotions](promotions.md). The [independent terminal probes](high_suffix.py) add 11 rational identities and 6,384 instrumented comparisons. The probes do not quantify over the whole domain.
* [Second independent suite](standalone-stand02.tsv) records ten checks, including [critical ratio](critical_ratio.md), [cluster](cluster.md), [early](early_position.md) and [late](late_position.md) exclusions, [last pair](last_pair.md) and [third cut](third_cut.md). The [first seven](first_seven.md) and [q3 panel](q3_split.md) checks also address earlier case coverage.
* [Active middle](active_middle.md) includes an independent reconstruction with a different secant decomposition on a 32-bit fractional grid. It proves 492,181 leaves and verifies the wider input box for the active-pair coefficient bounds.
* **Derivative gap.** In [critical/interval.md](../critical/interval.md), separately bounding two negative corrections did not control the sign of their combined derivative. Keeping the common mass gives $-m(1-v^2/w^2)/4\le0$. [Eight reruns](ratio-repair01.tsv) pass on a revision differing from the baseline only in this argument. The [selector documentation](../core/README.md) now points to the later global argument.
* **Copying clarification.** In [suffix_half/bounds.md](../suffix_half/bounds.md), after unit dissent the second voter may copy. The extrapolated term is then nonpositive with a nonnegative multiplier and lower-bounds zero. [Revision replay](repair_half.py) checks this sign, isolates the three documentation changes and repeats the suffix, selector and audit drivers. Both changes leave the executable proofs unchanged.

The [suffix theorem](suffix_base.md), [large-ratio suffixes](third_last.md) and [half-ability cases](half_open.md) have independent audits. The latter checks 79 products against the clean runs. [Reconstruction of the probability probe](probe_recheck.py) handles three pydep01 diagnostics that could not load the unbuilt library. The pydep02 jobs build from the archived sources in isolated extractions. These are diagnostics only.

[Earlier checks](standalone-stand03.tsv) bring the three recorded independent suites to 33 scripts. [Receipt verification](receipts.py) compares their log and source hashes, the terminal probe inputs and outputs, and the two revision archives. The [three-text replay](half-repair03.tsv) reproduces 330,091,342 visits in 52 panels and passes both selector checks and 18 audit checks. Further reviews cover [second versus third](adjacent_seven.md) and [the copying and third–fifth exchanges](copy_middle.md).

The [fourth](standalone-stand04.tsv) and [fifth](standalone-stand05.tsv) suites bring the total to 48 independent checks. See [opening and ratio reductions](opening_ratio.md), [sharp quarter bounds](quarter7.md), [the optional refined suffix result](refined7.md), [three weak and descending](q3_down.md), [four weak and strongest third](q4_thirdA.md), and [first versus sixth](first_sixth.md). SYMBOLIC requires a fresh match of both 88,806-coefficient results and the auxiliary markers. It is separate from interval panel counts.

The [sixth](standalone-stand06.tsv) and [seventh](standalone-stand07.tsv) suites bring the total to 58 distinct independent checkers and 59 runs, including broader replay coverage for [late positions](late_high.md). The [mixed tie](mixed_length.md) is verified over all 5,040 orders by separate likelihood enclosures. See also [second versus fifth and sixth](second_tail.md), [three weak](v3positions.md), [high fifth or sixth](v3_high.md), [remaining three-weak ranks](v3finish.md), [two high opening voters](q4_xy.md), [weak third voter](q4_weakthird.md), [the omitted agreement tie](q4_suffix.md), and [four-weak middle ranks](q4_middle.md).

**Position test correction.** At $(2905,4774,5285,5754,6118,7000,10493)/15000$ the two-weak shortcut returned the unique winner 3456210 and correct exact score. The archived test incorrectly required statistics from the skipped rank search. The [revision](repair_position.py) separately exercises that search with tie recovery on all 83 profiles at 32 and 90 bits. It also corrects an obsolete count in late_dp. The selector itself is unchanged. Preserve the initial pyextra01 failure and the [replacement evidence](position-repair04.tsv).

[Bind08](evidence-bind08.tsv) reconciles 94 completed shell invocations of 199. Of these, 60 passed the panel parser, 33 passed job-specific checks and one was symbolic. Two jobs were active and 103 queued. Of 147 Python invocations, 116 still need classification or review. Completion of a job alone does not discharge its mathematical dependencies.

The [eighth](standalone-stand08.tsv), [ninth](standalone-stand09.tsv) and [tenth](standalone-stand10.tsv) suites bring the count to 75 distinct independent checkers. New arguments cover [sorted tails](sorted_tail.md), [ordered moments](ordered_moment.md), [fifth-place rotations](half_fifth.md), [position five](no_fifth.md), [weak fourth](third_low.md), [high third](half_cases.md), [opening restrictions](third_pair.md), and four weak voters from [44](q4_44.md) via [small abilities](q4_small.md) and [19](q4_19.md) to [six](q4_finish.md). The inventory separates the strongest-third restrictions from the high-second restriction that invokes them. It also traces the small-ability bound into the 19-word stage and [shared sixth-voter certificates](q2_six.md) into the single-weak case.

The sixth [correction](repair_score.py) restores the constant one in the [score through four](../q2down/README.md#L41). Its cancellation leaves the secant and executable unchanged. The checker reconstructs the change from the frozen source and verifies the symbolic identities, 540 exact likelihoods and 270 secants. The earlier five-file revision remains intact. The [54 weak-third panels](q4_weakthird.md) and [20 weak-opener panels](q2_start.md) now have full transcripts. See also [middle exchanges](q2_middle.md), [sixth high](q2_late.md), [prefix changes](q2_exchange.md) and [the last six orders](q2_last.md). The 96 charts for [thirdLow](third_low.md) still require a complete run.

[Bind09](evidence-bind09.tsv) records 101 completed shell invocations, two running and 96 queued. The 81 [independent checkers through suite eleven](standalone-stand11.tsv) include [the one-weak exclusions](q1_fifth.md), [opening cuts](q1_exchange.md), [the two late-high exclusions](q3_late.md), [the third-position proof](v3_third.md) and [the remaining two suffixes](v3_bounds.md). The six-list proof now explicitly uses [weak extension without rank classification](weak_lift.md) and [the first three third-position comparisons](six_third.md) before dealing with a copying middle voter. See also [the six-list suffix proof](six_tail.md).

The [middle cases](q4_middle.md) passed both fresh receipt checks. The [leader and suffix checks](q4_suffix.md) matched both leader panels with 3,394 visits, the separate obstruction and both suffix aggregates. Joint q4credit remains open. Of the 116 Python executions awaiting review in this snapshot, the source inventory identifies 5 rank programs, 7 witness programs, 4 selector tests, 8 symbolic or mixed checks and 92 other checks. These counts include diagnostics and confer no mathematical status.

[Bind11](evidence-bind11.tsv) records 106 completed shell invocations, two running and 91 queued. [The low third-voter branch](third_low.md) matches 96 charts and the separate copying case. [The third-position comparisons](third_pair.md) match 19 conditional and direct certificates. A receipt establishes the scope of a replay. Each mathematical implication and each implementation still needs its own review.

Through [suite fourteen](standalone-stand14.tsv), 90 distinct checker digests have receipts. The original [fourth-position test](q4_44_stand08.py) undercounted its extension comparisons. Each of 150 profiles has two suffixes. The [corrected checker](q4_44.py) requires 300 comparisons and recovered five r4third panels with 115,663,084 visits. The initial audit failure is retained. [The score correction](repair_score.py) restores the constant 1 in the q2down formula. It cancels in score differences.

[Independent state probabilities](state_enclosure.md) and [exact rational scans](ratio_witnesses.py) agree on the winners across 19 seven-voter profiles, each with 5,040 orders. Three six-voter profiles add 2,160 rational scores. [The Python output inventory](products-bind09.tsv) cross-checks 43 reported quantities from 24 of the 116 executions at bind09. The remaining 92 require classification or further review. The preceding bind09 archive has SHA-256 `ce12bee09ec163fd17a467d94c99e14d1289ffb2fa7094acd062bf5117a37c43`.

### Rank audit and bind13

[Bind13](evidence-bind13.tsv) records 113 of 199 shell invocations complete, two running and 84 queued. [Suite fifteen](standalone-stand15.tsv) raises the number of distinct independent checker digests to 95. The preceding bind11 archive had SHA-256 `14bea0c6f50104277df045be8bd5f12425cf379a1785699a6f846af7104d6684`.

* The [seventh correction](repair_ranks.py) replaces a miscalculated derivative in the [suppression argument](../ranks/README.md#L64). Its sign remains strictly negative on the active branch. The derivative vanishes at clipping. No executable premise changed. The independent rank check and the original exact tests both passed again.
* [Rank and copier insertion](six_ranks.md) separates the five-voter rank statement from the complete five-voter classification. The six-voter chain uses [stopped insertion](six_strong.md), [the copying criterion before split and the curvature argument after split](six_insertion.md), the threshold prefix and the weighted exchange. The rank verifier covers 5,040 words, 34 mixtures and 471 interleavings. The six_all interval evidence remains pending.
* [Five-voter positions](five_positions.md) and [five-voter end cases](five_end.md) record the reduction from 120 words, the unrestricted weak-pair embedding and the distinct five-list and seven-voter scans. Pending interval runs and earlier lemma checks remain separate obligations.
* [Fourth-position suffixes](q4_suffix.md) now match q4credit/tie with two panels and 153,820,249 visits and q4credit/joint with 14 panels and 22,969,144 visits. The q2down run recovered 16 panels with 14,027,340 visits. Its written score correction does not change its secants.

### Thresholds, ratio branches and bind15

[After bind13](after_bind13.md) the [intermediate ledger](evidence-bind14.tsv) reached 141 shell jobs. [Bind15](evidence-bind15.tsv) records 144 of 199 complete, two running and 53 queued. [Stage status](stages-bind15.tsv) includes direct and inherited pending jobs, reference hashes and a separate column for auxiliary diagnostics. The sufficiency argument currently reaches 210 drivers with 55 pending, of which 36 feed the copier argument. These are counts of executions and assignments. The logical and implementation audit remains open.

* **Eighth correction.** In [unit_below §4](../unit_below/README.md) a claimed equality was an upper bound. The [corrected identity](unit_cuts.md) has nonnegative slack. The executable comparison is unchanged. [A fresh replay](repair_unit.py) after all eight revisions matches four panels, 1,812,742 leaves, depth 42. The archived source is retained.
* [Weak ties](weak_ties.md) rebuild all 13,479 rational nodes of the three earlier trees. [Small openings](small_caps.md) repeats all eleven strict bounds with independently rounded arithmetic at scale 2⁴⁰. Its distinct split policy yields 90,171 positive leaves and 46 discarded boxes. See also [middle](middle_cuts.md), [pair](pair_cuts.md), [late](older_late.md), [weak fourth](weak_fourth.md) and [last three](final_three.md).
* [Three and four candidates](ratio_assembly.md) assemble the [suffix](ratio_suffix.md), [sixth-slot](ratio_d.md) and [fifth-slot](ratio_b.md) comparisons. At the snapshot the lower band still awaited four exchanges. The [joint threshold](weak_ties.md) implies the fourth-ability condition. The fifth-ability opening needs a different argument. See [sorted substitution](older_fourth.md), [original hand proof](wedge_hand.md) and [older frontier](older_frontier.md).
* [Suite 16](standalone-stand16.tsv), [17](standalone-stand17.tsv) and [18](standalone-stand18.tsv) bring the total to 116 distinct independent checkers. The [eight neighborhoods](neighborhoods.md) use fresh rational likelihood comparisons at all centers. [Additional Python roles](extra_roles.tsv) classify the other 92 execution records and their 113 labels separately from the 24 products. Log matching alone establishes no theorem.

### Exact selector and bind16

[Bind16](evidence-bind16.tsv) has 149 of 199 shell runs complete, two active and 48 queued. [The dependency ledger](stages-bind16.tsv) records 50 pending in sufficiency, 34 of those in the copier argument and two in the large-ratio chain. The latter are first_b_close and low_b_close. These counts overlap. [Suite 19](standalone-stand19.tsv) brings the total to 120 distinct independent checker digests. Historical snapshot [bind15](evidence-bind15.tsv) was extracted and reconciled successfully, SHA-256 `410d849d4a00de2dc9a892867f573efc29226a8a6fdb5aaf3f2f27b17f4963a4` for its package.

* [Selector guards](two_strong.md) use [the full six-tie frontier](full_frontier.md). The fixed-ratio frontier and the uniform two-strongest condition have different quantifiers. The audit reconstructed 15 quartic lower bounds and a cubic, compared all orders at 36 boundary profiles, and checked nine strict failures beyond the frontier.
* [Fallback and ties](selector_fallback.md) distinguish a sufficient set for the maximum from a family representing every optimal informative subsequence. The implementation retained the necessary starting scores across all 377 rank cells. Both modes agreed with independent likelihoods at one and 90 bits on all 16 profiles. This proof route for the shipped starting lists still needs every upstream strict exclusion and copying case.
* The two close sixth-exchange checks matched 10 panels with 39,220,587 accepted boxes and the separate 6,712,639-node traversal. The q1third and q1fifth checks recovered 33 interval records. The ledger initially expected a positive six-vote diagnostic count in u3weak:high. The source uses the seven-vote comparison there. The corrected parser requires exactly zero six-vote and 480 seven-vote examples, plus all 48 interval panels and the derivative check.

### Mixed ties and bind17

[Bind17](evidence-bind17.tsv) records 154 completed shell runs, two active and 43 queued. The [stage ledger](stages-bind17.tsv) shows 45 pending for sufficiency, including 34 for the copier reduction and two for the large-ratio argument. These counts overlap. [Suite 20](standalone-stand20.tsv) brings the total to 130 independent checker digests. The preceding [bind16 checkpoint](after_bind16.md) remains unchanged.

* [Fixed-incumbent reduction](strict_incumbent.md) distinguishes obtaining a maximum value from recovering every maximizer. In [three exact mixed ties](mixed_roots.md), one optimum uses a copier and the other is fully informative. All 5,038 outsiders lose strictly at each irrational root. [Two qualifications](repair_incumbent.py) clarify this distinction in EIGHT_ORDERS and v3quarter. Rebuilding all ten amendments from the original archive reproduced the control driver's 18 outputs.
* [Plain selector](plain_selector.md) uses exact scores and sound pruning from any nonempty seed. The claim that the shipped seed lists suffice has its own [upstream obligations](selector_fallback.md). [Position ancestry](position_chain.md) separates the opening threshold from the downstream score and tie conclusions.
* [Earlier exclusions](earlier_edges.md) matched 21 interval charts. For [weak insertion](weak_insertion.md), [local thresholds](weak_local.md) and [uniform limits](weak_uniform.md), a [second separation engine](split_boundary.md) certified 5,327,496 leaves at depth at most 44. This addresses one dependency. The limiting zero-opener argument still requires five_last.
* Fresh transcripts for t4weak, q1down, u7yx:high, t4zc and q1four contain 50 nonempty panels. Two further q1down roots are excluded before counting by the opening comparison for a fully informative incumbent. The shell ledger distinguishes visits from the number of reported panels. Drivers printing only accepted boxes contribute those counts in the visits column.

### Large ratios and bind18

**The large-ratio replay is complete.** For $C=a_7/a_6\ge13/8$, the [assembly](ratio_assembly.md) gives 3456210, 2456310, 2356410, 3456120. For $C\ge2$ remove 2356410. The [independent cross-check](ratio_closure.py) traced 48 stages to 41 shell and six Python drivers, reconciled 247 markers to their frozen source and log digests and recovered both families. This conclusion depends on the interval certificates. The [two final exchanges](close_b.md) passed 18 charts, including 31,100,322 cells for the tied lower bound.

[Bind18](evidence-bind18.tsv) records 157 completed shell runs, two active and 40 queued. The [dependency ledger](stages-bind18.tsv) still shows 42 pending for sufficiency and all ties, 32 of those for copier transfer. [Suite 21](standalone-stand21.tsv) brings the total to 139 distinct checker names. The [bind17 archive](../../ado-n7-audit-in-progress-bind17.zip) had SHA-256 `302d59cea717daa412828846c0329f64b6aff45612fdf2a684a9a190ca0d1846`.

* [Strongest fourth](seven_open4.md) reconciled both products with 91,733,438 visits. Chart 96 reuses a label with a larger suffix domain. A singleton cell on the equal-ability diagonal could use a different derivative. The strict domain and actual nondegenerate cells avoid this issue. [One weak voter](q1_roots.md) checks two empty roots and the ordered polynomial.
* [Zero opener](zero_opener.md) verifies why a strict limiting comparison follows from closed-face coverage. [Both square-root bounds](slope_bounds.md) now have hand proofs. The [remaining six-voter tests](six_receipts.md), [third](six_third_products.md) and [fourth](six_four_products.md) still need fresh traversals. Two corrected optional readers now expect the diagnostic lines. Parser tests with constructed rows supply no interval evidence.

### Copier dependencies and bind19

[Bind19](evidence-bind19.tsv) contains 181 completed shell invocations, two active and 16 queued. All 18 pending invocations feed [copier transfer](copier_transfer.md). The [stage table](stages-bind19.tsv) assigns 219 primary drivers and 127 auxiliary checks across 199 stages. The two counts of 199 refer to different sets.

* [Inherited order](inherited_order.md) resolves apparent cross-citations at subclaim level. [Ratio seams](ratio_seams.md) and [sharp regions](sharp_regions.md) separate sufficient reductions from necessity. [Four orders are necessary](cutoff_exact.md) for each ratio within $10^{-10}$ of $3/2$. The sharp transition is unresolved.
* [Compilation inventory](cpp_scope.md) identifies 365 C++ inputs. [The six empty roots](acb_domain.md) exposed a too-strict audit parser. The alternate traversal checked 39,928 discards, sharing the [pointwise solver](acb_point_review.md). [Fourth position](fourth_peer.md) includes a separate rounded comparison.
* [Suite 22](standalone-stand22.tsv) and [suite 24](standalone-stand24.tsv) bring the total to 148 distinct checker names. A recording error interrupted suite 23. Only its replacement counts. Two late diagnostics required the dedicated Python reader in [record reconciliation](reconcile.py).
* The [archive check](checkpoint.py) now includes the root gate's NumPy helper, regenerates the deferred and dependency tables, reclassifies raw receipts and compares a fresh binding byte for byte. It checks 1,433 baseline inputs under n7, ten revisions and 103 auxiliary dependency declarations. An unfinished directory is omitted and may read back as queued. No finished status may change.
* Eight historical launcher or reader digests lack matching harness sources in the archive. The job records preserve their hashes. Current readers recheck the originating driver, raw evidence and counts. Earlier standalone receipts bind top-level checkers and logs. Suite 24 also binds arguments and the imported helper. These records cannot reconstruct every historical audit environment.

### Six-voter checks and bind20

[Bind20](evidence-bind20.tsv) records 189 of 199 shell invocations complete, two active and eight queued. [Stage ledger](stages-bind20.tsv) has 205 stages. [Copier closure](copier_closure.md) reconciles 77 of 87 primary drivers. The 22 additional shell invocations already complete beyond the large-ratio subproof report 167 products with 1,118,278,574 reported or reconstructed visits.

* [Hereditary deletion](copier_peer.md) checks repeated copying and all 42 placement patterns. [Tail review](six_tail_peer.md) gives an exact witness against an unrestricted use of a five-vote helper. Existing calls either meet the needed condition or deduct the missed gain.
* [Opening test](front_peer.md) checks the corrected reversal factor and 215,335,254 visited nodes. A stress box outside the [second-voter traversal](sec_order_paths.md) overflowed a 64-bit product. Repeating that entire traversal with widened multiplication gave 47,132,353 nodes, depth 34, no overflow. [Mesh bounds](secant_mesh.md) exclude the offending box. Three other drivers still need depth confirmation.
* [Additional evidence](six_review.tsv) binds nine invocation records, 31 markers, arguments and local dependencies. Clean extraction replays eight short checks. Use the all option for the full widened traversal. The preserved failed stress test and diagnostic are secpaths01.out and secdebug01.out in the audit work directory.

### Regional results and bind21

[Bind21](evidence-bind21.tsv) records 191 of 199 shell invocations complete. Two are running and six queued. All eight remaining jobs enter [copier transfer](copier_closure.md), with 79 of its 87 primary drivers reconciled. The [210-stage ledger](stages-bind21.tsv) now separates the lower-limit construction and the fourth-ability variation from global sufficiency.

* [Boundary](third_boundary.md) establishes the one-sided construction for $1<C<C_0$. [Varying one ability](vary_fourth.md) gives a continuous transition. At $C=6/5$ an [exact isolation](fourth_tie.md) proves a twelve-way tie in an interval of width $10^{-21}$. The only uniqueness claim concerns that interval.
* [Regional checks](region_peer.md) cover 336 copier placements and regenerate the scale-reversal table in an empty extraction. Restricted universal tie claims still depend on the outstanding interval replays.
* [Additional evidence](regional_review.md) includes a corrected reader for the Bash driver and both intermediate-tail counters. The original result of the failed reader is sixthirdall11.out. The corrected reader matches all 24 traversals. The [eleventh source change](repair_overview.py) removes an obsolete sentence in the overview. The unsuccessful first attempt at the symbolic root calculation was stopped after the equivalent rational-function computation passed.
* Two depth confirmations remain for [arithmetic safety](secant_mesh.md). Only use the partial options during the audit. Require both the mesh and copier closure checks without those options at final verification.

### Bind22

The [independent dependency check](proof_scope.md) accounts for 213 acyclic stages. [Evidence](evidence-bind22.tsv) covers 196 of 199 shell runs. The remaining jobs are six_thirdx/run, six_zc/run and six_xd/run. Only six_thirdx still needs the recorded depth check. See the [stage ledger](stages-bind22.tsv) for affected claims.

* [Compiler review](compile_review.md) resolves all 75 diagnostics. The twelfth revision rejects oversized optional chart numbers before narrowing. All 14 default and individual results matched the original charts.
* [AV and BH](bh_table.md) reconcile all twenty earlier rows. [Selector prerequisites](proof_scope.md) now include the strict exclusion and rounding lemmas where used.
* [Fresh dispatch](repeat.py) accepts a typed job list. It recreates clean extractions from the source archives in each record. Use a new destination. The 351 routes comprise 346 original jobs and five controls. Full replication with `--all` requires a complete snapshot. Supplementary repairs and the new parser are separate.

~~~sh
.venv/bin/python3 -B n7/audit/proof_scope.py bind22 --partial
.venv/bin/python3 -B n7/audit/late_review.py retrospect02
.venv/bin/python3 -B n7/audit/dispatch_history.py
.venv/bin/python3 -B n7/audit/repeat.py bind22 --dest local01 --tasks sh/midcopy7/run py/positions/check
.venv/bin/python3 -B n7/audit/compile_review.py localwarnings
.venv/bin/python3 -B n7/audit/compile_checks.py localwarnings
.venv/bin/python3 -B n7/audit/compiler_evidence.py --replay all
~~~

## Reproduction

For a fresh extraction, use the checks in AUDIT-STATUS.md first. The release includes the original logs. The following commands validate the corrections, check final scope and launch a new full replay of all 351 accepted routes under a unique directory. The last command can take many hours. It compares complete ordered marker sequences. The parser correction receives its own clean traversal. The individual historical batch commands below require an empty output location.

~~~sh
python3 -B n7/audit/revisions.py
python3 -B n7/audit/last_review.py bind23
python3 -B n7/audit/proof_scope.py bind23
python3 -B n7/audit/repair_joint.py
python3 -B n7/audit/repeat.py bind23 --dest independent01 --all
~~~

Run from the project root. Use a new batch name for each fresh run. If the saved baseline is elsewhere, pass `--archive PATH` to the replay and ledger commands.

```sh
python3 scripts/verify.py
.venv/bin/python3 -B n7/core/verify.py
.venv/bin/python3 -B n7/audit/likelihood.py
.venv/bin/python3 -B n7/audit/position_identities.py
.venv/bin/python3 -B n7/audit/weak_ranks.py
.venv/bin/python3 -B n7/audit/scope.py
.venv/bin/python3 -B n7/audit/source_graph.py
.venv/bin/python3 -B n7/audit/obligations.py
.venv/bin/python3 -B n7/audit/standalone.py --batch stand01
.venv/bin/python3 -B n7/audit/replay.py --batch high01 --workers 3
.venv/bin/python3 -B n7/audit/earlier.py --batch sym01 symbolic
.venv/bin/python3 -B n7/audit/earlier.py --batch pos01 position
.venv/bin/python3 -B n7/audit/earlier.py --batch open01 opening
.venv/bin/python3 -B n7/audit/replay.py --batch high02 --workers 1 q0down/run
.venv/bin/python3 -B n7/audit/earlier.py --batch sup01 supplement
.venv/bin/python3 -B n7/audit/earlier.py --batch red01 reductions
.venv/bin/python3 -B n7/audit/earlier.py --batch audit01 audit
.venv/bin/python3 -B n7/audit/earlier.py --batch highdiag01 diagnostics
.venv/bin/python3 -B n7/audit/high_replays.py
.venv/bin/python3 -B n7/audit/high_suffix.py --batch terminal01
.venv/bin/python3 -B n7/audit/standalone.py --batch stand02 --supplement
.venv/bin/python3 -B n7/audit/repair_ratio.py --batch repair01
.venv/bin/python3 -B n7/audit/repair_half.py --batch repair03
.venv/bin/python3 -B n7/audit/sweep.py --batch full01 --workers 2 all
.venv/bin/python3 -B n7/audit/sweep.py --batch pyselect01 python \
    regimes/cluster regimes/cluster_audit critical/slopes critical/interval \
    core/pair_check positions/counts six_positions/threshold six_positions/copiers \
    six_second/tail four_close/witnesses positions/three_weak core/regional_audit core/check_selection
.venv/bin/python3 -B n7/audit/sweep.py --batch pydep01 python \
    opening/check suffix/verify regimes/identities late/early_check late/split between/check \
    lower_open/check descending/check sixstrong/split sixlead/all agreeseven/check \
    splitseven/check firstseven/check thirdlast/check midseven/check cmove/check ordered/check
.venv/bin/python3 -B n7/audit/first_seven.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/q3_split.py
.venv/bin/python3 -B n7/audit/probe_recheck.py --batch pydep02
.venv/bin/python3 -B n7/audit/standalone.py --batch stand03 --earlier
.venv/bin/python3 -B n7/audit/adjacent_seven.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/copy_middle.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/standalone.py --batch stand04 --ratios
.venv/bin/python3 -B n7/audit/standalone.py --batch stand05 --exclusions
.venv/bin/python3 -B n7/audit/standalone.py --batch stand06 --branches
.venv/bin/python3 -B n7/audit/standalone.py --batch stand07 --ties
.venv/bin/python3 -B n7/audit/standalone.py --batch stand08 --bounds
.venv/bin/python3 -B n7/audit/standalone.py --batch stand09 --ranks
.venv/bin/python3 -B n7/audit/standalone.py --batch stand10 --two
.venv/bin/python3 -B n7/audit/standalone.py --batch stand11 --one-three
.venv/bin/python3 -B n7/audit/standalone.py --batch stand12 --six
.venv/bin/python3 -B n7/audit/standalone.py --batch stand13 --witness-tests
.venv/bin/python3 -B n7/audit/standalone.py --batch stand14 --four-recheck
.venv/bin/python3 -B n7/audit/standalone.py --batch stand15 --earlier-ranks
.venv/bin/python3 -B n7/audit/standalone.py --batch stand16 --threshold-inputs
.venv/bin/python3 -B n7/audit/standalone.py --batch stand17 --ratio-branches
.venv/bin/python3 -B n7/audit/standalone.py --batch stand18 --ratio-assembly
.venv/bin/python3 -B n7/audit/standalone.py --batch stand19 --selector-frontier
.venv/bin/python3 -B n7/audit/standalone.py --batch stand20 --strict-ties
.venv/bin/python3 -B n7/audit/standalone.py --batch stand21 --opening-audit
.venv/bin/python3 -B n7/audit/standalone.py --batch stand22 --audit-bridges
.venv/bin/python3 -B n7/audit/standalone.py --batch stand24 --peer-reviews
.venv/bin/python3 -B n7/audit/acb_domain.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/five_positions.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/weak_fourth.py tmp/n7/independent_audit u7yx:high u7yx:both
.venv/bin/python3 -B n7/audit/zero_opener.py tmp/n7/independent_audit full01
.venv/bin/python3 -B n7/audit/six_ranks.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/v3_bounds.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/six_review.py --replay all
.venv/bin/python3 -B n7/audit/regional_review.py --replay all
.venv/bin/python3 -B n7/audit/secant_mesh.py --partial
.venv/bin/python3 -B n7/audit/close_b.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/seven_open4.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/repair_incumbent.py --fresh
.venv/bin/python3 -B n7/audit/q1_fifth.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/ratio_d.py tmp/n7/independent_audit first_d_close second_d_close
.venv/bin/python3 -B n7/audit/weak_fourth.py tmp/n7/independent_audit u7xy:high u3weak:high
.venv/bin/python3 -B n7/audit/q2_last.py tmp/n7/independent_audit
.venv/bin/python3 -B n7/audit/older_late.py
.venv/bin/python3 -B n7/ranks/check.py
.venv/bin/python3 -B n7/audit/q4_suffix.py tmp/n7/independent_audit q4credit/tie q4credit/joint
.venv/bin/python3 -B n7/audit/ratio_witnesses.py
.venv/bin/python3 -B n7/audit/python_products.py
.venv/bin/python3 -B n7/audit/third_pair.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/q4_middle.py --replay tmp/n7/independent_audit/full01
.venv/bin/python3 -B n7/audit/q4_suffix.py tmp/n7/independent_audit t4leader/run q4suffix/obstruction q4suffix/run
.venv/bin/python3 -B n7/audit/q4_weakthird.py tmp/n7/independent_audit q4opener t4y q4y
.venv/bin/python3 -B n7/audit/deferred.py
.venv/bin/python3 -B n7/audit/rest_python.py --batch pyextra01
.venv/bin/python3 -B n7/audit/python_scope.py --batch pyaux01
.venv/bin/python3 -B n7/audit/repair_position.py --batch repair04
.venv/bin/python3 -B n7/audit/receipts.py
.venv/bin/python3 -B n7/audit/refresh.py
.venv/bin/python3 -B n7/audit/bind.py --snapshot current
.venv/bin/python3 -B n7/audit/reconcile.py current
.venv/bin/python3 -B n7/audit/stage_status.py current
.venv/bin/python3 -B n7/audit/ratio_closure.py current
.venv/bin/python3 -B n7/audit/copier_closure.py current --partial
```

Each job gets a fresh extraction, isolated temporary files, an execution log and a result record under `tmp/n7/independent_audit/<batch>/`. The batch manifest records source and checker digests. Preserve prior results when correcting a checker. If a proof input changes, version the snapshot and rerun dependent proofs.

The unfiltered sweep records `EXECUTED` after a clean exit with success markers and no detected errors. A log digest protects the captured evidence. Each such result needs independent verification of the expected panel identities and counts before any coverage claim.

## Historical obligations at bind22

The main ledger keeps the original high01, pydep01 and pyextra01 failures. A RECHECKED row requires a successful replacement. The revision, independent-suite and terminal records are separate from this ledger. Only full01 still has pending jobs. The original pyextra01 batch exited with failure because of the position diagnostic. The replacement is in repair04. Verify the source and coverage of every result, including dependencies in the older ratio and six-voter arguments. Archive the final proof, independent checks and logs only after resolving all residual issues.

`PANELS` records a fresh match against [expected outputs](legacy_panels.py), independently of batch success. In the default seven_fourinc grid, exactly the 24 roots with $i<4,j<2$ cannot attain $8/13$, since every upper endpoint is at most half. The high extension with argument 96 is separate. A product match does not verify a comparator or its error analysis.

Reconcile the three remaining six-voter transcripts. Require the copier, scope and secant checks without partial options. Rerun affected checks after any correction. Validate a fresh extraction before release.
