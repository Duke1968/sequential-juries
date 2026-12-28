# Strongest fifth forces a strong fourth voter

**Theorem.** Divide by $M=a_7$ and set $t=M^2$. Write $h=\max(z,b)$ and $g=\min(z,b)$. The fixed change
$$
 (x,y,z,b,1,c,d)\longrightarrow (x,y,h,1,\operatorname{desc}(g,c,d))
$$
strictly improves majority correctness whenever
$$
 b\le 9/16\qquad\text{or}\qquad (b\le3/4\ \text{and}\ z\le3/8).
$$
Consequently even a tied optimum with the strongest fifth must have $b>9/16$ and either $z>3/8$ or $b>3/4$.

This proof uses a separate integer certificate. It supersedes the earlier [partial threshold](../seven_fifth/README.md). In its rotation obstruction the new comparison changes the third voter and sends $0125643$ to $0156432$.

**Scope.** The [exact checker](check.py) also verifies an obstruction outside these ranges. With abilities $(1,10,270,690,700,780,1000)/10000$, all voters in $0145632$ are informative. This order beats the displayed rotation $0156432$ by more than $1/10000$, while $0146532$ improves on the incumbent by more than $1/10000$. Thus a further extension may need to choose which voter acts third.

## The second-moment cost

Use expected final normalized posterior magnitude as score. Correctness is $(1+M\,\mathrm{score})/2$. By the [last-pair lemma](../suffix/README.md) take $c\ge d$. A voter $j$ adds $G_j(v)=(j-v)_+^2/(2j)$ at magnitude $v$. With $q=v^2$, let $F_j(q)$ be the expected squared magnitude after that voter. For $v\le j$, the [update formulas](../seven_latest/certificate.md) give
$$
 F_j(q)=q+\frac{(j^2-q)(1-tq)^2}{4(1-tq)-t^2q(j^2-q)}.
$$
The denominator is between $4(1-tq)^2$ and $4(1-tq)$, since $4-3tq-tj^2\ge0$. Therefore
$$
 \frac{j^2+(3-tj^2)q}{4}\ \le\ F_j(q)\ \le\ \frac{j^2+3q}{4}.
$$
For $v\ge j$ we have $F_j(q)=q$.

Condition on input $u$ after the common pair. Let $V$ be the next magnitude if $z$ acts. A strongest ballot asked at magnitude $v$ gives expected magnitude $(1+v^2)/2$. If the incumbent always asked the strongest, its score advantage through that ballot over the rival through four would be
$$
 L=\tfrac12\left(\mathbb E F_b(V^2)-F_h(u^2)\right).
$$
We claim $L\le3g^2/32$.

* If $u\ge z$, the first of these two voters copies and $L=0$.
* If $u<z\le b$, then $V\le z$ and the moment bounds twice give
$$
 2L\le \frac{3z^2+(4tb^2-3)u^2}{16}\le\frac{3z^2}{16}
$$
since $b\le3/4$.
* If $u<z$ and $b\le z$, then
$$
 L\le\frac18\mathbb E(b^2-V^2)_+
 \le\frac{b^2}{8}\left(1-\frac{\mathbb E V^2}{z^2}\right)
 \le\frac{3b^2}{32}.
$$
Here $V\le z$ and $\mathbb E V^2\ge z^2/4$. The first inequality also applies at $u\ge z\ge b$.

## Stopping and the conditional comparison

The signed margin $m$ toward the posterior favorite changes to $1+im$ on relative sign $i=\pm1$. After two votes it equals two on agreement and zero on a split. Denote the probability of agreement by $P$. In the agreement branch $u\le3/4$ and $P\ge\max(1/2,u)$. Indeed if $y$ is active then $P/u=(2+t(x/2)(y-x/2))^2/(4y)\ge1$. For copying $P=1$. On a split $u\le1/2$.

Let $S$ be the expected gain of the strongest suppressed by an early stop, and $C,N$ the incumbent and rival gains after the strongest, counting only live histories. Then the exact improvement is
$$
 S-L-C+N.
$$
Only the incumbent can stop before the strongest. This happens precisely on confirmation twice from $m=2$. There $S$ is the product of the two confirmation probabilities and $G_1$ at the resulting magnitude. On that same path $C=0$.

For each chart the [verifier](verify.cpp) establishes this improvement strictly above $H(1-p)/p$ on agreement with $p=\max(1/2,u)$, and strictly above $-H$ on a split. Thus the overall improvement exceeds $H(P/p-1)\ge0$ using the agreement value of $p$. This reasoning also covers a deterministic opening pair.

## Integer calculation

Let $D=2^{24}$ and $[r]=\lfloor Dr\rfloor/D$. Start $c,d,t\in[0,1]$, tighten $d\le c$ and use the two ranges of $u$ above. Bisect a longest weighted side in $(u,z,b,c,d,t)$ using weights $(3,3,2,6,3,1)$ and shared midpoints. Each final pair of columns gives the nonempty visits and maximum depth.

| $z$ | $b$ | $H$ | Agreement | Split |
|---|---|---|---:|---:|
| $[0,9/16]$ | $[0,9/16]$ | $1/32$ | 30,173 / 27 | 529,427 / 30 |
| $[9/16,3/4]$ | $[0,9/16]$ | $63/2048$ | 51,017 / 25 | 276,583 / 28 |
| $[3/4,1]$ | $[0,1/2]$ | $[1/56]$ | 55,225 / 25 | 454,501 / 27 |
| $[3/4,1]$ | $[1/2,9/16]$ | $[1/48]$ | 32,541 / 21 | 628,355 / 28 |
| $[0,3/8]$ | $[9/16,3/4]$ | $[1/40]$ | 11,101 / 22 | 378,715 / 26 |

The code bounds $L$ by the best applicable moment bound above, retaining the weighted positive parts for $z\ge b$. It subtracts the upper bounds on $L,C$ from a lower bound on $S$ and adds a lower bound on $N$ if needed. Evaluate $G_j$ and posterior updates with outward rounding, replacing the input by its minimum with $j$ for the active formulas. On confirmation retain any larger incoming magnitude. Copies have probability one. Each weighted average takes the more adverse endpoint of the probability. The [shared recursion](../seven_latest/verify.cpp) stops at $k+|m|\ge8$ after $k$ votes. The sorted tail in the rival consists of $\max(g,c),\min(\max(g,d),c),\min(g,d)$.

The integer traversal is part of the proof. The independent Python checks cover the moment inequality and exact scores via gains and joint likelihoods.

```sh
c++ -std=c++17 -O3 -ftrapv n7/seven_halffifth/verify.cpp -o /tmp/seven_halffifth
/tmp/seven_halffifth
python3 -B -m n7.seven_halffifth.check
```
