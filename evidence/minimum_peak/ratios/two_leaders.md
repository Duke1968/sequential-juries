# Two isolated leaders at every odd size

**Theorem.** Let $M>B>C$ be the three largest abilities at $n=2k+1$. If $5C\le B$, every optimal order places $M$ by $k+1$.

Normalize by $B$. Write $m=M/B>1$, $h=1/5$, $t=B^2$. Every other ability is at most $h$. Let $G$ be the best early score $(2\rho-1)/B$. Opening with $1,m$ gives
$$G\ge m/2+1/(8m)\ge5/8.$$
The argument extends the [seven-voter comparison](../../n7/twostrong/README.md) using a first dissent. Only the [ballot and convexity lemma](../../peak_bound/first_dissent.md) is needed.

For active ability $a$ at magnitude $x$, confirmation leaves magnitude $(a+x)/(2+tx(a-x))\le(a+x)/2$. Reversal has probability at most $(a-x)/(2a)$ and leaves magnitude at least $(a-x)/2$. Expected magnitude is $(a^2+x^2)/(2a)$. Copies leave the magnitude unchanged. Thus from $x\le h$ all weak voters between the leaders copy. After $1,m$ all weak voters also copy, because the input to $m$ is at most $(1+h)/2$ and its smaller output is at least $(1-h)/4=h$.

## A conditional comparison

At every $0\le x\le h$, observing $1,m$ gives at least as much expected magnitude as observing $m,1$ and any number of weak voters, without stopping.

After $m$ let $v$ be the magnitude. If $v<1$, put $r=(1-v)/2$. Only reversal by voter 1 permits further gain, at most $r(h-r)_+$ in expectation since weak votes cannot carry the magnitude past $h$ from below. Voter 1 and its successors therefore add at most $(1-v)^2/2+h^2/4$. At $v\ge1$ the gain is zero.

For $m\ge2+h$ voter 1 copies. For $2\le m\le2+h$, $v\ge9/10$, so the gain is at most $3/200$. In either case the gain is strictly below $(1/4-h^2)/(2m)$. The opening $1,m$ from zero therefore strictly beats this entire reverse list even from $x$.

For $1<m<2$, let $s=x^2$ and denote the expected square after ability $\sqrt z$ by
$$
H_z=s+\frac{(z-s)(1-ts)^2}{4(1-ts)-t^2s(z-s)}.
$$
Summing the two active branches proves this identity. Since $tz\le1$, $R=t^2s(z-s)/(4(1-ts))\le ts/4$. Hence
$$
4\partial_z H_z=(1-ts)/(1-R)^2\le1,\qquad H_1\le(1+3s)/4.
$$
In units $2m$ times the excess score above $m/2$, the forward pair gives $H_1$. The reverse pair gives at most $m+mH_{m^2}-m^2$ since $v\le(1+v^2)/2$ also bounds copying. Their difference is at least
$$
(m-1)[m(3-m)/4-H_1]\ge (m-1)(1-3h^2)/4.
$$
On an active second ballot $r\ge h-(m-1)/4$, so the weak continuation adds at most $2mr(h-r)_+\le mh(m-1)/2$ in these units. The coefficient is at most $1/5<11/50$. This proves the comparison.

## The late order

**Voter 1 before $m$.** Condition just before the $k$ ballots immediately preceding $m$, orienting the last observed vote positively. Reveal these $k$ ballots even across a stop. On all confirmations a majority already exists, and the magnitude is at most $(1+h)/2<G$. Otherwise reveal all remaining ballots. This delayed rule upper-bounds the original score by the submartingale property of the absolute posterior. At first dissent the magnitude is at most half the dissenter's ability. Starting afresh with that voter, then retaining all ballots through $m$, gives at least this conditional continuation by unstopped convexity. It uses at most $k+1$ voters and all later voters would copy, even if voter 1 was dropped. Each such fixed list gives a lower bound for $G$.

**Voter $m$ before 1.** For $m\ge2$ the uniform comparison with the opening $1,m$ already bounds the entire late order strictly. For $1<m<2$, use the last $k-1$ weak ballots immediately before $m$. The prefix is nonempty even for $k=1$. Reveal this block. On a first dissent observe all remaining ballots. The same restart argument now uses at most $k-1$ weak voters, and the conditional comparison permits appending $1,m$ in this order. Hence each first-dissent continuation is bounded by $G$.

On all confirmations the current favorite has at least $k$ votes. Reveal $m$. Stop on confirmation, since the quota must have been reached, and otherwise observe all remaining ballots. This is again a delayed stopping rule. Given magnitude $x\le h$ before $m$, put $z=m-x$. Reversal has probability at most $z/(2m)$ and leaves magnitude at least $z/2$. Consequently the expected score on the all-confirmation branch, in units $2m$ above baseline $m/2$, is at most
$$
x^2+\frac z2(1-z/2)^2+zh^2/4
\le h^2+4/27+h^2/2<1/4.
$$
The maximum of $z(1-z/2)^2/2$ on $[0,2]$ occurs at $2/3$. Thus this branch scores strictly below $G$. All-confirmation events have positive probability in both cases, proving strict exclusion.
