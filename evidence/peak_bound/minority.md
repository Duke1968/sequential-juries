# A strict comparison with every early position

Use the [minority distribution and notation](derivative.md). Define the autocorrelations
$$
A_d=\sum_{i\ge0}p_i p_{i+d}\quad(d\ge0).
$$
We need only
$$
A_0>0.34,\qquad A_1>0.07,\qquad \sum_{d\ge2}A_d<0.26.
$$
In fact, the all-equal-sign paths give
$$
p_0=\prod_{i=2}^\infty(1-2^{-i})\ge
(3/4)(7/8)(15/16)(1-1/16)>0.57.
$$
For exactly one minority ballot, count just the paths with a sole negative at position one or two, and their reflections. The lower bound is
$$
p_1\ge \tfrac14\cdot\tfrac58(1-\tfrac38)
       +\tfrac14\cdot\tfrac38(1-\tfrac58)>0.13.
$$
For instance, after $-,+,+$ the mean is $5/8$ and after $+,-,+$ it is $3/8$. On further positive votes the conditional chance of the first dissent halves each step, so summing the hazards bounds the probability of a later dissent by the current distance from one. Now use $A_0\ge p_0^2+p_1^2$, $A_1\ge p_0p_1$ and $A_0+2\sum_{d\ge1}A_d=1$.

## Coefficients

Let $c_t=\sum_{b=0}^3\beta_b 2^{t-b}\mathbf1_{t\le b}$. Expanding the expectation in the [finite approximation](derivative.md) and collecting equal absolute differences of the two minority counts gives
$$
S_j=\mathbb E u_{m+b-j}
=c_j A_0+\sum_{d\ge1}(c_{j+d}+c_{j-d})A_d .
$$
For $t\le0$, $c_t=2^t c_0$. For $t>3$, $c_t=0$. The four values $c_0,c_1,c_2,c_3$ in units $1/32768$ are respectively $14259,18006,13756,5256$.

The following are conservative lower bounds on the coefficients of $S_1-S_j$.

| $j$ | $A_0$ | $A_1$ | Each $A_d$, $d\ge2$ |
|---|---:|---:|---:|
| 0 | 0.11 | 0.08 | −0.16 |
| −1 | 0.33 | 0.30 | −0.35 |
| $\le-2$ | 0.44 | 0.58 | −0.58 |

For rows zero and minus one, substitute the four values through $d=4$. All later differences are nonnegative. For $j\le-2$, the coefficients of $S_j$ at $d=0,1$ are largest for $j=-2$. For $d\ge2$ they are at most $c_1+c_0/16<0.58$.

Consequently $S_1-S_j>0.001$ in each row, and $S_1>0.54\cdot0.34$. The error bound $2^{-12}$ and the remote-position estimate imply
$$
\boxed{g_1-g_j>2^{-12}\quad\text{for every high position }Q+j\le Q.}
$$

[Next, transfer the inequality to strictly increasing abilities.](transfer.md)
