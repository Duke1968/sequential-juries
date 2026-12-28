# Four distinct optimal openings when the three weakest abilities are small

Use physical abilities, $e=a_3$ and $\eta=(a_1+a_2+a_3)/4$. Let $T$ be a permutation of $a_4,\ldots,a_7$ maximizing the unstopped four-observation value $B$. By the [rotation theorem](README.md) only four tuples need consideration for the maximum. The following sufficient condition uses the gap $\delta$ to the best of the other **23** permutations, set to zero if $T$ ties.

Let $U$ be the posterior magnitude after unanimous votes of the first three in $T$. Let $m$ be the minimum positive-probability posterior magnitude after the entire tuple $T$. Let $b$ be its last ability. Then
$$
 e\le m,\qquad \eta<\min\{\delta,(b-U-e)_+^2/(32b)\}
 \quad\Longrightarrow\quad
 \arg\max\rho=\{(T,\sigma(a_1,a_2,a_3)):\sigma\in S_3\}.
$$

**Proof.** For an arbitrary order let $S$ denote the four strongest in their relative order in that permutation. Ignoring stopping and observing all seven votes yields an upper bound on correctness since each additional observation has nonnegative expected gain. Its value above chance is at most $B(S)+\eta$.

Indeed every unstopped continuation value $F$ is even and convex by the [posterior operator lemma](../opening/README.md), and equals $|v|/2$ above the maximum remaining ability in magnitude. Thus every slope has magnitude at most $1/2$. For a voter of ability $h$ and incoming bias $v$ of magnitude below $h$, let $V$ be the updated signed bias. Then
$$
 (T_h F)(v)-F(v)\le\mathbb E|V-v|/2
 =P(v,h)[K(v,h)-v]=(h^2-v^2)(1-v^2)/(4h)\le h/4 .
$$
The equality uses the signed posterior martingale. Copying contributes zero. Delete the three weakest voters one at a time and sum these bounds. Hence $S\ne T$ is strictly suboptimal, since playing $T$ first gives at least $B(T)$ above chance.

Suppose $S=T$ but some weak voter precedes the last member of $T$. With probability at least $1/8$ the first four votes are unanimous and the verdict is fixed before this last member votes. In the unstopped process, immediately before that voter the bias magnitude is at most $U+e$ on every history. To see this, a block of weak voters sends magnitude $u$ to at most $\max(u,e)$. Each top voter of ability $h$ sends it to at most $K(u,h)$ for $u<h$ or $u$ otherwise. This upper map increases, is 1-Lipschitz and attains its maximum along unanimous votes. Indeed on $u<h$ its derivative is
$$
 [2-h^2+2hu+u^2]/[2+u(h-u)]^2\le(2+2h^2)/4\le1 .
$$
Induction preserves the discrepancy bound $e$ after each block and each top vote. The loss from stopping therefore includes at least $(b-U-e)_+^2/(32b)$ from this one suppressed observation. This exceeds $\eta$, excluding such orders. When $T$ acts first, every remaining voter copies by $e\le m$, proving all six ties.

## Exact examples

In every row one may take **any** $0<a_1<a_2<a_3\le3\cdot10^{-10}$. The last three columns give strict lower bounds in units of $10^{-10}$, evaluated at the largest allowed $e$. Here $\eta<2.25\cdot10^{-10}$.

| Unique opening | $(a_4,a_5,a_6,a_7)$ | $\delta$ | $(b-U-e)_+^2/(32b)$ | $m$ |
|---|---|---:|---:|---:|
|3456|$(6,7,8,10)/11$|11280473|45461831|3013794578|
|3465|$(22,23,24,25)/85$|234010|1641980|205787853|
|3564|$(104,105,106,118)/1237$|20873|105929|26996720|
|4563|$(1076,1077,1088,1367)/4222$|71|550|3582664|

[Exact arithmetic](tailtest.py) checks all 24 four-observation orders per row and independently verifies the entire maximizing set among 5,040 orders at $(a_1,a_2,a_3)=(1,2,3)/10^{10}$. The sufficient condition itself is analytical.
