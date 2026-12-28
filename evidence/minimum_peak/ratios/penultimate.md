# Excluding positions n−1 and n at ratio 5/3

**Theorem.** Let $n=2k+1$, $k\ge4$, and $M>B$ be the two largest abilities. If $B/M\le3/5$ then every fixed order putting $M$ in one of the last two positions loses strictly to some order putting $M$ by $k+1$.

Use the ballot operator and the first-dissent comparison in `peak_bound/first_dissent.md`. Normalize abilities and public posterior magnitude by $M$. Write $t=M^2$ and use score $(2\rho-1)/M$. At active normalized ability $h$ and input magnitude $u$ the agreeing and dissenting outputs have magnitudes
$$
K(\pm u,h)=\frac{h\pm u}{2\pm tu(h\mp u)}
$$
with probabilities $(h\pm u)(2\pm tu(h\mp u))/(4h)$. Otherwise the voter copies. On an active vote the expected square of the output is
$$
U_h(u)=u^2+\frac{(h^2-u^2)(1-tu^2)^2}{4(1-tu^2)-t^2u^2(h^2-u^2)}.
$$
For $h\le3/5$ this is at least $h^2/4+\kappa u^2$, $\kappa=33/50$, by dropping the subtracted denominator term. Conditional expected magnitude after ability 1 at any $u\le1$ is $(1+u^2)/2$.

## Majority before the strongest

Denote the four largest remaining normalized abilities by $b_1>b_2>b_3>b_4$, and the best early score by $G$. By observing $b_4,b_3,b_2,b_1,1$ before any possible earlier majority,
$$
G\ \ge\ \tfrac12+(b_1^2+\kappa b_2^2+\kappa^2 b_3^2+\kappa^3 b_4^2)/8
\ >\ b_1/2+b_2/4+b_3/8+b_4/8.
$$
The difference decreases in each $b_i\in[0,3/5]$ and is positive at four copies of $3/5$. The right side bounds every reachable magnitude before 1. The larger output of any active vote is at most the arithmetic mean of its input and ability. Iterate $x\mapsto\max(x,(x+h)/2)$, whose result is the maximum over subsequences of the successive means. Those means are bounded above by placing the largest three abilities last in increasing order and bounding every earlier input by $b_4$.

## First dissent

Write the late order $P,A,1,T$ where $A$ has $k$ voters and $T$ has at most one. In applying the first-dissent comparison, use the preceding strict magnitude bound on the all-confirmation event. On any other branch the upper score is the unstopped value of $A_j,\ldots,A_k,1,T$ from zero, where $j$ is the first dissent in $A$. If the list has length at most $k+1$ this is at most $G$. It remains to treat the full unstopped $A,1,D$, $D$ the sole tail voter. Only unanimity through 1 could stop this list before $D$. Let $u$ be the magnitude after unanimous $A$. If $K(u,1)\ge D$, that stop loses nothing. Otherwise $1/2<D\le3/5$ and
$$
u< 2-1/D\le 1/3,\qquad u< (2+2t/9)D-1
$$
by $K(u,1)\ge1/(2-u)$ and $u(1-u)\le2/9$.

The unanimous magnitude also dominates every other output of $A$ by monotonicity of confirmation. Thus both signs at 1 leave magnitudes below $D$. Let $m$ be the posterior second moment after $A$. For $v\le u$,
$$
U_1(v)\le1/4+(3/4-t/6)v^2.
$$
Indeed writing $z=v^2$, the factor $(1-tz)^2/[4(1-tz)-t^2z(1-z)]$ is at most $(1-3tz/4)/4$ by $4(1-t)+3t^2z\ge0$. Hence the late upper score is at most
$$
D/2+[1+(3-2t/3)m]/(8D).
$$

## Losing one observation

Deleting the smaller of the first two members of $A$ preserves at least $16m/31$ of its second moment, meaning the resulting moment is at least $16m/31$. To see this let $g(v)$ be the unstopped final second moment of the common remaining $k-2$ members from magnitude $v$. It increases weakly with $v$ by even convexity. Also $g(v)/v^2$ decreases weakly for $v>0$. Indeed reducing the scale of every ability and input by $r\le1$ weakly increases the second moment in the old units after division by $r^2$. Each active update spreads its two output magnitudes outward from the fixed mean $(a^2+x^2)/(2a)$ for ability $a$ and incoming magnitude $x$ as $t$ decreases. Apply the convex chord inequality to the unstopped continuation and iterate backwards. Restoring the reduced abilities, keeping the reduced input, can only improve the result by observation monotonicity.

Let $h$ be the larger of the two, $a$ the second, $x$ half the first. Dissent gives magnitude at most $h/2$. Copying causes no loss on deletion. In the active case the expectation of $g$ after both ballots divided by $g(h/2)$ is bounded by
$$
1+p\big((2K(x,a)/h)^2-1\big)_+
\le 1+\frac{a+x}{2a}\left(\frac{(a+x)^2}{h^2}-1\right)_+\le31/16.
$$
Here $p$ is agreement probability. Increasing $t$ increases $p$ and decreases $pK^2$. For the last bound the positive part times its prefactor increases with $x$ and $a$ since $(a+x)^3/a$ increases with $a\ge x$. Substitute $a=h,x=h/2$.

Complete this shortened list by $D,1$. If the input to $D$ exceeds $D$ the lower moment bound $D^2/4+\kappa v^2$ still holds by copying. Thus
$$
G\ge 1/2+D^2/8+17m/100
$$
since $\kappa(16/31)>34/100$. This beats the preceding late upper bound because
$$
4D+D^3-4D^2-1>
(3-2t/3-34D/25)\big[(2+2t/9)D-1\big]^2.
$$
Indeed the right side increases with $t\in[0,1]$ by direct differentiation using $0\le(2+2t/9)D-1\le1/3$. At $t=1$ the difference is concave on $[1/2,3/5]$ with endpoint values $5083/48600$ and $1/135$. This proves the theorem, including threshold ties.
