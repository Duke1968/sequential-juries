# Excluding the last four positions

**Theorem.** Every order placing the maximum $M$ among the final four voters loses strictly to some order placing it by $k+1$, under either condition below. Here $B$ is the second-largest ability.

| Size | Sufficient condition |
|---|---|
| $n=9$ | $M/B\ge7/3$ |
| $n=11,13,15$ | $M/B\ge12/5$ |

In particular these conditions cover **all** late positions at nine voters. The [penultimate theorem](penultimate.md) requires only $M/B\ge5/3$ for the last two positions, in every odd size from nine on.

## Comparison

Normalize as in [the penultimate proof](penultimate.md), with $b=3/7$ for nine and $b=5/12$ otherwise. Let $\beta=B/M\le b$ and let $G$ be the best score $(2\rho-1)/M$ with the maximum by $k+1$. Opening with $\beta,1$ gives
$$
G-\beta\ge1/2+\beta^2/8-\beta\ge1/2+b^2/8-b.
$$

Write the late order $P,A,1,T$ with $|A|=k$, $|T|\le3$. When $|T|=3$ sort the final two voters decreasing by the last-pair lemma in `n7/suffix/README.md`. It applies to any live history with two ballots left, as the trailer needs both. The improvement need only be weak.

Let $p$ be the probability that every voter in $A$ confirms the last vote of $P$, extending beyond quorum as necessary. This is positive. The [first-dissent argument](../../peak_bound/first_dissent.md) gives a strict upper bound
$$
p\beta+(1-p)\max_j H_j
$$
on the original score, where $H_j$ is the unstopped score of $A_j,\ldots,A_k,1,T$ from zero. Fresh lists of this form with arbitrary completion give early competitors. Thus $H_j-G$ is at most the gain forgone by stopping this list at quota.

## Loss on individual histories

Before the maximum, let the current favorite have $i\ge1$ votes and the other sign $l$ votes. Then $i+l=k+1-j$. Let $x$ be the magnitude. At 1, confirmation gives magnitude at least $1/2>b$ and no further gain. A switch has probability at most $z=(1-x)/2$ and leaves magnitude at least $z$. Unless $z<b$ the tail copies.

Starting at magnitude $s\le b$, one remaining voter adds at most $L(s)=(b-s)^2/(2b)$, and two add at most
$$
R(s)=(b-s)(5b-3s)/(8b).
$$
Indeed, raise both abilities to $b$ by unstopped monotonicity, then use $U_b(s)\le(b^2+3s^2)/4$ in the notation of the companion proof. These bounds decrease with $s$. If the penultimate voter confirms and the final voter is weaker, the last gain is at most $b/8$ because the new magnitude is at least half the penultimate ability.

Put $a=(1-b)/2,\ c=(1-3b/4)/2,\ d=(1-b/2)/2$ and $J(s)=s(b-s)/(2b)$. The joint probability of a switch at 1 and a specified first return to the old sign in $T$ is at most $J(z)$, since until returning the magnitude is nondecreasing. Each of $J(z),zL(z),zR(z)$ decreases on $[a,b]$ as $a\ge b/2$.

* **$i=k$.** A return at the first or second tail ballot can suppress two or one observations respectively. The loss is at most $U=J(a)(5b/8+b/2)$.
* **$i=k-1$.** To lose any gain the first two tail ballots must both support the old sign. A third ballot must be present for any loss. The second return ballot confirms and the last two abilities are decreasing. The loss is at most $V=J(a)b/8$.
* **$l=k-2$.** Only two confirmations of the new sign can suppress a ballot. Here $i\le2$, so the current run before the maximum began at magnitude at most $b/2$ and continued at most once, giving $x\le3b/4$. Thus $z\ge c$ and the loss is at most $W=cL(c)$.
* **$l=k-1$.** Here $i=1$, so $x\le b/2$ and $z\ge d$. Immediate confirmation of the switch suppresses at most two ballots. If the first tail voter returns to the old sign, another reversal is necessary to lose any gain, with conditional probability at most half. The loss is at most $Y=dR(d)+J(d)b/4$.
* No other count allows a stop before tail exhaustion.

## Counting sign patterns

Any specified history of $A_j,\ldots,A_k$ in the fresh list has probability at most $2^{j-1}p$. To see this, condition on $P$ in the original list. Its first $j-1$ confirmations have probability at least $2^{1-j}$. Thereafter the unanimous path has at least the fresh magnitude at every step by monotonicity of confirmation, and each confirmation is at least as likely as either fresh sign. Multiply, then average over $P$.

For $j=1$, up to reflection, the four cases admit $1,k-1,k-1,1$ histories because the final pre-maximum ballot supports the old sign. For $j=2$ only the second and third cases occur, each with one history up to reflection. Larger $j$ cannot lose. Thus
$$
H_j-G\le p\,\max\{2[U+(k-1)(V+W)+Y],4(V+W)\}.
$$

| $b$ | $U$ | $V$ | $W$ | $Y$ | Max coefficient | $1/2+b^2/8-b$ |
|---|---:|---:|---:|---:|---:|---:|
| $3/7$ | $9/392$ | $1/392$ | $475/150528$ | $143/25088$ | $2297/25088$ | $37/392$ |
| $5/12$ | $21/1024$ | $7/3072$ | $539/245760$ | $133/40960$ | $\le259/2560$ | $121/1152$ |

Both coefficients are below $G-\beta$. The original upper bound is therefore strictly below $G$. Every comparison used fixed orders.
