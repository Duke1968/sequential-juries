# Three orders suffice when the strongest voter is at least twice as able as the next

**Theorem.** Let $0<a_1<\cdots<a_7<1$ with $a_7\ge2a_6$. Use equal priors, conditionally independent signals of densities $(1\pm a_i s)/2$ on $[-1,1]$, honest voting after observing all preceding votes and a fixed order. Write $\rho$ for the probability that a majority chooses the correct state. Digit $i$ denotes ability $a_{i+1}$. Then
$$
 \boxed{\max_{\pi\in S_7}\rho(\pi)=
 \max\{\rho(3456210),\rho(2456310),\rho(3456120)\}.}
$$
Every optimum begins $3456$ or $2456$. Each displayed order uniquely wins somewhere in this domain. Thus this is the unique smallest universal family of fixed orders for the maximum. The equality rule below also gives every maximizing permutation outside the family.

The proof uses finite integer interval certificates. The [three-score implementation](../core/select_order.py) uses only rational arithmetic for rational inputs. All inequalities and the mathematical selection rule apply to real abilities as well.

## 1. Scoring rule

The public bias is the difference of the posterior state probabilities. For its magnitude $v$ and the next physical ability $w$, copy the favorite when $v\ge w$, including equality. Otherwise the possibilities of confirmation and dissent have probabilities and resulting magnitudes
$$
 P(u,w)=\frac{(w+u)[2+u(w-u)]}{4w},\qquad K(u,w)=\frac{w+u}{2+u(w-u)},\qquad u=v,-v .
$$
At zero choose either reference direction. The ballot becomes the new public favorite. Stop upon reaching four votes. To $1/2$ add, at each live history, its reach probability times $(w-v)_+^2/(4w)$. This gives $\rho$ by the [posterior gain identity](../opening/README.md). Select any of the three orders with maximum score.

## 2. The first four voters

Put $p=a_6$, $C=a_7/p$ and use units of $p$ in the comparisons. The [ordered opening theorem](../ordered/README.md) requires every optimum to have prefix $x,y,1,C$, with $x<y$. For the remaining abilities $a<b<c$, the [two-suffix theorem](../thirdlast/README.md) supplies a maximizing completion of that same prefix in $\{cba,bca\}$. Thus excluding both completions excludes the prefix even at ties.

For $C\ge2.46$ the [large-ratio opening theorem](../lower_open/README.md) already forces $3456$. Likewise if $a_5/p\le12/17$, the [analytical wedge](../weakfive/wedge.md) forces $3456$. Otherwise $2\le C<2.46$ and the [small-pair comparison](../smallpair/README.md) gives $y>12/17$. In this region:

* If $y<c$, the [second–sixth comparison](../second_d/README.md) excludes $bca$. For $cba$, if $x<b$ the [first–sixth exchange](../first_d/README.md) improves strictly. If $b<x$ the [second–fifth exchange](../second_c/README.md) improves strictly. Hence $y>c$ is necessary, forcing $y=a_5/p$.
* Now if $x<b$, the [descending-suffix exchange](../first_d/README.md) excludes $cba$ and the [other first–sixth exchange](../first_b/README.md) excludes $bca$. Hence $x>b$. Either $x>c$ or $b<x<c$, giving exactly the prefixes $3456$ and $2456$.

All improving orders here are fixed before any votes. The comparisons allow deterministic positions as well as fully informative orders.

## 3. Removing the fourth candidate

Only the prefix $2456$ needs further analysis. Its suffix options are $cba=310$ and $bca=130$, with $a<b<x<c<y$. In physical units, write
$$
 r=K(-K(K(-a_3/2,a_5),a_6),a_7).
$$
This is the least magnitude at a live 2–2 history. Indeed after an opening split, confirmation by voter three gives the greater magnitude, then dissent by the strongest reverses that comparison. After an opening agreement a tie requires confirmation by the strongest, leaving magnitude at least $a_7/2\ge r$. See the [history comparison](../thirdlast/README.md).

If $pb\le r$, $cba$ weakly dominates $bca$ by [conditional suffix dominance](../suffix/README.md). Otherwise:
* At $b/c\le17/20$, the [weighted history comparison](../low_b/README.md) gives $2456310$ strictly above $2456130$.
* At $b/c\ge17/20$, the [high-ratio exchange](../first_b/high.md) gives $3456120$ strictly above $2456130$.

