# Strongest third with a high fourth voter

**Theorem.** Fix the prefix $M(x,y,1,w)$ where $M=a_7$, $x\le1/2<y$ and either $w\ge7/8$ or $w\ge27/32$ and $y-w\le1/32$. Let the remaining physical abilities satisfy $0<a_0<b_0<c_0\le M/2$. Among the completions
$$
 A=a_0c_0b_0,\qquad B=b_0c_0a_0,\qquad E=c_0b_0a_0,
$$
at least one of $B,E$ beats $A$ strictly if $a_0$ is informative anywhere live. Otherwise $E$ weakly dominates $A$. [Last-pair sorting](../suffix/README.md) reduces all six completions to $B,E$ for the maximum.

**Limit.** Relaxing the fourth voter to $w>1/2$ fails. On $(1,2,3,4,10,12,14)/28$, order $3564021$ has seven informative voters and beats every other completion of $3564$ by more than $34/10^9$. Order $3456210$ beats $3564021$ by more than $3/1000$. This is a fixed-prefix obstruction only. [Two exact recursions](check.py) check all seven comparisons including the score of $3564021$.

## Histories

Use units of $M$, put $T=M^2$ and $c=c_0/M$, and write
$$
 D_d(z)=2+Tz(d-z),\qquad P_d(z)=\frac{(d+z)D_d(z)}{4d},
 \qquad K_d(z)=\frac{d+z}{D_d(z)}.
$$
All four votes use active formulas since $x/2<y$, the maximum magnitude after two is $5/8$ and after three is $13/16$. Reflect the first vote to plus. Put
$$
 v=K_y(x/2),\quad m=K_y(-x/2),\quad
 u=K_1(v),\quad s=K_1(m),\quad d=K_1(-m).
$$
We have $v>m>0$, $u>s>d$ and $s\le3/4$.

| History | Magnitude in units of $c_0$ | Probability |
|---|---|---|
| $+++-$ | $h=K_w(-u)/c$ | $p_h=P_y(x/2)P_1(v)P_w(-u)$ |
| $+--+$ | $r=K_w(-s)/c$ | $p_r=P_y(-x/2)P_1(m)P_w(-s)$ |
| $+-+-$ | $R=K_w(-d)/c$ | $p_R=P_y(-x/2)P_1(-m)P_w(-d)$ |
| $++--$ | $J=K_w(K_1(-v))/c$ | |

Thus $h<r<R$. The first history favors the 3–1 trailer, the other three are ties, and every remaining live history favors the 3–1 leader. At $J$ all suffix voters copy. Indeed $z=K_1(-v)\ge(3/8)/(2-65T/64)$, so $z(2-27T/32)\ge5/16$ and $K_w(z)\ge K_{27/32}(z)\ge1/2$.

From now on use units of $c_0$, $a=a_0/c_0,\ b=b_0/c_0,\ t=c_0^2\le1/4$. We have $c\le1/2$ and $T\ge4t$. When $w\ge7/8$, substituting $u\le13/16,\ s\le3/4$ at $w=7/8$ in the dissent updates gives the following lower bounds, even with $351$ and $624$ in place of $325$ and $575$ respectively.
$$
 h\ge \frac{1/16}{1-325t/128},\qquad r\ge\frac{1/8}{1-575t/256}.
$$
For $27/32\le w\le7/8$ and $y\le w+1/32$, use $s\le1/2+(w+1/32)/4$ and $u\le1/2+(w+1/32)/4+1/16$. Substituting either upper bound $b(w)$ into $(w-b(w))/(2-Tb(w)(w+b(w)))$ gives an increasing function, since its positive numerator increases and its denominator decreases. At $w=27/32$ the respective upper bounds for $s,u$ are $23/32,25/32$, giving the displayed coefficients.

## Weighted comparison

Use the [same conditional differences and coefficient](../q4suffix/README.md) $U,W,\lambda_l$, and [copy loss](../q4suffix/copy.md) $L$ with twelve equal bins instead of six. Thus $U=(V(B)-V(A))/(b-a)$ and $W=(V(E)-V(A))/(1-a)$, where $V$ denotes conditional correctness divided by $c_0$. By [spacing](../suffix_all/README.md) assume $(b-a)/(1-a)<8/15$. If $r\ge a$, all tied histories copy in the first vote of $A$. Then [suffix sorting](../suffix/README.md) gives the conclusion, strictly if $a$ is informative on any 3–1 history.

Assume $r<a$ and use the same $S=U+\lambda_r W$ on every history. The [three interval bounds](bounds.md) provide nonnegative functions $F,G$ with $G$ decreasing weakly and $G(l)\le(1-l)/4$.
1. At $h$ we have $U+\lambda_h W>F(h)$, so $S>F(h)$ since $\lambda_r\ge\lambda_h$ and $W\ge0$.
2. At either informative tie $l$ we have $U+\lambda_l W+G(l)>\max(G(l)/2,L(l))$.
3. The masses satisfy
$$
 p_h F(h)\ge p_r G(r)+(p_R-p_r)_+\frac{(1-R)_+}{8}.
$$

If $R<a$, then $U(R)>0$ and $\lambda_r\le\lambda_R$ yield $S(R)>-G(R)/2$. If $R\ge a$, the [copy estimate](../q4suffix/copy.md) gives $S(R)\ge-L(r)$ and $S(R)\ge-(1-R)_+/8$ directly from $q\le(1-R)_+/2$. Hence up to mass $p_r$ the loss at $R$ is bounded by $\max(G(r)/2,L(r))$ per unit mass, and any excess costs at most $(1-R)_+/8$. The three bounds imply $p_hS(h)+p_rS(r)+p_RS(R)>0$. Other histories contribute nonnegatively by [leader dominance](../suffix_all/README.md). This proves a strict improvement by a fixed alternative.
