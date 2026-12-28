# Ten openings at thirteen eighths

The [four-order theorem](../four_close/README.md) builds on this intermediate reduction. The selector now uses the [two-suffix reduction](../suffix_close/README.md) and evaluates at most 20 scores for cross-checks.

**Theorem.** Let $p=a_6$, $C=a_7/p\ge13/8$, $h=a_5/p$ and $r=a_4/p$. Every maximizing order, including every tied optimum, begins
$$
 (a_i,a_j,a_6,a_7),\qquad i<j\le5.
$$
At most 20 orders suffice to obtain the maximum. When $8C\ge4+2h+17r$, precisely the six completions of $3456$ maximize reliability. This inequality is necessary and sufficient for that conclusion to hold uniformly in the three lowest abilities and the common scale at fixed $(C,h,r)$. Below $7/4$, outside this six-way tie region, every maximizing prefix satisfies $32a_j>15p$.

The proof uses computer-assisted inequalities. The [four-order theorem](../four/README.md) and [earlier uniform theorem](../weakfive/joint.md) cover $C\ge7/4$. Work on $[13/8,7/4]$ and divide abilities by $p$.

## 1. Why the first three have this form

By the [position exclusion](README.md) the strongest voter is fourth. Write $x,y,z,C$ for the prefix. Voter two cannot always copy, because [deferral](../opening/README.md) would move $C$ to third without loss. Hence $y>x/2$. Define $K(v,b)=(v+b)/(2+p^2v(b-v))$ on $0\le v<b$.

1. The [copying exclusion](../middle_close/copy.md) forces $z>K(x/2,y)$, including when $x>y$.
2. [Bringing the unit voter forward](../unit_close/README.md) shows that $\max(x,y,z)=1$. This comparison uses the [small opening bounds](../small_close/README.md) to restrict the opening magnitudes. When the unit voter acts fifth, a conditional exchange can lose after a split. The comparison combines its loss with the agreement gain using the actual odds.
3. If $x>y$, set $Y=x$ and $X=y/x$. The [pair exchange](../pair_close/README.md) applies with $1/2<X<1$, $\max(Y,z)=1$ and an active third vote. Its exceptional case with $Y<7/16$ and a large suffix ability is excluded by Third of the small opening bounds. Consequently $x<y$.
4. If $y=1$, the [active middle exchange](../middle_close/unit.md) strictly improves this order. Thus $z=1$.

Every exclusion is strict for the original order, since any preliminary suffix sorting preserves or improves accuracy. The proof uses no candidate assumption.

## 2. Tie threshold and second ability

Given the opening, the proof of the [uniform three-ratio condition](../weakfive/joint.md) works with the [small-gap slope and large-gap calculation](../small_close/README.md#5-the-additional-inequality-for-uniform-ties). Under the inequality, $y=h$ forces all later voters after $C$ to copy. If $y<h$, the gain from promoting $h$ into the opening exceeds the possible gain from leaving it behind. Thus $x=r$, $y=h$, and every suffix copies. Conversely, when the inequality fails, the construction with the lowest three abilities approaching $r$ in normalized units and $p$ approaching zero makes one suffix strictly worse than another.

Taking the supremum over $r<h$ gives the fixed-$h$ threshold $8C\ge4+19h$. Taking the supremum over $r<h<1$ with $r$ fixed gives $8C\ge6+17r$. At an unattained supremum, any strict failure persists for an interior choice sufficiently close to it.

Outside the joint condition, [Outside](../small_close/README.md#4-a-lower-bound-outside-the-uniform-tie-region) gives $y>15/32$. At least one such pair exists because $h>9/19$.

## 3. Exact choice and tie restoration

For $13/8\le C<7/4$ apply the joint tie test first. Otherwise, consider each pair $i<j\le5$ with $32a_j>15p$. Let $a<b<c$ be its unused abilities. Now use physical units and put $k(v,w)=(v+w)/(2+v(w-v))$. Define
$$
 R_{ij}=k(-k(k(-a_i/2,a_j),p),a_7).
$$
For this prefix compare the [stopped scores](../core/README.md) of exactly these suffixes:

| Suffix | When scored |
|---|---|
| $cba$ | Always |
| $bca$ | $b>R_{ij}$ |
| $acb$ | Omitted by the [two-suffix theorem](../suffix_close/README.md) |

Indeed $R_{ij}$ is the minimum magnitude at a 2–2 history. After a split the smaller tied input occurs when the third voter confirms the second and the strongest dissents, giving $+--+$ up to reflection. If the third voter dissents, its magnitude is smaller and the fourth dissent gives a larger magnitude. A tie after initial agreement requires confirmation by the strongest, leaving at least $a_7/2$. The [suffix dominance proof](../suffix/README.md#the-tied-case) therefore permits omitting $bca$ at $b\le R_{ij}$. If $a>R_{ij}$, the two-suffix theorem strictly excludes $acb$ as it observes on a tie.

For every maximizing prefix retain all maximizing suffixes from the table. If $cba$ is among them, test any omitted $sct$ as follows. Use all live histories of positive mass after the fourth vote with magnitude $u<c$.

* At 3–1 the trailer must be favored and $u\ge s$.
* At 2–2 require $u\ge s$ and $k(u,c)\ge b$. Write $v=k(-u,c)$. Require $v\ge b$ or both $s=a$ and $k(-v,b)\ge a$.

These [conditional equality tests](../three/README.md) are necessary and sufficient since a tied omitted suffix must copy on every 2–2 history and then loses weakly on every history. Include it exactly when every test passes. Finally, for each retained $fgh$ add $fhg$ precisely when every positive-probability live history after the fifth vote has bias toward the trailer outside $(-g,h)$. Equality at an endpoint permits reversal. The [last-pair theorem](../suffix/README.md) proves the criterion and exhaustiveness.

## 4. How many scores?

Let $m$ count the abilities among $a_1,\ldots,a_5$ at most
$$
 p\min(15/32,(C-3/4)/2).
$$
These voters cannot occupy the second position outside the uniform tie condition. Since $k(-a_i/2,a_j)\le p/2$, the magnitude just before the strongest voter on $+--+$ is at most $3p/4$. Thus each of the $m$ voters left in the suffix copies on every tie.

| $m$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum scores needed | 20 | 20 | 15 | 7 | 4 | 1 |

For $m\le4$, at most $\binom{5-m}{2}$ pairs leave all $m$ voters behind and $m(5-m)$ pairs leave $m-1$. With $j$ such voters behind, use at most $\min(2,\max(1,3-j))$ scores. For $m=5$ the uniform tie criterion applies.

The table is **sharp for this scoring rule** as a function of $m$. Take $C=13/8$, $p=1/2$. For $i=0,\ldots,4$ set $a_{i+1}/p=(432+i)/1000$ when $i<m$ and $(985+i)/1000$ otherwise. The low values lie below $7/16$. The high ones exceed $C/2$, an upper bound on $R_{ij}/p$. For $m<5$ the uniform inequality fails even at $m=4$, where $4+2h+17r=13.373>13$. Every eligible pair therefore uses exactly the indicated number of suffixes. At $m=5$ the uniform inequality holds. The [six examples](counts.py) certify the counts and the selected winners. This establishes no lower bound on the size of a universal family of maximizers.

The [selector](../core/select_order.py) exposes this rule as **ten_openings** and applies the stronger three- and four-order rules at their own cutoffs. The [opening](openings.py), [suffix](tied.py) and [boundary](../weakfive/joint_scan.py) checks compare values and complete maximizing sets with unrestricted scans. They are separate from the proof.

