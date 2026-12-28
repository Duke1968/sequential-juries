# Certificate for six informative ballots

Normalize abilities and posterior biases by $M=a_7$, set $t=M^2$, and measure correctness above chance in units of $M$. For active inputs use
$$
 K_t(v,w)=\frac{w+v}{2+tv(w-v)},\quad P_t(v,w)=\frac{(w+v)(2+tv(w-v))}{4w},\quad g(w,u)=\frac{(w-u)_+^2}{4w}.
$$
Here $P_t$ gives the probability of a ballot oriented toward signed prior $v$. Use only the confirmation at $u=|v|\ge w$ and put $g(0,u)=0$.

## Domain and alternatives

Apply the [rank argument](README.md). Of the seven voters remove the copier $a$ and the weakest voter $h$. The five retained abilities include both strongest since $b,c,d>a>h$. Label them $1,\ldots,5$ in increasing rank, with normalized values $\ell,r,q,p,1$. Label $h$ by 0. These temporary ranks refer to **six** voters. Their word is $xyzbcd$ in physical voter names.

The initial box in $(t,\ell,r,q,p)$ is $[0,1]^4\times[8/13,1]$. Intersect with the order constraints. Always $0<h/M\le\min(\ell,d/(2M))$. No lower bound on $h$ is needed. For $p\le5/6$ the [position theorem](../positions/README.md) restricts rank 5 to positions three and four. Since the copier was moved to the end, the theorem applies to this deferred optimum itself.

Rank 0 must be in the first three. Of the resulting $3\cdot5!=360$ words, 120 put a voter weaker than both predecessors last and are excluded by [curvature](../sixinsertion/curvature.md). For $c>d$ the stricter $8b<7d$ is tested on each box. The other necessary conditions are

* $y>x/2$ and each ballot is informative somewhere on the live tree.
* A descendant of a tie after four ballots permits $d$ to be informative.
* When $c<d$, some tied input to $c$ satisfies the [tie lemma](tie.md).

For any surviving word compare the first six ballots to the first five in **any one** of
$$
 23451,\ 13452,\ 12453,\ 23541,\ 24531,\ 34521 .
$$
A strict loss suffices. The original seventh ballot always copies, while either order of the two remaining voters can extend a competitor without loss. No optimality assumption on this comparison family enters the proof.

## Bounds

Let $F_t(u,L)$ be the gain from all ballots of list $L$ without stopping, starting at magnitude $u$. It is the sum of the immediate gain $g$ and the probability-weighted continuation on both branches. It decreases weakly in $u$ by the $1/2$ Lipschitz bound, decreases weakly in $t$ by the [scale argument](../early_two/README.md#1-an-upper-bound-that-retains-the-unanimous-decision), and increases weakly in each remaining ability by the [observation lemma](../opening/README.md). Thus the entire unstopped value, with the first ballot included, is bounded above using the upper abilities and lower scale. For a lower bound reverse these choices.

From the unstopped upper bound for a rival, subtract the sum over first majority histories at votes four and five of
$$
 \Pr(H) F_t(u_H,L_H).
$$
Here $u_H$ is the magnitude at stopping and $L_H$ the unasked portion through vote six. Use lower probabilities, upper magnitudes and scale, and lower remaining abilities in this subtraction. For a competitor subtract from its unstopped lower bound the upper probability of four unanimous votes times the upper possible gain from the fifth voter on that event. This is the only early decision through five.

The [verifier](verify.cpp) reflects the opening vote. From input $[l,u]$, ability $[w,W]$ and scale $[t,T]$, confirmation maps into
$$
 [K_T(l,w),K_t(u,W)],\qquad \Pr(+)\in[P_t(l,W),P_T(u,w)].
$$
Extend at copying by the identity and probability one. If $l<W$, allow dissent with interval $[K_t(-u,w),K_T(-l,W)]$, replacing the lower endpoint by zero for $u\ge w$. Use the complementary probability interval. These are the [monotone endpoints](../third/README.md). On dissent reverse the counts and add one to the new favorite. Even branches with zero lower mass are retained for possible informativeness.

On ties with $l<c_H$ use the lower ratio $l/d_H$ and upper scale $Td_H^2$ for the second test of the tie lemma, now writing $c_H,d_H$ in normalized units. When $c<d$, each passing tie bounds $h/M$ above by $K_T(-K_T(l,c_L),d_H)$ with the same conventions. Take the **maximum** over passing ties. If rank 0 opens, the verifier can use this smaller cap to recompute the unstopped upper bound. The previous lower bound on suppressed gains still holds on the restricted domain.

## Reproduction

Run `sh n7/six_all/run.sh` from the project root. The [integer functions](../early_two/verify.cpp) use scale $2^{26}$, outward rounding and checked denominators. Compile with signed overflow trapping. The five axes split at integer midpoints, using closed children and weights $(3,5,6,7,8)$. Only unresolved words pass to a child. Visit or depth limits abort. Block 0 covers the other 235 words and blocks 1–5 separate the five costliest ones.

| Block | Words | Visits | Accepted | Maximum depth |
|---|---:|---:|---:|---:|
| 0 | 235 | 3,291,915 | 1,645,958 | 42 |
| 1 | 1 | 4,890,827 | 2,445,414 | 35 |
| 2 | 1 | 67,065,749 | 33,532,875 | 42 |
| 3 | 1 | 9,195,713 | 4,597,857 | 42 |
| 4 | 1 | 17,067,637 | 8,533,819 | 42 |
| 5 | 1 | 2,376,863 | 1,188,432 | 42 |

The six blocks accept **51,944,355** boxes. [Exact tests](check.py) separately check rank sets, interleavings, truncation values and a counterexample to using the first comparator alone.