The two arguments meet at equality. They apply in the remaining region $2\le C<2.46$. Outside it this prefix was already excluded. Thus $2456130$ never needs scoring and can tie for first only with $2456310$ and $pb\le r$.

## 4. All ties from the three scores

Keep every maximizing order among the three, and process each of their prefixes separately. In this section $a<b<c$ denote **physical** remaining abilities. For $3456$ retain the corresponding winning suffixes from the two scored. For $2456$ retain $cba$ and apply the first row below to decide whether to add $bca$. For either prefix apply the second row if $cba$ was retained. The conditions must hold at every live history after vote four with magnitude $u<c$. Histories with $u\ge c$ require no test.

| Add suffix | At 3–1 | At 2–2, with $v=K(-u,c)$ |
|---|---|---|
| $bca$ at $2456$ | Favorite trails and $u\ge b$ | $u\ge b$ and $v\ge b$ |
| $acb$ at either prefix | Favorite trails and $u\ge a$ | $u\ge a$, $K(u,c)\ge b$, and either $v\ge b$ or $K(-v,b)\ge a$ |

Finally, for each retained $fgh$ with $g>h$, add $fhg$ exactly when no live history after $f$ has signed bias toward the trailer in $(-g,h)$.

For the first row, §3 requires $b$ to copy at every tie. At 3–1 the adjacent swap is strict precisely for signed bias toward the trailer in $(-c,b)$. At 2–2 with $b\le u<c$, the [copying equality](../suffix/README.md#the-tied-case) requires $K(u,c)\ge b$ (automatic) and $v\ge b$ since the final ability $a$ is strictly below $b$. These are necessary and sufficient since each conditional difference is nonnegative. The second row and final reversals are the [general equality tests](../ordered/README.md#exact-tie-recovery-without-additional-scores). They exhaust all six suffixes on each retained prefix.

## 5. Minimality and reproducibility

The [exact audit](check.py) checks strict global optimality at the following profiles against all 5,040 permutations.

| Unique maximizing order | Strictly increasing abilities |
|---|---|
| $3456210$ | $(100,768,769,895,896,1000,2000)/100000$ |
| $2456310$ | $(742,747,827,897,986,1000,2000)/10000$ |
| $3456120$ | $(9800,9996,9997,9998,9999,10000,23000)/23923$ |

Each witness forces membership in any universal family for this domain. The global upper bound of three follows from §§2–3, independently of these computations. Run [the project suite](../run.sh) to reproduce all proof certificates and separate diagnostics. For $7/4\le a_7/a_6<2$ the [four-order theorem](../four/README.md) adds $2356410$.

## 6. A symbolic rule as the weakest ability varies

Fix the six strongest abilities and let $0<w=a_1<a_2$. Each representative $o$ puts $w$ last. Let $L_o$ be accuracy through vote six, using the public favorite at a tie. List the positive-mass 3–3 histories with bias magnitude $u_h<a_2$ and probability $m_h$, combining reflected histories. Then
$$
 4w\rho_o(w)=4w L_o+\sum_h m_h(w-u_h)_+^2.
$$
All coefficients and thresholds are independent of $w$. This is the gain identity at the final vote. Each list has at most six entries. Indeed the strongest voter's confirmation precludes further information. After an opening agreement and dissent by the strongest, each of the two third ballots permits at most one path to a tie through vote six. After a split the two possible third ballots give at most two such paths each.

Consequently at most **18 interior copying thresholds** partition the domain into at most 19 intervals. On each, compare three quadratics. Their pairwise differences have at most two roots each unless identically zero, in which case the corresponding tie persists throughout that piece. Evaluate the same inequalities at the endpoints, using §4 for all other ties. Thus changes among the three representatives occur only at the knots or roots of explicit polynomials of degree at most two. The bound of 18 is attained by $(a_2,\ldots,a_7)=(990,991,997,998,1000,2100)/100000$. The number of changes of optimizer may be smaller.

The [coefficient generator](weakest.py) returns the intervals and rational coefficients for rational inputs. The checks verify the witness, match both values and slopes at the knots and compare with independent state likelihoods inside every piece tested.
