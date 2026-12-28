# Independent audit of the fourth-voter exclusion

**Scope.** For every optimal six-list $(x,y,1,w,c,d)$ with all six informative, $w>1/2$. This also applies to every six-informative subsequence of a seven-voter optimum by [compression](../six_all/README.md). It does not impose any restriction on a fully informative seven-list without a separate comparison.

## Exact copying and tie tests

Use [normalized units](README.md). For $v\ge0$ write $P_h(v)=K(v,h)$ when $v<h$ and $v$ otherwise. Write $N_h(v)=K(-v,h)$ only for $v<h$. A maximizer has $y>x/2$ by the [position theorem](../six_positions/README.md). Set
$$
 U=P_y(x/2),\quad f=N_y(x/2),\quad
 s=N_1(U),\quad q=P_1(U),\qquad b_\pm=K(\pm f,1).
$$
Agreement gives $U>f$. The four possible magnitudes through vote three are $s,b_-,b_+,q$ in increasing order. Each has positive mass. Thus voter four copies everywhere exactly when $w\le s$, including equality. The certificate excludes $s\le w\le1/2$, irrespective of the informativeness of $c,d$.

When $w\le s$, deleting voter four preserves the score **exactly when**
$$
 c\le q,\qquad d\le P_c(b_-).
$$
After three unanimous votes the extra copy stops the list. Omitting it adds positive gain precisely for $c>q$, since otherwise $c$ itself copies and stops. Following agreement then dissent the copy creates a tie, suppressing no later ballot. Following an initial split, the copy makes a $3:1$ tally. Confirmation by $c$ suppresses $d$ at magnitude $P_c(b_\pm)$, minimized at $b_-$. Dissent leaves $d$ live. This proves both directions. Hence a copying order wins iff these inequalities hold and the shortened five-list attains the six-voter maximum. This equality is needed because a five-list optimal on its own subset may fall short.

In a candidate surviving [five-list elimination](../five_last/README.md), $d<c$. Then $c$ is informative iff $c>s$. If $c\le s$, both remaining voters copy. Otherwise define
$$
 u_*=\max\{u\in\{s,b_-,b_+\}:u<c\}.
$$
Voter six is informative iff $d>N_c(u_*)$. Indeed a split requires dissent by $c$ to keep the last vote live. On the $s$ branch both signs are live and dissent gives the smaller magnitude. The dissent magnitude decreases with the incoming bias. This test distinguishes the fourth voter alone copying from both fourth and sixth copying.

## Certificate review

* For $w\le1/2$ the [position theorem](../six_positions/README.md) requires $\max(x,y,c,d)>8/13$. The code rounds $8/13$ down. The two opening orientations and two ranges of $\max(x,y)$ cover all possibilities. Since $U\le3/4$, $s\ge1/8$. The lower enclosure for $s$ uses the upper $U$ and lower $t$, preserving the threshold.
* The opening credit also follows from the [opening moment lemma](../six_fourinc/moment.md) since $T(1+(1-T)r^2)\le1$. Multiplying the squared-moment improvement by $1/4$ gives $3(x^2-y^2)_+/256$. The ordered two-vote convexity calculation differentiates in $s^2$ and clears a positive denominator. Its join at copying is convex by Jensen.
* The stopped-score transitions agree with $m\mapsto1+im$ for branch $i$. Third confirmation forces a copy. Following third dissent, the old unstopped bound subtracts only the loss after margin two and confirmation. The extra comparison uses $c\ge1/2$, so an undecided dissent to magnitude at most $1/2$ incurs no correction. Rank bounds sort lower and upper endpoints separately.

## Checks

Reran the symbolic tests, including 11,970 positive coefficients, and the exact likelihood diagnostics. Additional rational tests covered 576 fourth-voter threshold cases. Of the 288 copying cases, deletion strictly improved 160 and tied in 128. The activity criterion also matched the likelihood tree in all 198 copying cases with $d<c$. These are diagnostics.

Recompiled with signed overflow traps and independently replayed charts 0, 1 and 2, reproducing 71,993, 117,057 and 28,125,882 visits. For chart 3, checked the recorded 220,221,453-visit run and compared its source against the combined driver. The original box and increasing orientation are identical, the recursion now forwards the orientation flag, and only five used counters remain. The comparison formulas and split rule are unchanged. This audit did not repeat the full chart 3 traversal.
