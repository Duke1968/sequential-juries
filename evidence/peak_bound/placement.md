# Placing the smaller voters

In the [auxiliary problem](model.md) write $\lambda=3/4$. The stopped score of
$$
w=q_1,q_2,q_3,\underbrace{1,\ldots,1}_{H},Z
$$
exceeds the **unstopped** score of any different ordering of these types by more than
$$
2^{-14}\lambda^H\epsilon^2 .
$$
Voters of ability one are interchangeable here. We first compare without stopping, then bound the cost of stopping $w$.

## 1. The intermediate voter follows all highs

Write $x$ for magnitude, $D=1-x^2$, $J=1-x^4$. The unit ballot maps $x$ to $(1\pm x)/2$ with those same probabilities. Expansion gives
$$
K_1 D=\lambda D,\qquad K_1 J=5D/8+5J/16.
$$
Ignore the three $q_i$ initially. Inserting $Z$ before the last unit ballot gains at most $\lambda^{H-1}/128$. Indeed the final unit ballot yields $1-D/2$ in expectation. If $Z$ follows $j<H$ units it decreases the expected $D$ by at most $Z^2\lambda^j/4$ since $(Z^2-x^2)_+\le Z^2D$.

With $Z$ last, the extra gain given magnitude $x$ two units earlier is $(J-D)/64$. Only confirmation then dissent can put the magnitude below $Z$. The probability is $(1-x^2)/8$, the resulting magnitude $(1-x)/4$, and the gain $x^2/8$. Hence for $H\ge2$
$$
F_H(x)=K_1^H K_Z|\cdot|(x)=
1-\lambda^{H-2}\left[\frac{165}{448}D
-\frac{(5/12)^{H-2}}{64}\left(J-\frac{10}{7}D\right)\right].
$$
At zero the advantage of terminal $Z$ over any earlier placement, divided by $\lambda^H$, is at least $(1-8(5/12)^{H-2})/672$.

To restore the three tiny ballots, measure deficit $1-\mathbb E x_{\rm final}$ in units $\lambda^H$. Starting at zero, this equals the composition, in voting order, of the operators
$$
Tf(x)=\frac{K_1(Df)(x)}{\lambda D(x)}
=\sum_{\pm}\frac{3\pm x}{6}f((1\pm x)/2),\qquad
B_hf(x)=\frac{K_h(Df)(x)}{D(x)}
$$
applied to $f(x)=1/(1+x)$. Use continuous extension at one. All operators contract the sup norm weakly since $K_hD\le D$. The Lipschitz constant under $T$ grows by at most $1/2+1/6$. On inputs of norm and Lipschitz constant at most one, $B_Z$ has Lipschitz constant at most six. Indeed on $[0,Z]$ its numerator has Lipschitz constant at most $4+(1+1/2)/2$, $D\ge15/16$, $|D'|\le1/2$, and the ratio joins the input continuously at $Z$.

Each tiny ballot moves magnitude by at most $\epsilon$ and reduces the mass of its operator by at most $\epsilon^2/[4(1-\epsilon^2)]$. Deleting them from last to first changes each normalized deficit by at most $21\epsilon$. Thus $Z$ before any high loses by more than $2^{-10}\lambda^H$.

## 2. Tiny ballots after any high have negligible value

Assume $Z$ follows all highs. Before $Z$, weight each history after $j$ highs by $D(x)/\lambda^j$ times its probability. These weights evolve by $T,B_h$ above and have total mass at most one. For $L=\min(j,48)$ any specified string of the last $L$ high branches has weighted mass at most $(2/3)^L$. The maps $x\mapsto(1\pm x)/2$ divide $[0,1]$ into distinct dyadic image intervals of length $2^{-L}$, one per string. Intervening tiny ballots enlarge each by at most $3\epsilon$ on each side.

* For $j\ge1$, the event $x\le\epsilon$ is impossible if $j<46$. Without tiny moves the output from zero is an odd multiple of $2^{-j}$. Otherwise at most 12 image intervals can contribute.
* For $j=H$, at most 12 image intervals can contribute to $|x-Z|\le2\epsilon$.

Each event has ordinary probability below $2^{-22}\lambda^j$, since $D\ge1/2$ there and $24(2/3)^{46}<2^{-22}$.

Delete tiny ballots after $Z$ from last to first. They can matter only if $Z$ outputs magnitude at most $\epsilon$. This requires an input within $2\epsilon$ of $Z$ and a dissent of conditional probability at most $\epsilon/Z$. The extra gain is at most $\epsilon$.

Delete the remaining tiny ballots after the first high, again from last to first. With $r$ highs remaining, the loss at a deleted ballot of ability $h$ is at most
$$
\lambda^r(h^2-x^2)_+/(8Z).
$$
Indeed $\lambda^r x^2/(2Z)-F_r(x)$ is even convex. For $r=0$ this follows from the gain formula. Induct using $K_1x^2=1/4+\lambda x^2$ and preservation of even convexity by $K_1$ since $y f(y)$ is convex for $y\ge0$ when $f$ is even convex. Apply Jensen to the signed posterior. The bound follows from the second-moment gain. Using the preceding probability estimates with $j=H-r$, all deletions together lose less than $2^{-18}\lambda^H\epsilon^2$.

## 3. The opening must increase

Among tiny ballots before the first high, exactly the successive records are active. After a record $h$ the magnitude is between $3h/8$ and $h$, and all smaller abilities are at most $h/4$. Nonrecords copy. Any incomplete sequence of records loses at least
$$
(15/64)\lambda^2 q_1^2>2^{-11}\epsilon^2
$$
in second moment compared with the complete increasing prefix. Insert a missing record in sorted order. The incoming magnitude is at most one quarter of its ability, and each later record multiplies the gain by $\lambda$. Repeat as necessary.

The difference in fourth moments is at most $\epsilon^4$. Thus the formula for $F_H$ gives a gain exceeding $2^{-13}\lambda^H\epsilon^2$ before the negligible deletion losses. Only $w$ has the complete increasing prefix with $Z$ last.

## 4. Restoring majority stopping

Condition on the three opening votes of $w$. A stop before $Z$ uses $\ell\ge H-78$ high votes with at most 78 opposing the winner. For each winning sign and length, the number of opposing high votes is fixed by the opening tally. There are at most $2\cdot79\binom{H}{78}$ stopped strings. On every high branch of probability $y$ the new magnitude is $y$ and
$$
y(1-y)=(1-x^2)/4\le(1-x)/2.
$$
Thus its full string probability times the remaining possible gain is at most $2^{-\ell}$. Summing costs less than $2^{86}\binom{H}{78}2^{-H}<2^{-15}\lambda^H\epsilon^2$. Indeed $\binom{H}{78}\le(3H/78)^{78}$ by the binomial theorem applied to $(1+78/H)^H\le e^{78}$. At $H=1076$ the bound is below $42^{78}<2^{421}$, and $(3/2)^{1076}>2^{623}$ since $(3/2)^{12}>2^7$. Here $86+421+15+96=618<623$. The ratio decreases thereafter because $(1+1/H)^{78}\le\exp(78/H)<3/2$. This proves the claimed gap.

[Next, separate the high voters.](derivative.md)
