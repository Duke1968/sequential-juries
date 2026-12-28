# A first-dissent certificate with a tail regret bound

Let $M$ and $B$ be the strongest and second strongest abilities and $\beta=B/M$.
An order for a strict profile with strongest at position $n-t$ loses strictly to some order with strongest by position $k+1$ whenever $\beta$ is at most the corresponding entry (entries in thousandths).

| $n$ | $t=0$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 9  |500|500|500|500|
| 11 |500|500|500|496|444|
| 13 |500|500|500|471|417|387|
| 15 |500|500|500|453|398|374|361|

The finite inequalities use integer arithmetic in `regret.cpp`. Run from this directory with

~~~sh
c++ -std=c++20 -O2 -ftrapv -fsanitize=undefined -fno-sanitize-recover=all -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" regret.cpp -o regret
./regret
~~~

Omit the SDK include option outside macOS. An independent `python3 independent.py` check uses arbitrary-precision arithmetic, exact branch weights, binomial counts by run length, and a second bound on the weighted sum described below. This uses the ballot and unstopped convexity lemmas of $\,\texttt{peak_bound/first_dissent.md}$. No candidate order characterization enters.

## Conditioning and loss

Use scores $(2\rho-1)/M$. Let $G$ be the largest early score, at least $1/2+\beta^2/8$ by opening $B,M$ and submartingale optional sampling. Each majority verdict equals the final posterior sign since the last vote determines both. Thus one can evaluate any order by its expected absolute posterior bias at stopping divided by $M$.

Write the late order $P,A,M,T$ with $|A|=k$, $|T|=t$ and $|P|=k-t$. Condition after $P$, orienting the last sign positively. Let $p$ be the conditional probability all of $A$ confirm that sign and $y$ the final magnitude on that branch in units of $B$. Let $q_j$ be the probability that the first contrary ballot in $A$ occurs at $j$. Extend voting past majority. As in the first-dissent comparison, stopping after $A$ on all confirmations and otherwise at the end is no earlier than the original stopping time. The first contrary ballot gives bias magnitude at most $A_j/2$. Hence the conditional late score is at most
\[
 p\beta y+\sum_j q_j H_j ,
\]
where $H_j$ is the unstopped fresh score of $A_j,\ldots,A_k,M,T$ from zero. Convexity gives $H_1\ge\cdots\ge H_k$. If $H_j-G\le p C_j$, let $c_j=\min_{i\le j} C_i$ with $C_j\ge0$. As $\sum_{i\le j} q_i\le1-2^{-j}$, summation by parts bounds the excess over $G$ by
\[
 p\left(\beta y-1/2-\beta^2/8+\sum_j 2^{-j} c_j\right).
\]
For $\beta\le b\le1/2$, the expression $\beta y-\beta^2/8$ need **not** increase with $\beta$ for tiny $y$. In that region we may increase $y$ to $1/8$ throughout the positive term, since $b/4\le 1/8$.

## Grid bounds for the tail

Use $N=128,S=2^{22}$. The integer array M[r][i][l][x] divided by $S$ bounds expected loss (units $B$) from stopping at quota versus observing all $r$ remaining tail ballots. Counts $i,l$ refer to current posterior favorite and opposite. Magnitude $u$ in $B$ units is at least $x/N$. For $u\ge1$ all copy. Array entries take the maximum with the next cell to cover larger magnitudes.

At quota the bound is
\[
 1-u-\tfrac12(3/4)^{r-1}(1-u^2),\quad r\ge1.
\]
It decreases on $[0,1]$. Replace every remaining ability by $B$ using monotonicity of unstopped value. At input magnitude $u<1$ both **magnitudes** lie in $[(1-u)/2,(1+u)/2]$. The confirming output is at most $(1+u)/2$, the dissenting output at least $(1-u)/2$, and the former dominates the latter since $2-B^2(1+u^2)>0$. Their mean is $(1+u^2)/2$. The chord of the square on that interval therefore bounds their second moment by $(1+3u^2)/4$. This bound also holds on copying at $u=1$. Iterate the second-moment inequality for $r-1$ votes, use the mean formula for the final vote and subtract $u$. The code rounds the subtracted term down. Zero ballots or impossibility of reaching quota strictly before exhaustion costs zero.

