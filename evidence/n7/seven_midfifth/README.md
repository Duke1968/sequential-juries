# Middle fourth ability, substantial opening agreement

**Theorem.** In units of $M=a_7$, write $t=M^2$. If the opening agreement magnitude satisfies $u\ge1/4$, the change
$$
 (x,y,z,b,1,c,d)\ \longrightarrow\ (x,y,z,1,\operatorname{desc}(b,c,d))
$$
strictly improves correctness for $9/16\le b\le3/4$ and $z\ge3/8$. Sort $c\ge d$ by the [last-pair lemma](../suffix/README.md). This leaves the rival unchanged and can only improve the incumbent.

Use the [one-vote formulas](../seven_latest/certificate.md) with
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(h+v)/D(v,h),\quad
 P(v,h)=(h+v)D(v,h)/(4h),\quad G_h(v)=(h-v)_+^2/(2h).
$$
At active magnitude $v$, signs $\pm$ have mass $P(\pm v,h)$ and output magnitude $K(\pm v,h)$. A copy leaves the magnitude unchanged. Let $\Delta_m(v)$ be the gain in expected final normalized magnitude, divided by $1-b$, conditional on three votes and signed margin $m$ toward the favorite. Multiplying the mean of $\Delta$ by $(1-b)M/2$ gives the gain in reliability.

## Two conditional bounds

For $0\le v\le3/4$ the [conditional certificate](conditional.cpp) gives
$$
 1000\Delta_1(v)>Bv^2-A,\qquad 1000\Delta_{-1}(v)>-C.
$$

| $16b$ | $A$ | $B$ | $C$ | Visits for $1$ | Visits for $-1$ |
|---|---:|---:|---:|---:|---:|
| $[9,10]$ | 106 | 188 | 112 | 295,367 | 241,591 |
| $[10,11]$ | 120 | 200 | 126 | 1,082,927 | 558,005 |
| $[11,12]$ | 128 | 180 | 140 | 6,498,143 | 1,532,895 |

When $v\ge b$, the [copying argument](../seven_fifth/certificate.md) gives nonnegative change and both right sides are negative. On the active side put $q=v^2$. The incumbent's advantage through the strongest, before the two tails, is
$$
 L=\frac{(b^2-q)(1-tq)^2}{2[4(1-tq)-t^2q(b^2-q)]}
 \le \frac{b^2-q}{8}(1-3tq/4).
$$
Indeed $t(b^2-q)\le1-tq$, so the factor in the numerator divided by the bracket is at most $(1-tq)/(4-tq)\le(1-3tq/4)/4$. Compare the remaining stopped gains using the [earlier recursion](../seven_fifth/verify.cpp).

On a box the upper bound on $L$ uses $b_H,t_L$. The sum of that expression and the required undivided threshold is decreasing in $q$. Its derivative is at most
$$
 -(1-3b_H^2/4)/8+(1-b_L)B/1000<0
$$
in each row. Hence one may use $q_L$ for both. The code subtracts the downward-rounded saving $3t_L q_L(b_H^2-q_L)/32$ from the earlier upper bound.

## Opening histories

On an opening split the magnitude before vote three is at most $1/2$. After this vote the margin is one, the magnitude $V$ is at most $3/4$ and $\mathbb E V^2\ge z^2/4$ by the [second-moment bound](../seven_halffifth/README.md), also valid for copies. The split change therefore exceeds $-(A-Bz^2/4)/1000$.

On agreement let $p=\max(1/2,u)$, a lower bound for the true agreement probability by the [opening calculation](../seven_fifth/README.md). The [lead comparison](lead.md) certifies that the change on this branch is strictly greater than
$$
 \frac{1-p}{p}\frac{A-Bz^2/4}{1000}.
$$
The cost is positive, so the combined improvement is strict. This argument also works when the second voter always copies.
