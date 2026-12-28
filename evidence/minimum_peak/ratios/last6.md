# Nine voters with second ability at most three quarters of the maximum

**Theorem.** Let $0<a_1<\cdots<a_9<1$. If $a_8/a_9\le3/4$, every order maximizing majority accuracy places the strongest voter by position five.

The [position-seven comparison](stage7.md) and [rotation from eighth or ninth](../late9/proof.md) cover those positions through $3/4$. For position six use [the prefix comparison](prefix6.md) through $7/10$. This document proves the remaining assertion when $7/10\le\beta\le3/4$.

## Keeping the seventh voter separate

Use the units, history orientation, first-dissent notation, and sorted last pair of the [prefix proof](prefix6.md). Thus $B=a_8$, $M=a_9$, $\beta=B/M$, $s=B^2$. The order is
\[
 A_0,A_1,A_2,A_3,A_4,M,D,E,F,\qquad E>F .
\]
The pre-maximum strengths and $D,E,F$ are expressed in $B$ units. The score is expected stopped posterior magnitude in $M$ units. Keep separate intervals $V$ for $D$ and $U$ for $E$. Every calculation allows arbitrary $F\le E$. At least one of the five opening strengths and $D,E$ equals one.

Two features distinguish the hardest comparisons. If $D$ is strong, it can improve an early order as a member of the opening. If it is weak, the bound on what an early order loses from stopping must account for that weakness. A second improvement keeps negative contributions from first-dissent histories.

## An early order with two observations after the maximum