Otherwise a copy increments $i$ without changing magnitude. For active ability $v$ in $B$ units and $u<v$ the children have magnitudes
\[
 a=(u+v)/(2+B^2u(v-u)),\qquad e=(v-u)/(2-B^2u(v+u)).
\]
Dissent has probability $(v-u)(2-B^2u(v+u))/(4v)$. In cells $Nu\in[x,x+1]$, $Nv\in[h,h+1]$, $h\ge x$, use $B^2\le1/4$. Confirmation magnitude increases in $u,v$ and exceeds $u$ (differentiate the formula), so a lower bound on $Na$ is $\max(x,4N^2(x+h)/(8N^2+x(h-x)))$. Also $Ne\ge\max(0,h-x-1)/2$. Round down and use the two children $(i+1,l),(l+1,i)$. The dissent probability is between
\[
 \frac{(h-x-1)_+}{2h}\left(1-\frac{(x+1)(h+x+2)}{8N^2}\right)
 \quad\text{and}\quad
 \frac{h+1-x}{2(h+1)}
\]
with zero lower bound at $h=0$. Round outward in units $1/S$ and maximize the affine expectation at one endpoint. This proves the array bounds by induction.

## Computing the $C_j$

Complete each fresh list arbitrarily to a full early order. No quota can be attained before $M$. The loss against $H_j$ is at most the tail regret through $T$ since appending ballots cannot decrease stopped expected magnitude.

Fix the cell $y\in[(Y-1)/N,Y/N]$ of the original confirmation path. For a fresh pre-$M$ word of length $k+1-j$, let $i$ count its last sign and $l$ the other, and let $m$ be its final run length. Its normalized pre-$M$ magnitude $w$ is at most $\min(Y/N,1-2^{-m})$. Indeed the original all-confirmations path dominates each fresh path in magnitude by monotonicity of the confirming update, with contrary update no larger. A first or reversing ballot gives magnitude at most $1/2$, and confirmation gives at most $(1+u)/2$ including copies.

If $M$ confirms, all later ballots copy, since $M/2\ge B$. If $M$ dissents, its new magnitude $s$ in $B$ units satisfies $s\ge(1-\beta w)/(2\beta)$ and the dissent probability is at most $(1-\beta w)/2\le\beta s$. Thus a bound on the word's conditional loss in $M$ units is
\[
 b^2 F/(NS),\qquad
 F=\max_{z\le x<N}(x+1)\,\mathrm{M}[t][l+1][i][x],
 \quad z=\left\lfloor\frac N2(1/b-\min(Y/N,1-2^{-m}))\right\rfloor
\]
with empty maximum zero.

Each word's probability divided by $p$ is at most $2^{j-1}$. Each original confirmation probability dominates the corresponding fresh prescribed probability because the former starts at larger magnitude and confirmation probability increases with magnitude. The omitted $j-1$ factors each exceed or equal $1/2$. Also the sum of these ratios is $1/p$. A confirmation reaching magnitude $u$ has probability at least $\max(1/2,u)$ by the ballot formula, and its parent magnitude is at least $2u-1$. Thus
\[
 p\ge\prod_{r=0}^{k-1}\max(1/2,1-2^r(1-(Y-1)/N)).
\]
Round the reciprocal upper bound for $1/p$ upward to units $1/S$. Sort $F$ decreasingly and allocate this total budget to each successively up to the cap $2^{j-1}$. The resulting weighted sum times $b^2/(NS)$ is $C_j$ by the elementary exchange inequality.

The Python verifier counts $2\binom{k-j-m}{i-m}$ words with final run $m<k+1-j$ and final-sign count $i$, or two constant words when $m=k+1-j$. It uses exact probability bounds in the grid recursion and takes the minimum over prices $d\in\{0\}\cup\{F\}$ of
\[
 d\,(\text{upper bound on }1/p)+2^{j-1}\sum_{\text{words}}(F-d)_+ .
\]
Each such expression bounds the weighted sum directly by separating the price and the positive excess.

Each verifier checks $\sum_j 2^{-j}c_j < 1/2+b^2/8-b\max(Y/N,1/8)$ after clearing denominators for every $Y=1,\ldots,N$. All cells therefore give strict exclusion. This leaves the larger-ratio region open.

