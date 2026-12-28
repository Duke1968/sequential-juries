# Nine voters, reduction from eighth to seventh

Use strongest-normalized abilities, $t=M^2$, normalized posterior magnitude $v$, and tally $m$ facing the posterior favorite as in [the rotation proof](../late9/proof.md). The old last four are $b,c,1,e$. Keep the first five fixed and use
\[
 d,1,\max(a,e),\min(a,e),\quad d=\max(b,c),\ a=\min(b,c).
\]
**This never loses if $\min(b,c)\le3/8$, with all other strengths unrestricted.** Also valid when $(b,c)$ satisfies any row below. The caps below also permit unrestricted $e$ and arbitrary first five ballots.

| $b-c$ at least | $c$ at most |
|---:|---:|
|1/32|5/8|
|1/16|11/16|
|1/8|3/4|

After putting the last pair in decreasing order, this applies to a strongest ninth voter too. These are staged weak comparisons. To obtain an early optimizer one still needs to handle positions six and seven.

There is a strict obstruction outside these cases. At $M=99/100$ and the ordered normalized profile
\[
 (36,3,17,84,40,73,96,100,11)/100
\]
the displayed order beats all 23 other permutations keeping the first five fixed, by more than $0.000258$ in unnormalized expected terminal bias magnitude. [Exact arithmetic](obstruct.py) verifies that changing the prefix can improve on it, so this concerns only the reduction.

## Notation

A ballot of strength $h$ at $0\le x<h$ has probabilities $p_h(x),q_h(x)$ and magnitudes $K_h(x),L_h(x)$ of confirmation and dissent,
\[
 D_\pm=2\pm t x(h\mp x),\quad
 p_h=(h+x)D_+/(4h),\quad q_h=(h-x)D_-/(4h),
 \quad K_h=(h+x)/D_+,\quad L_h=(h-x)/D_-.
\]
At copying use $(p,q,K,L)=(1,0,x,0)$. Put $g_h(x)=(h-x)_+^2/(2h)$ and $F_h(x)=x+g_h(x)$. Use expected terminal normalized magnitude. Conditional gains are nonnegative. Whenever the leader needs one more vote, adjacent inversions may be sorted by [the consecutive-vote comparison](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader). That proves both exchanges at $m=\pm3$ after five votes, including the initial swap if $c>b$. Completed majorities do not change. The only live cases left are $m=\pm1$. The magnitude is at most $7/8$ at $m=1$ and $3/4$ at $m=-1$, because the final run has length at most three or two.

For the last three let $A(x),B(x)$ be the values of $c,1,e$ at margins 0,2 respectively. Define
\[
 H(u)=q_1(u)g_e(L_1(u)),\qquad
 U_c(x)=\frac{(c^2-x^2)(1-tx^2)^2}{4(1-tx^2)-t^2x^2(c^2-x^2)}
\]
for $x<c$, extending $U$ by zero at copying. With $p,q,K,L$ for the $c$ ballot at $x$, write $V=(1+x^2+U_c(x))/2$. Expanding the three-vote trees gives
\[
 A=V+pH(K)+qH(L),\qquad
 B=V-pg_1(K)+q p_1(L)g_e(K_1(L)).
\]
Indeed $U_c$ is the second moment increase at $c$.

## Case $b\ge c$

Let $\Delta_0,\Delta_2$ be the changes from $c,1,e$ to $1,\max(c,e),\min(c,e)$ at margins 0,2. Sorting gives $\Delta_2\ge0$. For $x\ge c$, $\Delta_0(x)\ge0$ since the old $c$ copies and the new second voter is at least $e$, so the new order earns at least $F_1(x)+H(x)=A(x)$.

Let $P,Q,X,Y$ denote the sixth ballot at $v$ with strength $b$. At $m=1$ the change is $P\Delta_2(X)+Q\Delta_0(Y)$. At $m=-1$ interchange the two subscripts. Copies are covered because $v\ge b\ge c$. [adjacent.cpp](adjacent.cpp) tests $m=1$ even for arbitrary $b$ when $c\le29/32$, and $m=-1$ on the three table regions, intersecting each box with the lower bound on $b-c$ before testing. It uses $U_c(x)\le(c^2-x^2)(1-3tx^2/4)/4$ on active inputs. To see this, set $z=tx^2$ and cross-multiply. The needed residual is $z[1-tc^2+3tz(c^2-x^2)/4]\ge0$. For margin two the old value is $F_c+q[g_1(L)+p_1(L)g_e(K_1(L))]$, and $F_1-F_c$ decreases in $x,c$. The new value follows by the same ballot recursion with the sorted pair.

