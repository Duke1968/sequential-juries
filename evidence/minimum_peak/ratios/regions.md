# Early strongest with separated top abilities

Let $M>B>C$ be the three strongest abilities. For every table entry $h$, **all** optimal orders place $M$ by $k+1$ if $B/M\le b$ and $C/B\le h$. Entries and headings are percentages.

| $n$ | $b=40$ | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|9| | | |59|55|48|42|33|25|
|11| | |66|56|49|43|38|33|25|
|13| |64|58|54|47|41|37|33|25|
|15|65|60|54|50|45|40|36|33|25|

## Ingredients

Work in units of $B$, with $m=M/B\ge m_0=1/b$ and $g=C/B\le h$. All entries have $m_0\ge 1+h$, $m_0\ge3h$ and $h\le3/4$. Scores are $(2\rho-1)/B$. Let $G$ be the largest early score. Opening $C,B,M$ yields
\[
 mG\ge m^2/2+J(g),\qquad J(g)=1/8+g^2(3-b^2)/32.
\]
Indeed with $s=g^2/4$ the expected squared bias after $B$ is
\[
 s+\frac{(1-s)(1-B^2s)^2}{4(1-B^2s)-B^4s(1-s)}
 \ge1/4+(3-b^2)s/4
\]
by direct use of the ballot formula. Voter $M$ is active. Majority cannot occur before the third ballot.

Use the [ballot, convexity and first-dissent argument](../../peak_bound/first_dissent.md). Replacing any unstopped list by its zero-scale counterpart only increases its expected magnitude at the same input. Indeed for normalized active strength $a$ and input magnitude $u$, the magnitudes $(a+u)/(2+B^2u(a-u))$ and $(a-u)/(2-B^2u(a+u))$ are ordered as written. They lie between $(a-u)/2$ and $(a+u)/2$ and have constant mean $(a^2+u^2)/(2a)$. Convexity in magnitude gives the comparison by the chord. Copies, including equality, are unchanged. Zero-scale convexity follows by the limit of the ordinary ballot lemma.

For $r\ge1$ the zero-scale extra value of $r$ voters of ability $g$ from magnitude $v$ is zero for $v\ge g$ and otherwise
\[
 D_r(v;g)=g-v-\tfrac12(3/4)^{r-1}(g^2-v^2)/g .
\]
This follows by iterating the two zero-scale children. For any zero-scale unstopped list bounded by $a$, the extra value $D(v)$ is nonnegative, convex on $v\ge0$, and zero for $v\ge a$. Consequently $vD(v)$ decreases for $v\ge a/2$, since $D(v)/(a-v)$ is nonincreasing below $a$ by convexity. These extra values increase when any voter strength increases.

Write a late order $P,A,M,T$ as in the first-dissent comparison. Thus $|A|=k$, $P$ is nonempty and $|T|\le k-1$. Condition after $P$, orienting the last sign positively. Put $w=1$ if $B$ precedes $M$, and $w=g$ otherwise. Write $wy$ for the bias after all of $A$ confirm. This branch has probability $p$ at least
\[
 P(y)=\prod_{i=0}^{k-1}\max(1/2,1-2^i(1-y)).
\]
In units of the pre-$M$ ceiling $w$ each confirmation has probability at least the child magnitude, whose parent is at least twice that magnitude minus one. Each path before $M$ is bounded in magnitude by $wy$, even a fresh suffix of $A$ starting at zero, since the confirming update dominates reversal and increases with input. Use the delayed rule stopping on all confirmations at the end of $A$, otherwise observing everything. It upper-bounds the original by optional sampling since the all-confirmations branch reaches quota before $M$.

## $B$ before $M$

Here $y\le(1+g)/2$, as before $B$ the magnitude is at most $g$, immediately after it at most $(1+g)/2$, and all further nonleaders have ability at most $g$. On first dissent at $j$ bound the continuation by the unstopped fresh score of $A_j,\ldots,A_k,M,T$. Without $T$ it is at most $G$, since this fresh list through $M$ has length at most $k+1$. For each fresh pre-$M$ magnitude $u\le y$, the expected gain of $T$ is bounded by the zero-scale calculation for $M$ and $k-1$ voters of strength $g$. This subtraction is valid because the expected magnitude immediately after $M$ is scale independent. Confirmation permits no further gain, as $m/2\ge g$. Reversal has zero-scale magnitude $v=(m-u)/2\ge g/2$ and probability $v/m$. Thus it suffices that, with $d=(m_0-y)/2$,
\[
 P(y)\,[m_0^2/2+J(g)-m_0y]>(1-P(y))dD_{k-1}(d;g).
 \tag{A}
\]
Indeed $m^2/2-my$ increases in $m$, and $vD_{k-1}(v;g)$ decreases in $v$.

## $B$ after $M$

On all paths reaching $M$, upper-bound the complete continuation from the pre-$M$ bias by its value at $x=gy$, with all nonleaders in $T$ raised to $g$ and all remaining transitions at zero scale. Voter $M$ yields $v_\pm=(m\pm x)/2\ge g$ with probabilities $v_\pm/m$, so any intervening nonleaders copy. After $B$, allow $k-2$ further voters of strength $g$. Their combined extra value with $B$ is
\[
 E(v;g)=2r^2+r D_{k-2}(r;g),\qquad r=(1-v)_+/2
\]
for $v\ge1/2$, since confirmation leaves magnitude at least $3/4$ and the case $v\ge1$ is copying. Here $m_0-h\ge1$, so both $v_\pm\ge1/2$. In particular $vE(v;g)$ decreases throughout this range. The conditional continuation times $m$ is at most $m^2/2+x^2/2+\sum_\pm v_\pm E(v_\pm;g)$. It suffices that, evaluating $v_\pm$ at $m=m_0$,
\[
 P(y)(m_0^2/2-m_0x)+J(g)>
 (1-P(y))\left[x^2/2+\sum_\pm v_\pm E(v_\pm;g)\right].
 \tag{B}
\]
In this inequality $m_0^2/2-m_0x\ge0$.

## Finite arithmetic

Run `python3 -B regions.py` and `python3 -B score_recheck.py`. Only standard-library exact rational arithmetic is used. For cells $a\le y\le z$ of width $1/128$ and $\ell\le g\le u$ of width at most $1/50$, the first verifier substitutes $P(a)$ and $J(\ell)$. In (A) use $\min(z,(1+u)/2)$ for $y$ and ceiling $u$ for tail strengths. In (B) use $uz$ for $x$, except use $\ell a$ for $x$ in $v_+$ so both arguments of $vE(v;u)$ are rounded down. These substitutions are conservative by the monotonicities above.

The second verifier works in strongest-voter units. For (B) it directly evaluates the zero-scale list at the upper input $uz$ and upper nonleader ability $u$ using convexity and monotonicity of the whole list. For (A) it computes the direct expected difference between the zero-scale lists with and without the tail. Strict comparison in both cases excludes equality with an optimum.

