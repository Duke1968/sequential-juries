# Verification record for the four-order result

The [proof](README.md) uses the [ten-opening reduction](../positions/openings.md), the [sharp uniform tie theorem](../weakfive/joint.md), and the [three-order theorem](../three/README.md) above two. It adds the following computer-assisted comparisons.

| Comparison | Coverage |
|---|---|
| [Small second voter](../small_open/second.md) | 3,891 boxes |
| [Two possible suffixes](../suffix_ordered/README.md) | 155,881 trailer and 40,479,338 tied boxes |
| [First and sixth, descending suffix](../first_d_below/README.md) | 7,804 curvature and 4,902,703 exchange boxes |
| [Second and sixth](../second_d_below/README.md) | 1,655,567 boxes |
| [First and sixth, middle voter fifth](../first_b_below/README.md) | 5,806,072 boxes for $x<b$, separate traversal below for $b\le x$ |
| [Suffix with $b/c\le.85$](../low_b_below/README.md) | 74,076 opening boxes and 6,538 comparison boxes |

The proof programs use rational arithmetic or integer enclosures. The [low-ratio calculation](../low_b_below/tied.cpp) uses a floating square-root estimate followed by a one-sided integer check. Only the verified inequality enters the proof. The reviews were internal.

## Long traversal

The packaged [high-ratio verifier](../first_b_below/high.cpp) starts at the root. Reproduce with `sh n7/first_b_below/run.sh` after verifying curvature via `sh n7/first_d_below/run.sh`. Both belong to the [full suite](../run.sh).

The development run with the tangent bound finished in two parts. A visit limit interrupted depth-first traversal at visit 150,000,003 and depth 30. The reported box, in $(X,y,\beta,c,t,C)$ order, was
$$
 [.98594,.99062]\times[.98517,.99259]\times[.9625,.96719]
 \times[.95923,.96293]\times[.035714,.038265]\times[1.75,1.7578].
$$
Only one depth-30 node matched these rounded endpoints within $.00006$ per endpoint. Its path, with zero for a left child and one for a right child, was `010110011010001111001100000011`. An independent integer reconstruction confirmed that path. The first run closed 14 earlier sibling subtrees. The second reprocessed the interrupted node and closed all 16 later sibling subtrees, accepting another 5,626,510 boxes. No box was accepted on the basis of rounded coordinates. The packaged verifier differs from the initial run only by a higher visit limit. It skips no subtree.

## Independent examples

* [Witnesses](../second_d_below/witnesses.md) give four strict optima at the same ratio. The [additional witness](lower.py) checks a smaller winning margin above $15/8$.
* [Selector comparisons](check.py) and [ten-prefix comparisons](../positions/openings.py) use complete 5,040-order scans with exact likelihood refinement on 53 and 72 profiles respectively. The [quadratic checks](knots.py) verify a profile attaining 36 distinct thresholds.
* The 18 affected Python checks ran separately from the interval programs. The release checks compared the staged selector, diagnostics and regenerated tables with the packaged files. Domain coverage comes from the proved inequalities.
