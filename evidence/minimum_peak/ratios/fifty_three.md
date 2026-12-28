# Nine voters with second strength up to 53% of the strongest

**Theorem.** Every optimal order places the strongest by position five if $\beta=B/M\le b=53/100$. Here $M>B>C$ are the three largest abilities. This certificate extends the [tail regret argument](regret.md) and uses its notation throughout.

## A lower bound using three voters

Let $t=|T|$, $L=8-t$, $c=C/B$, and $y$ denote the old all-confirmations magnitude in $B$ units after $L$ voters. One must have
\[
 y\le(1+c(1-2^{-(L-1)}))/2\le1-2^{-L}.
\]
Indeed a ballot of normalized strength $a$ maps any magnitude $u$ to at most $f_a(u)=\max(u,(u+a)/2)$, a nondecreasing function. Upper-bound all the strengths but one by $c$ and one by $1$. Moving $1$ to the end increases the bound because $f_c(f_1(u))\le f_1(f_c(u))$. This follows by separating copying, with difference $(1-c)/4$ when both updates are active in both orders.

Take $N=256$, $S=2^{22}$ and cell $(Y-1)/N\le y\le Y/N$. Hence
\[
 s=\left(\frac{((Y-1)/N-1/2)_+}{1-2^{-(7-t)}}\right)^2\le c^2/4.
\]
Open $C,B,M$. Before $B$ let $u=c/2$. From the two branch formulas, the expected squared magnitude immediately after $B$, in $B$ units, equals
\[
 u^2+\frac{(1-u^2)(1-B^2u^2)^2}{4(1-B^2u^2)-B^4u^2(1-u^2)}
 \ge \frac14+\frac{27}{40}s .
\]
For this inequality discard the subtracted denominator term and use $B^2\le 3/10$. Voter $M$ is active, giving $G\ge1/2+\beta^2(1/8+27s/80)$. With $\widehat y=\max(Y/N,1/4)$ the function $1/2+\beta^2(1/8+27s/80)-\beta\widehat y$ decreases for $0\le\beta\le b$ because $s\le1/4$.

## Residual loss after a confirmation

Compute the [tail array](regret.md) with $B^2\le3/10$ in place of $1/4$ in both the confirmation-magnitude and dissent-probability lower bounds. All other array arguments remain unchanged.

For a fresh word with pre-$M$ magnitude $w$ in $B$ units, put $v=\beta w$. A confirmation gives magnitude in $B$ units
\[
 \frac{1+v}{\beta(2+M^2v(1-v))}
 \ge\frac{1+v/2}{2\beta}.
\]
Consequently it can permit any loss only if $v<4b-2$. Then the confirmation probability is at most $1/2+3v/4\le3b-1$, by expanding the ballot formula, and the magnitude on dissent is at least $(1-v)/(2\beta)\ge(3-4b)/(2b)$.

For the word's counts $i,l$ and cutoff $z$ from the previous proof, write
\[
 F(d)=\max_{d\le x<N}(x+1)\,\mathrm M[t][l+1][i][x],\quad
 E=\left\lceil\frac{(3b-1)N}{b}\,\mathrm M[t][i+1][l][\lfloor N/(2b)\rfloor]\right\rceil.
\]
The conditional loss is bounded in $M$ units by $b^2/(NS)$ times
\[
 \max\{F(z),\; F(\max(z,\lfloor N(3-4b)/(2b)\rfloor))+E\}.
\]
The first term covers the case of copying after confirmation. The second bounds both branches when confirmation may allow further information. It includes the case in which $M$ attains the quota.

## Weights and exact replay

Put $d_j=\max(1/2,1-2^{4-j}(1-(Y-1)/N))$ and $P_j=\prod_{r=1}^j d_r$, $P_0=1$. Each $d_j$ lower-bounds the respective old confirmation probability conditional on all previous confirmations, as proved in the original argument. Thus a word's probability divided by $p$ is at most $1/P_{j-1}$ and their sum is at most $1/P_4$. Use these two caps with the new word values to compute $C_j$ exactly as in the original proof. Since $\sum_{i\le j}q_i\le1-P_j$, summation by parts with $c_j=\min_{i\le j}C_i$ gives the sufficient test
\[
 \sum_{j=1}^4 P_{j-1}(1-d_j)c_j
 < 1/2+b^2(1/8+27s/80)-b\widehat y.
\]
Both verifiers establish this inequality for all $0\le t\le3$ and $1\le Y\le N(1-2^{-L})$. The integer implementation rounds both caps upward to units $1/S$, and uses 128-bit intermediates in the last test. The Python verifier uses exact fractions for the caps and branch weights, counts runs by binomial coefficients, and uses the alternative price bound.

~~~sh
python3 fifty_three.py
c++ -std=c++20 -O3 -ftrapv -fsanitize=undefined -fno-sanitize-recover=all -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" fifty_three.cpp -o fifty_three
./fifty_three
~~~

Omit the SDK option outside macOS. The domain above $53/100$ remains open for this test.

