# Six necessary orders and a failed reversal

Use rank $j$ for $a_{j+1}$ and $B_6$ for the optimum through six voters at quota four. For each row the [likelihood audit](sharp.py) integrates both states for all 720 fixed orders and obtains the indicated unique winner.

| Unique order | Increasing abilities |
|---|---|
| $235641$ | $(8,9,13,14,15,16)/25$ |
| $245631$ | $(6,87,90,92,96,97)/1100$ |
| $345621$ | $(6,7,10,11,12,13)/19$ |
| $346521$ | $(12,24,83,91,94,100)/1000$ |
| $356421$ | $(13,14,104,105,106,118)/1237$ |
| $456321$ | $(5,6,1076,1077,1088,1367)/4222$ |

Each row therefore forces the same relative order of the six strongest in every seven-voter optimum for all sufficiently small $a_1>0$, by the [one-weak-voter theorem](../single/README.md).

**Sharpness.** The [representative theorem](../six_positions/seven.md) proves that these six rows suffice. In particular, the eight-order conjecture holds whenever some optimum has a copier. On each row, insert ability $10^{-10}$ below the other six. The [paired scans](../six_positions/copiers.py) find $B_7=B_6$ and the indicated relative order of ranks $1,\ldots,6$ in every optimum. Thus six fixed permutations are necessary even if copier placement is unrestricted.

## No spacing condition alone sorts the final two after $3465$

**Proposition.** For arbitrarily large $a_3/a_2$, $346512$ can beat $346521$ strictly. The same strict ordering can hold after appending rank 0.

Work in physical units. Let $K(v,b)=(b+v)/(2+v(b-v))$ and let $P(v,b)=(b+v)(2+v(b-v))/(4b)$. Fix $0<x<y<M/2<1/2$. Put
$$
 u=K(-x/2,y),\quad v=K(x/2,y),\quad
 l=K(u,M),\quad s=K(-u,M),\quad m=K(v,M).
$$
Here $s<M/2<l<m<3M/4$. Choose
$$
 0<d<\min\{x,l/2,(l-s)/2,6(m-l)\},\qquad
 0<c<d/3,\qquad w=l+c/2 .
$$
The increasing abilities are $c,d,x,y,w,M$. Compare the orders $(x,y,M,w,c,d)$ and $(x,y,M,w,d,c)$.

Reflect the first ballot to plus. On $+++$, $w<m$ copies and stops the vote. Every other live fourth-ballot confirmation has magnitude at least $w/2>d$. A fourth-ballot dissent following a third-ballot dissent has magnitude at least $(w-s)/2>d$ since $K(-v,M)<s$. On all such live histories both remaining voters copy. The only remaining history is $+--+$, a tie with
$$
 r=K(-l,w)=\frac{c/2}{2-l(w+l)}<c.
$$
The denominator exceeds $1/2$ because $l<3/4$ and $w<1$. On this tie voting $d$ first forces $c$ to copy since $K(-r,d)\ge(d-r)/2>c$. Voting $c$ first leaves $d$ active on both branches. The expected correctness after $d$ from magnitude $b<d$ is $1/2+(d^2+b^2)/(4d)$. Thus the **unconditional** advantage of $346512$ equals
$$
 P(-x/2,y)P(u,M)P(-l,w)
 \frac{(c^2-r^2)(1-r^2)^2}
 {4d\left((2-r^2)^2-c^2r^2\right)}>0
$$
by the [one-step second moment](../moment/README.md#1-one-observation). A seventh voter of ability below $c$ copies whenever needed in either order, as all live final magnitudes exceed $c$. Sending $c$ to zero proves the claim.

This is a local obstruction. At $(c,d,x,y,w,M)=(1,10,70,106,113,200)/227$ both orders lose to $345621$. The [exact check](tail.py) also tests the formula at ratios through $4^{24}$.