For the current proposal sort the seven strengths $A_0,\ldots,A_4,D,E$ as $1=h_1>h_2>\cdots>h_7$. Take the fixed opening
\[
 h_4,h_3,h_2,h_1,M,h_5,h_6.
\]
Use the [mean-square lower bound](prefix6.md#a-lower-bound-with-an-additional-voter) through $M$. Compute an additional lower bound $J$ on the gains of **both** $h_5,h_6$ whenever observed. Let $\beta\in[b_0,b]$, $s\in[\sigma,\tau]$.

Enumerate the eight relative histories of the first four votes after fixing the first sign. At each node track the count of votes for the current favorite and an interval for its posterior magnitude. Sort the coordinatewise lower and upper endpoints separately to enclose the actual strengths. Always use the actual sorted intervals in computing $J$.

Let $i$ denote the count of $M$'s sign just after that ballot, and $z$ an upper bound on its posterior magnitude in $B$ units. If $i=5$, the added gain is zero. Otherwise let $l,h$ bound $h_5$ below and above, and let $f$ bound $h_6$ below. A lower bound in $B$ units is
\[
 g_l(z)+p\,\mathbf1_{i\le3}g_f(K_\sigma(z,h))
       +(1-p)\mathbf1_{i\ge2}g_f(h/2).
\]
Here $K_\sigma$ is the confirming update at squared scale $\sigma$, extended by copying. The confirmation probability $p$ of $h_5$ lies between $1/2$ and $P_\tau(z,l)$, again extended by copying. Use the endpoint giving the smaller average. Along confirmation the next count is $i+1$, along reversal it is $6-i$. This accounts for both quota tests. A lower ability endpoint of zero gives zero gain.

For input $x\in[x_0,x_1]$ before $M$, the two upper bounds on the output are
\[
 z_+=\frac{1+b_0x_1}{2b_0+\sigma x_1(1-b_0x_1)},\qquad
 z_-=\frac{1-b_0x_0}{2b_0-\tau x_0(1+b_0x_0)} .
\]
Move the input to its endpoint at the actual parameters first, then vary the scale and ratio. The denominators remain positive because $2b_0\ge1.4$ and $\tau\le0.564$. Dissent probability lies between $1-P_*$ from the [prefix proof](prefix6.md#tail-computation) and $(1-b_0x_0)/2$, rounded **up** at the upper endpoint. Minimize the mixture and multiply by $b_0$. Propagating those lower bounds backwards through the actual opening yields $J$. Consequently
\[
 G_{\rm lo}=1/2+b_0^2 m/2+J\le G,\qquad
 \Delta=1/2+b^2m/2+J-b\max(Y,bm)\le G-\beta y ,
\]
where $m$ is the opening second-moment lower bound, $y$ the all-confirmations magnitude, and $Y$ its upper bound.

## A tighter stopping loss

The zero-scale upper bound for an unstopped list is useful twice. With strength $a$ and input $0\le x<a$ the two outgoing magnitudes lie in $[(a-x)/2,(a+x)/2]$, with mean $(a^2+x^2)/(2a)$ independent of scale. Replacing the two-point distribution by the zero-scale endpoints with that mean increases the expectation of any convex continuation in magnitude. The [ballot lemma](../../peak_bound/first_dissent.md) allows backward iteration. Copying is scale-independent.

At a stop with $D,E,F$ still unobserved, upper-bound the remaining gain by increasing the strengths to $v,u,u$, with $v=\sup V$ and $u=\sup U$, then taking scale zero. In $B$ units put
\[
 L(x)=
 \begin{cases}
 (u-x)(5u-3x)/(8u),&x<u,\\
 0,&x\ge u .
 \end{cases}
\]
This is the two-voter gain at zero scale with both strengths $u$. The three-voter gain bound is
\[
 T(x)=
 \begin{cases}
 g_v(x)+\dfrac{v+x}{2v}L((v+x)/2)
       +\dfrac{v-x}{2v}L((v-x)/2),&x<v,\\
 L(x),&x\ge v .
 \end{cases}
\]
It is nonincreasing because the corresponding unstopped value is 1-Lipschitz. In particular $T$ may be evaluated at a lower input endpoint. In the mixture the confirming branch has the smaller gain, so rounding its weight down is safe.

Use $L,T$ as the terminal bounds in the [tail computation](prefix6.md#tail-computation). When $D$ is still to act at a live node, restrict the possible first abilities to $V$. Include copying whenever an input can reach the lower endpoint of $V$. At active cells use both child bounds for $E,F$ with cap $u$. All remaining calculations are the same as in the prefix proof. Let $R_j$ be the resulting upper bound on expected stopping loss for the fresh list starting at $A_j$, in score units. Put $C_j=\min_{i\le j}R_i$, where $R_4=0$.

## Signed history comparison

Condition on the first dissent at $A_j$. Extend that history to the end. Let $x_j$ be an upper endpoint for the posterior magnitude just after the dissent. An upper bound $W_j$ on this conditional score is obtained as follows.

1. Take that larger input, increase the remaining pre-maximum strengths to their upper endpoints, and increase the tail to $v,u,u$. Use zero scale. These operations bound unstopped scores by convexity and monotonicity.
2. At scale zero, increase $\beta$ to $b$ throughout. In $M$ units this increases the input and every remaining strength except the maximum, so monotonicity still applies.
3. To compute the result, each remaining pre-maximum ballot uses the midpoint updates with exact zero-scale weights. When the input before $M$ in $B$ units is $x$, put $a=bx$ and $p_\pm=(1\pm a)/2$. The conditional upper value is
\[
 \tfrac12(1+a^2)+b\left[p_+ T(p_+/b)+p_- T(p_-/b)\right].
\]
When implementing this formula, first increase $a$ to the upper tick using monotonicity of the **whole** unstopped value. Then round weights up and tail input arguments down.

The conditional excess over the largest early score is at most $Z_j=\min(C_j,W_j-G_{\rm lo})$. This follows from the separate first-dissent and unstopped comparisons. Set $d=-\Delta$. For $j=4,3,2,1$ replace
\[
 d\longleftarrow\max_{p_j\in[\underline p_j,\overline p_j]}
    \big[p_j d+(1-p_j)Z_j\big].
\]
Use the two endpoints, including on negative inputs. The result bounds the unconditional excess. Strict negativity excludes a tie. A box may also pass by the simpler nonnegative-charge test $p\Delta>\sum_{j=1}^3 q_j C_j$ or either [small-opening comparison](prefix6.md#two-comparisons-for-small-openings). Every comparison uses a fixed early order or bounds against $G$, without substituting a vote-dependent order.

## Verification and scope

The [integer verifier](last6.cpp) initially crosses five intervals in $\beta$, seven in $s$, five in $U$ and four in $V$. It skips only charts lying strictly above the physical constraint $s\le\beta^2$. The five remaining coordinates are each enclosed by $[0,1]$, with the maximum constraint applied whenever it fixes a coordinate. A depth or visit guard triggers fresh verification on both children of an outer subdivision. Both the inner and outer bisections include the shared face. Only a strict comparison can accept a nonempty box. The argument therefore includes copying and equality at thresholds. It requires no lower bound on the smallest ability.

The [primary transcript](last6.log) uses $2^{19}$ ticks and 512 tail cells. It covers 1,773 accepted outer charts and 97,216,303 nodes in the successful inner traversals. The [finer run](last6_fine.log) uses $2^{20}$ ticks and 1,024 cells with undefined-behavior checks. It covers 1,536 accepted charts and 82,094,672 nodes, repeating the same algorithm. The additional [exact check](last6_check.py) independently integrates signed histories and compares the compiled bounds with 72 early values, 288 fresh losses and 176 positive-mass first-dissent continuations. It includes exact contacts and ties as tests of the bounding routines. See the [diagnostic transcript](last6_check.log). The point tests supplement the exhaustive interval calculation.

The implementation includes two audit corrections. The first tail grid visits singleton ability boxes, including the upper face. The upper endpoint for the dissent probability of $M$ uses a ceiling. Both exhaustive runs use these corrections.

From the project root, run `python3 -B minimum_peak/replay.py --frontier --extended --diagnostics` for the comparison suite and earlier rotation. The diagnostic option requires SymPy. A separate high-resolution run can be made by adding `-DFINE_GRID -fsanitize=undefined -fno-sanitize-recover=all` to the usual C++20 flags `-O3 -ftrapv` for last6.cpp. Run with no arguments to cover all charts, or concatenate the outputs of indices 0 through 4 in increasing order.
