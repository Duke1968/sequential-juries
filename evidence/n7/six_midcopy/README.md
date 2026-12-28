# A third voter copying on agreement cannot precede a strongest fourth

Together with the [active-voter comparison](active.md), this proves that every maximizing six-list with the strongest fourth starts with an increasing triple.

The [independent review](../six_thirdx/audit.md) covers both comparisons and the endpoint correction in the split chart.

**Theorem.** Consider the [six-voter objective](../six_positions/README.md) with quota four. Normalize all six distinct physical abilities by their maximum $M$, and put $t=M^2$. In every maximizing order $(x,y,z,1,c,d)$ with $x<y$ and $c>d$,
$$
 z>U=K(x/2,y),\qquad K(v,h)=\frac{h+v}{2+tv(h-v)}.
$$
Thus the third voter is informative after both possible types of two-vote histories. The proof uses integer interval comparisons.

Write $P_h(v)=K(v,h)$ for $0\le v<h$ and $v$ for $v\ge h$. Write $N_h(v)=K(-v,h)$ only for $v<h$. At an active vote the two output magnitudes have probabilities
$$
 p_\pm(v,h)=(h\pm v)[2\pm tv(h\mp v)]/(4h).
$$
At copying use $p_+=1$. Score is expected final normalized half magnitude. Multiplying by $M$ and adding $1/2$ gives correctness. A live ballot adds $g_h(v)=(h-v)_+^2/(4h)$ conditionally. Set
$$
 f=N_y(x/2),\qquad s=N_1(U),\qquad q=P_1(U).
$$
Assume $z\le U$. We have $f<U<y$, and agreement of the opening pair forces the third ballot to copy.

## 1. Cases where sorting suffices

If $c\le s$, both remaining ballots copy after the strongest because the largest magnitude before the strongest is $U$. The [three-vote moment theorem](../four_rotation/README.md) strictly improves the score through four by sorting $x,y,z$.