For $m=-1$ and $c\le3/8$, only $X<c$ needs attention. For $0\le x<c$,
\[
 -\Delta_0(x)\le A(x)-F_1(x)-H(x)
 \le(c-x)\big[(1+c)/8+1/(27c)\big].
\]
Indeed $U_c/2\le(c-x)(c+x)/8$. Also $H'(u)\le q_1(u)|L'_1(u)|\le(1-u)/4$ by differentiation, $K-x\le(c-x)/2$, and $H(u)\le(1-u)(1+u)^2/16\le 2/27$. Apply these to $p[H(K)-H(x)]$ and $q[H(L)-H(x)]$, respectively. At fixed $v$, $X$ increases and $P$ decreases with $b$, hence
\[
 (c-X)P/Q\le (c-K_c(v))p_c(v)/q_c(v)
   =\frac{(c+v)(1+tcv)}{2-tv(c+v)}
   \le c(1+c^2)/(1-c^2).
\]
Here $v\le X<c$. Since $Y\le X$, mode 0 of the checker suffices. It verifies
\[
 \Delta_2(y)>\frac{1+c^2}{1-c^2}\left(\frac{c(1+c)}8+\frac1{27}\right)
 \quad (0\le y,c\le3/8).
\]

## Case $b<c$ with $b\le3/8$

The new order is at least as good as $c,1,e,b$ by last-pair sorting. The latter earns at least $A(v)$ for either incoming margin $\pm1$. Couple the votes of $c,1,e$ with the tied three-vote process. After $c$ the four-vote process has margin 0 or 2. It always observes 1 and always observes $e$ if 1 dissents. It stops no earlier than the coupled process. If the old $b$ copies at $m=-1$, the old value is $A(v)$. If it copies at $m=1$, the old value is $B(v)$, also dominated by coupling. A confirming $c$ would already end the old process. Following a dissenting $c$, the new process has margin zero and will observe both 1 and $e$.

It remains to consider $v<b$. At $m=1$ the required test is
\[
 A(v)\ge P B(X)+Q A(Y).
\]
At $m=-1$ the old value is $P A(X)+Q B(Y)$. By the mean value theorem a sufficient test is
\[
 A(v)-B(Y)\ge R\sup_{v\le s\le X}A'(s),\qquad
 R=\frac{P(X-v)}{Q}=\frac{(b+v)(1-tv^2)}{2-tv(b+v)}.
\]
[opposed.cpp](opposed.cpp) checks both inequalities for $c\ge1/8$. With $w=1-ts^2$, $r=c^2-s^2$, the derivative of $U_c$ with respect to $s^2$ is
\[
 \frac{w[(tr)^2(1+ts^2)-4w^2-4trw]}{(4w-t^2s^2r)^2}\le -w/4
\]
since $tr\le w$. Differentiate the mixture in $A$ using $p'_h=(2+t(h^2-3x^2))/(4h)$ and the positive magnitudes $K'_h, -L'_h=(2-2th^2+t(h\pm x)^2)/D_\pm^2$ respectively. The constant $1/2$ cancels.

For $c<1/8$ we have $1/2\le A\le1/2+c^2/2+2/27$ on $[0,c]$. Also $B(x)\le F_c(x)+5q_c(x)/8\le c/2+5/16\le3/8$ there, by $K_1\ge1/2$ and convexity of $F_c(x)+5(c-x)/(16c)$. This proves the first test since $P\ge1/2$. For the second, $R\le b$ since $(b-v)(1-tv(b+v))\ge0$. We have $|H'|\le3/8$, $|K'_c|,|L'_c|\le1$, $p'_c\le3/(4c)$ and $0\le L_c\le K_c\le c$. Thus $A'\le c+9/32+3/8<1$, as required.

## Reproduction

Run **sh run.sh** here. [Output](run.out) records the obstruction, the lower bound on margin two, the aligned margin test, three opposite-margin regions and two unequal-order tests. The integer programs use $2^{-18}$ ticks and the [same ballot enclosures](../late9/proof.md) with outward rounding. The second program uses interval products and quotients with directed signed rounding. Its $A'$ interval encloses all points between the input and the confirmation child. Inactive subboxes can be discarded. Both traversals split closed intervals at an integer midpoint, abort on failed guards, and compile with signed overflow traps. The region claims depend on these finite traversals.

[Optional diagnostics](crosscheck.py) verify seven symbolic identities and 1,800 exact conditional comparisons using SymPy and direct signed posterior recursion. [Output](crosscheck.out) is separate from the deterministic proof.

