# Two six-voter candidates at a twofold gap

Fix $0<a_2<\cdots<a_7<1$, with $p=a_6$ and $C=a_7/p\ge2$. Rank $i$ denotes $a_{i+1}$. For a permutation $S$ of $123456$, let $V_4(S)$ be the expected correctness of the posterior favorite when observation stops at four votes for either side or after vote six.

**Theorem.** Put $A=345621$ and $B=245631$. Then
$$
 B_4=\max_{S} V_4(S)=\max\{V_4(A),V_4(B)\}.
$$
Keep each maximizing candidate. Add its last-pair reversal ($345612$ for $A$, $245613$ for $B$) exactly when that reversal also scores $B_4$. This gives every maximizer among the 720 permutations. The [one-score conditions](pool.md#one-score-rule) sometimes exclude $B$ before evaluation.

## Proof

**Position and final pair.** Adjoin a sufficiently small positive ability $a_1<a_2$. By the [weak-voter transfer proof](../single/README.md#proof), appending rank 0 to any maximizing six-list gives a seven-voter optimum. This uses the positive gap and node minimum alone, independently of any reduction in computing $B_4$. The [position theorem](../third/README.md) therefore puts rank 6 fourth.

Interchanging an increasing last pair to decreasing order cannot reduce $V_4$. On a 2–2 tally use the [tied comparison](README.md#two-observations-after-a-tied-tally). On 3–1, relative to choosing the leader, only two votes for the trailer change the decision, since the posterior favorite after two such votes is the trailer. The gain is precisely the [two-vote bias mass](../suffix/README.md) $Q$, weakly larger for the decreasing pair. Thus any maximizing increasing pair has a maximizing descending twin. It suffices to classify the 60 lists with rank 6 fourth and descending end.

**Increasing opening.** Normalize abilities by $p$ and write the list as $x,y,z,C,c,d$ with $c>d$. The [first-pair theorem](../sixlead/all.md) forces $x<y$ at a maximum for every third ability. Suppose $z<y$. With $t=p^2$, set
$$
 K(v,w)=\frac{w+v}{2+tv(w-v)},\qquad m=K(-x/2,y),\quad U=K(x/2,y).
$$
These are the two possible bias magnitudes after the first pair, with $m<U$.

* If $z<m$, voter three always copies. Deleting it preserves all existing gains and may delay stopping. The strongest now acts third among five, strictly losing by the [five-vote theorem](../topfive/README.md) applied to this set. Append the deleted voter to that better permutation.
* For $m\le z\le U$, [sorting through a copying third vote](../sixcopy/README.md) strictly improves the list, including both endpoints.
* For $U<z<y$ and $y\ge11/20$, [swapping the second and third voters](../sixmiddle/README.md) strictly improves value.
* For $U<z<y<11/20$, the [small opening lemma](pool.md#small-opening-lemma) applies since $x<y$.

Thus $x<y<z$ is necessary. The last exclusion uses a different triple. In fact [sorting the original triple](README.md#limits-of-the-reduction) can decrease the score.

**Ranks.** The [third–fifth exchange](../sixthird/README.md) forces $z$ to be rank 5, since otherwise $c$ has that rank. The [first–sixth exchange](../sixend/README.md) forces $x>d$, so $d$ is rank 1. The remaining rank triples for $(x,y,c)$ are $(3,4,2),(2,4,3),(2,3,4)$. The [second–fifth exchange](../sixsecond/README.md) strictly improves $235641$ to $245631$, completing the proof.

The position and rank exclusions use exact integer interval certificates. The opening argument also uses polynomial coefficient checks through the cited lemmas. The finite diagnostics below supply no domain coverage.

## Consequences for seven voters

Restore any $0<a_1<a_2$. Let $\rho_*$ be the optimal seven-voter reliability. For every order $\pi$ with at most six [informative positions](../opening/README.md),
$$
 \rho(\pi)\le B_4\le \max\{\rho(A0),\rho(B0)\}\le \rho_* .
$$
Indeed the [truncation bound](README.md#stronger-comparison-for-suboptimal-competitors) identifies the largest stopped value over arbitrary six-element sublists with that on the strongest six. Appending rank 0 cannot reduce the value.

Consequently **every optimizer has seven informative positions if and only if $\rho_*>B_4$**. If $\rho_*=B_4$, append rank 0 to any maximizing six-list. Its final expected gain must be zero, so rank 0 is uninformative on every live history. Conversely any optimum with at most six informative positions forces equality by the displayed bounds. In particular a strictly positive seventh gain on even one maximizing six-list suffices to force all seven positions informative at every optimum.

Every [canonical optimum with at most six informative positions](README.md) belongs to $\{A0,B0\}$. Indeed its descending representative has a copying last voter, so the first six attain $B_4$. In the [sufficiently weak voter regime](../single/README.md), apply the insertion rule separately to every maximizing six-list, including tied reversals, to recover all seven-voter winners.

## Necessity and exact checks

Both descending candidates are indispensable even at $C=2$. The first two examples extend the [five-voter witnesses](../topfive/README.md). The last shows that dropping reversal tests can omit a tie.

| $(a_2,\ldots,a_7)$ | All maximizing lists | Lower bound on gap to runner-up |
|---|---|---:|
| $(7,8,9,10,11,22)/300$ | $345621$ | $8.9\cdot10^{-6}$ |
| $(994,995,996,997,1000,2000)/20000$ | $245631$ | $1.7\cdot10^{-7}$ |
| $(1,2,3,4,6,12)/100$ | $345621,345612$ | $0$ |

In the first two rows all six positions are informative. Adjoin $a_1=10^{-8}$. The complete seven-voter winner sets are respectively $\{3456021,3456210\}$ and $\{2456310\}$, with optimal value $B_4$ in each case. Thus both canonical alternatives occur with exactly six informative positions.

Run `python3 n7/twofold/pool.py` from the project root. The [diagnostic](pool.py) compares all 720 exact stopped scores at 119 profiles and recomputes every score for the three displayed profiles by independent integration of the state likelihoods.
