# All ties by copying thresholds

Fix an optimal informative subsequence $P=(p_1,\ldots,p_k)$ from the [rank theorem](README.md). Its remaining voters are exactly the weakest $7-k$. No ballot can copy at the empty history. Distribute these voters in blocks of lengths $m_1,\ldots,m_k$ after successive ballots of $P$. There are $\binom6{k-1}$ block patterns before exclusions.

## Tally constraints

Grow just the positive-mass tree of $P$ until a side gets four or $P$ ends. At a live history of length $j$ let $u$ be the absolute posterior bias. Write $I_+,I_-$ for the indices voting for each side. If $j<k$ and $u<p_{j+1}$, require for **both** signs
$$
 \sum_{i\in I_\pm}(1+m_i)\le3 .
$$
This preserves the next informative input. An inserted copier always repeats the most recent informative-list ballot, even if that ballot itself copied at this particular history. Indeed a positive-mass vote leaves the posterior strictly on its side.

## Ability constraints

For slot $s\in\{1,\ldots,m_j\}$ of block $j$, count both sides as above using all earlier blocks but only $s-1$ copies in the current block. Its threshold is the minimum $u$ over histories where the two counts are still below four. Use threshold one if this set is empty. An assignment is valid precisely when each inserted ability is at most its threshold. Equality means copying.

Sort the thresholds as $r_1\le\cdots\le r_{7-k}$. A pattern satisfying the tally constraints admits an assignment exactly when $a_i\le r_i$ for $i\le7-k$. Its number of orders is then
$$
 \prod_{i=1}^{7-k}\left(\#\{j\le7-k:a_j\le r_i\}-i+1\right).
$$
Fill slots in order of increasing threshold. Every earlier choice was eligible in the current slot, giving the product.

## Proof of exactness

Couple the interleaving to the tree of $P$. Until the interleaving stops, the ability constraints force every inserted voter to copy, so the same history of $P$ has the same posterior and probability. Weighted counts are nondecreasing along a path. After one side reaches four, counting hypothetical later copies can never make a node live again. Every gain lost to earlier stopping is therefore zero exactly when the tally constraints hold. This proves sufficiency and necessity for an optimizer with this informative subsequence.

[Implementation](../core/copy_slots.py) evaluates these tests without scoring interleavings. Every active list is represented in the general selector by appending its weaker voters in decreasing order. This canonical order has an informative prefix through four and a decreasing last pair. For seven active voters, reversing an increasing last pair is strictly better by the [two-vote comparison](../suffix/README.md), since the sixth is informative. All remaining suffix exclusions in the [selector](../core/README.md) are strict on canonical competitors whenever they remove a nondescending triple with an informative fifth voter.

**Example of a failed shortcut.** In local six-voter ranks $0,\ldots,5$ use $(3370,3371,10000,10001,10002,14666)/10^6$. With stopping at four, $034512$ beats the five-ballot sequence $23451$ by more than $10^{-6}$, yet $13452$ beats $034512$ by more than $2\cdot10^{-5}$. [Joint likelihoods](check.py) verify both inequalities.
