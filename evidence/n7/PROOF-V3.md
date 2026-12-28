# Eight orders suffice for seven voters

**Version 3.** The [strict four-observation comparison](four_rotation/README.md) and the [symbolic ADO/DADO theorem](../symbolic/README.md) supply the five-voter inputs. The proof of strictness is in [Section 4.2](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.0/main.pdf) and in [a separate note](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.0/seven-transfer.pdf). The numerical records and interval certificates are unchanged.

The historical [proof outline](EIGHT_ORDERS.md) and [overview](README.md) remain byte-for-byte identical to the files recorded in the [revision inventory](audit/revisions.tsv). References in that audit to the former five-voter derivation describe the earlier proof. The [archived version 2 evidence](https://github.com/Duke1968/sequential-juries/tree/v2.0.0/evidence) reproduces those historical references.

### Five-voter inputs used in version 3

1. The [quota gap](pair/gap.md), [one weak voter](single/README.md) and [opening with a weak voter](weak_search/insertion.md) use only the maximum of ADO and DADO for quota three.
2. The four-observation proof needs strict improvement even for a tied maximizer. It uses the lower bounds in Appendices F, G and H. A new final voter with sufficiently small ability always copies. Dropping the unused fifth-vote cost yields strictness in G. The improving permutation may depend on the profile.
3. The only possible maximizing prefixes for four informative voters are 3456, 3465, 3564 and 4563. Appending a stronger fourth voter gives the three-observation second-moment result as well. For the split bound used elsewhere see the final estimate in [the note](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.0/seven-transfer.pdf).

Run the symbolic replay and [the transfer checks](four_rotation/check_transfer.py) before using the seven-voter reductions. Exact point tests are diagnostics. The proof is in Section 4.2.

### Seven-voter reductions

**Theorem.** Let $0<a_1<\cdots<a_7=M<1$. Two states have equal prior probability. Conditional on the state, signals are independent with densities $(1\pm a_i s)/2$ on $[-1,1]$. Each vote publicly names the posterior favorite given all previous votes and the voter's own signal. The order is fixed before any vote. Digit $j$ means voter $j+1$. For the probability $\rho$ of a correct majority,
$$
 \max_{\pi\in S_7}\rho(\pi;a)=\max_{\pi\in\mathcal C}\rho(\pi;a),\qquad
 \mathcal C=\{3456210,2456310,2356410,3456120,
 3465210,3564210,4563210,3465120\}.
$$
The fixed family is minimal. Each member wins uniquely somewhere. Other orders may tie.

This is a computer-assisted proof. Its global steps are rank reductions and exact identities. The local inequality proofs use finite subdivision with outward integer intervals, including closed threshold faces. No random sample, search tolerance, floating-point optimizer or generic-position assumption enters the proof.

## Reduction to fully informative orders

Measure abilities and posterior bias in units of $M$. Set $t=M^2$. With incoming signed bias $v$ and ability $b$, $|v|<b$, the probability of voting for the positive state and the resulting positive bias are
$$
 P_t(v,b)=\frac{(b+v)(2+tv(b-v))}{4b},\qquad
 K_t(v,b)=\frac{b+v}{2+tv(b-v)}.
$$
Negating $v$ gives the corresponding negative vote formulas. For $|v|\ge b$ the voter copies the favorite, unchanged posterior, including equality up to a null signal. After a live vote the expected increase in the normalized absolute bias is $(b-|v|)_+^2/(2b)$. Consequently $4(\rho-1/2)/M$ is the sum of expected gains $(b-|v|)_+^2/b$ over live votes. Stop at four votes for one state. That state is the posterior favorite after its deciding vote. See the [gain identities](core/order.md).

A voter is informative if some positive-probability live history lets both votes occur. An optimum with an uninformative voter is covered by the [six-list extension](six_positions/seven.md). Deferring a copier cannot lose an existing gain. The best stopped score on the six strongest, with quota four and posterior choice at exhaustion, then equals the seven-voter optimum. Appending rank 0 to a winning six-list gives a member of
$$
 \{3456210,2456310,2356410,3465210,3564210,4563210\}\subset\mathcal C .
$$
For the position bounds used inside the six-list proof at $6a_6\le5M$ use the earlier exclusions of [first and second](early_lower/sixths.md), [fifth](late_lower/fifth.md) and [sixth and seventh](late_lower/README.md). This avoids dependence on the later full position theorem.

For tie recovery, fix an arbitrary maximizing word. If it contains a copier, the [six-list extension](six_positions/seven.md) represents its informative subsequence and the [slot test](six_all/slots.md) recovers its placements. Otherwise apply the following comparisons to this fully informative word, even if another maximizer contains a copier. The [position theorem](positions/README.md) puts rank 6 third or fourth, necessarily fourth for $2M\ge3a_6$. By [last-pair sorting](suffix/README.md), use a decreasing final pair. In fact, if a smaller sixth voter were informative before a stronger seventh, some live history would have absolute bias below the smaller ability. The strict last-pair inequality applies there. The sorting choice is made before observing any votes.

Write $q=\#\{i:2a_i\le M\}$. For $q\ge2$ apply the [previous sufficiency proof](v3quarter/README.md), including its [two-weak case](positions/two_weak.md). For $q=2$ the six ending in $10$ suffice. In particular when $8M\ge13a_6$, the [four-order reduction](four_close/README.md) and [late high exclusion](q2late/README.md) together remove the extra $3456120$ in the fully informative case. The cases $q=3,4,\ge5$ use respectively the [three-weak](v3quarter/README.md#proof), [four-weak](four_weak/README.md) and [five-or-more](half_four/README.md) arguments. All equality cases at half belong to the weak side.

## Zero or one weak voter

With one weak voter the [opening proof](positions/one_weak.md) puts rank 0 last and forces an increasing opening pair. With none, the first pair increases by the [third-position](q0down/README.md) and [fourth-position](q0open/README.md) comparisons. The following disjoint counts use the first applicable row. Links give the inequalities, arithmetic and replay commands.

### Strongest fourth

Write $(x,y,z,1,c,d,e)$. The [terminal theorem](positions/final_three.md) gives $e<\min(c,d)$. All voters except possibly $e$ exceed half. There are 120 words at $q=0$ and 60 at $q=1$ with $x<y$.

| Exclude if | $q=0$ | $q=1$ | Strict comparison |
|---|---:|---:|---|
| $y>z$ | 80 | 40 | Third [copies on agreement](midcopy7/README.md) or is [active](midactive7/README.md) |
| $c<d$ | 20 | 10 | [Exchange fifth and sixth](secondhigh7/README.md) |
| $z<d$ | 4 | 1 | [Promote sixth](pushsix7/README.md) |
| $x<e$ | 7 | 0 | [First and last](firstlast7/README.md) |
| $z<c$ | 3 | 3 | [High fifth](pushfive7/README.md) |
| $x<d$ | 3 | 3 | [First and sixth](firstlast7/six.md) |
| Remaining | 3 | 3 | $3456210,2456310,2356410$ |

Indeed $e<d<\min(x,c)$, $x<y<z$ and $c<z$. Thus $e,d,z$ have ranks $0,1,5$ respectively. Choose two of ranks 2,3,4 as the increasing opening pair.

### Strongest third

Write $(x,y,1,w,c,d,e)$. At $q=0$ the increasing pair and $d>e$ leave 180 words. Remove 60 with $c<e$ by the [fifth-slot exclusion](q0fifth/README.md), 30 with $w<e$ by the [fourth-slot exclusion](q0fourth/README.md), and 30 with $x<e$ by the [first-slot exclusion](q0first/README.md). Therefore $e$ has rank 0. Both cases now have the same 60 words. All except possibly $e$ exceed half.

| Exclude if | Words per case | Strict comparison |
|---|---:|---|
| $w<d,\ c<d$ | 20 | [Sort fifth and sixth](secondhigh7/third.md) |
| $w<c,\ d<c$ | 20 | [Larger fifth](thirdlate7/README.md) |
| $x<\min(c,d)$ | 8 | [Lower fourth and higher fourth with $c<d$](q0sixth/README.md), [higher fourth with $c>d$](thirdmiddle7/README.md) |
| $c<x<d$ | 3 | [Promote sixth or change suffix](secondhigh7/first6.md) |
| $d<x<c$ | 3 | [Intermediate fifth](thirdmiddle7/README.md) |
| $c<d,\ w<y$ | 2 | [Reversed ending](thirdreverse7/README.md) |
| Remaining | 4 | $3465210,3564210,4563210,3465120$ |

After the first two exclusions $w>\max(c,d)$. After the next three also $x>\max(c,d)$, so $c,d$ have ranks 1,2 in some order. Only $w>y$ can support $c<d$, giving the last exceptional ending. This proves sufficiency by exhaustion. Notice that a local rival may lie outside the eight. Strict improvement alone rules out global optimality of the incumbent.

## Optimality, minimality and verification

For $q=0,1$ the same seven words suffice, omitting only $3456120$ from the eight. For $q=2$ one may omit $3465120$ as well. For $q=3$ the [eight strict witnesses](v3quarter/README.md#minimality) are all in the interior. The [independent likelihood check](positions/q3sharp.py) verifies all 40,320 comparisons at those witnesses. Consequently every universal collection of fixed orders contains all eight.

For $2M\ge3a_6$, retain only strongest-fourth representatives. The [short selector](v3quarter/choose.py) returns one exact maximizer for rational inputs. The [full selector](core/select_order.py) uses [copier placement](six_all/slots.md) for the other ties. The existence theorem does not require tie enumeration.

* Run `sh n7/check_eight.sh audit` at the project root for the [disjoint rank count](positions/last_high.py), exact witness tests and comparisons to full scans. This verifies finite claims and samples, not the real-domain inequalities.
* Run `sh n7/check_eight.sh coverage` for the additional high-ability certificates. It compiles C++17 with signed overflow trapping. The earlier position, copying, [one-weak](positions/one_weak.md) and [$q\ge2$](v3quarter/README.md) certificates are separate dependencies. Their proofs and replay commands are linked above. A full independent rebuild must include them.
* For each new box proof the initial products cover the specified region. Splits are closed on both sides. Bounds use outward arithmetic. The accepting permutation is fixed within each test. Whenever a derivative is used on a threshold-crossing box, the score is continuous and the enclosure contains the one-sided derivatives on its smooth pieces. A zero-probability branch contributes zero. A strict bound multiplied by a positive ability gap may vanish at equal abilities, which are excluded. The interval drivers stop with failure on an unresolved terminal box.