Now let $c>s$ and $d\le N_c(s)$. Ignore stopping initially. The continuation through $1,c,d$ is even, convex and strictly increasing on positive inputs by the [observation lemma](../opening/README.md). The [opening comparison](../five_mid/README.md#applying-the-opening-comparison) for $z\le U$ applies to any such continuation. When $z\le f$ it inserts a formerly copying voter. For $f\le z\le U$ it uses the [increasing convex comparison](../five_positions/README.md#second-position). Thus sorting strictly improves the unstopped value. The same argument gives at least as large a unanimous magnitude after three, hence also after four, and no larger probability of unanimity after four.

The only possible lost gain under the sorted order is then on unanimity through four. Indeed a 3–1 tally favoring the leader suppresses $d$ only after a confirmation by $c$, at magnitude at least $c/2\ge d$. A 3–1 tally favoring the trailer requires three unanimous ballots followed by dissent. Its magnitude $s'$ satisfies $s'\le s<c$. The only suppressing vote is dissent by $c$, giving $N_c(s')\ge N_c(s)\ge d$. A 2–2 tally never suppresses $d$. On unanimity through four the missing unstopped future gain is [nonincreasing in the magnitude](../early_two/README.md#1-an-upper-bound-that-retains-the-unanimous-decision). Therefore the new deduction is no larger than the old one. Strict improvement follows.

## 2. Domains for direct comparison

It remains to consider $c>s$ and $d>N_c(s)$. The [separated rule](../single/README.md#exact-selection-and-ties) excludes $\max(y,c)\le8/13$ because all surviving prefixes are increasing, including after final-pair tie recovery.

* **Always copying, $z\le f$.** Delete $z$. The shortened order cannot lose by [deferral](../opening/README.md). Appending $z$ at the end gives a feasible six-list. At an optimum both comparisons must be equalities. Thus $(x,y,1,c,d)$ maximizes the five-voter objective on its subset, and $(x,y,1,c,d,z)$ maximizes the six-voter objective. This forces $d<x$ by [five-list elimination](../five_last/README.md), $y>2/3$ by [the weak-opening bound](../six_weakop/README.md) and $c>1/2$ by [the fourth-voter bound](../six_thirdw/README.md), since $c>s$ makes it informative in the deferred order. Also $c\le q$ because deletion otherwise recovers a positive gain after three unanimous noncopying ballots. Set $z=0$ in the challenged list. In every comparison using this substitution, a zero in the last position can be replaced by the actual $z$ without loss.
* **Active after a split, $f\le z\le U$.** Retain all six abilities. The inequalities include the copying threshold. Since $z\le U\le(y+x/2)/2\le3y/4$, a box with lower endpoint $z_L/S$ requires $y\ge 4z_L/(3S)$. The contracted lower endpoint is rounded **down** to $\lfloor 4z_L/3\rfloor/S$ if this tightens the box.

## 3. Comparisons

The [verifier](verify.cpp) accepts a box only if one of the following alternatives strictly improves the challenged score.

**Direct rank orders.** Use the stopped bounds from [the preceding exclusion](../six_fourinc/README.md#direct-comparison) with increasing rank words $345621,245631,235641,346521,356421,456321$. Every word ends in the lowest rank.

**Insertion.** Use the baseline score through $(x,y,1)$, equal to $(1+\mathbb E V^2)/4$ for the magnitude $V$ after $(x,y)$. The incumbent's excess through four is zero on agreement. On a split it is at most $(z^2-f^2)_+/16$ by the [one-vote moment formula](../moment/README.md). Add the two live gains from $c,d$, averaging the following transitions with their actual probabilities. Agreement produces $U$ and a unanimous tally through three. A split gives the two possible updates of $f$ by $z$, both with margin one toward the favorite. Use the [stopping rules](../six_thirdw/stopping.md).

For each positive $h\in\{c,d,z\}$ compare the sorted triple $x,y,h$ followed by $1$ and the other two tail voters in decreasing order. Its lower bound over baseline through four is the [insertion bound](../six_thirdw/gains.md) with no orientation credit. Add the lower bound on its last two live gains. The always-copying chart inserts only $c$ or $d$, so its substituted zero stays last.

**Second moment through four.** Only in the active chart and only when $c\ge1/2$, $x\ge z/2$, compare $(z,x,y,1,c,d)$. Use the [scaled identity](../six_thirdw/stopping.md) at $4c$ times score. Subtract the common constant $c^2$ and the expected squared magnitude after $(x,y,1)$. For the rival, the [two-vote convexity lemma](../six_thirdw/convexity.md) gives at least $m_1m_y m_x z^2/4$ additional expected square before stopping corrections, where $m_h=(12-4th^2+t^2h^4)/16$.

For the incumbent, the baseline square is unchanged on agreement. On the split followed by an output magnitude $b$ from $z$, bound the change by
$$
 \max\{b^2-f^2,m_1(b^2-f^2)\}.
$$
This follows from the slope interval $[m_1,1]$ for the squared-magnitude map of ability one. On both sides deduct the squared losses for $c$ and add $4c$ times the live gains of $d$ according to [the scaled identity](../six_thirdw/stopping.md). Negative endpoint mixtures here use signed ceiling division.

## 4. Reproduction

Run `sh n7/six_midcopy/run.sh` at project root. The standalone traversal imports the [insertion arithmetic](../six_thirdw/verify.cpp) and [direct bounds](../six_positions/bounds.cpp). All dimensions start in $[0,1]$ subject to the indicated necessary conditions, with closed endpoints. The coordinate order is $(x,y,z,c,d,t)$. The integer grid has spacing $2^{-26}$. Every enclosure rounds outwards. The build enables signed overflow traps. Bisect on largest weighted width using $(6,6,3,6,2,1)$ with a shared midpoint. Unresolved boxes abort the proof.

| Chart | Visits | Maximum depth |
|---|---:|---:|
| Always copying | 4,512,074 | 31 |
| Active after a split | 47,168,577 | 38 |

[Independent diagnostics](check.py) cover 400 exact rational profiles. Sorting alone can fail. At physical abilities $(50,997,39,1000,697,683)/1500$ in displayed order, $(c,d,y,1,x,z)$ in normalized units strictly improves the challenged order, which strictly beats $(z,x,y,1,c,d)$.
