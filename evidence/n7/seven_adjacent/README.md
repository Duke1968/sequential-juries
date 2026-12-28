# Two restrictions on a strongest second

**Theorem.** Write an optimal order as $(x,1,z,w,c,d,e)$ in units of $M=a_7$, with $t=M^2$. Then $x>1/4$ and $\min(x,z,w)<5/6$. This strict exclusion includes co-maximizers.

By the [six-observation result](../six_positions/README.md) a strongest second requires seven informative voters. Thus $d>e$ by the [last-pair lemma](../suffix/README.md). Write $K(r,h)=(h+r)/(2+tr(h-r))$ and $U=K(x/2,1)$. The [third-voter](../seven_deep/README.md) and [middle-voter](../seven_deep/middle.md) results imply
$$
 z>U+1/16,\quad w>K(-U,z),\quad
 \max(z,w)>5/6,\quad \max(w,c,d)>3/8.
$$
If $c<e<d$, the [spacing condition](../suffix_all/README.md) also gives $15e<7c+8d$.

Suppose $x\le1/4$ or $\min(x,z,w)\ge5/6$. On every surviving box the [verifier](verify.cpp) proves one of two strict improvements.

* Bound the incumbent from above and a fixed rival from below using the [direct comparisons](../seven_deep/README.md). The rivals use zero-based rank prefixes $3456$, $345621$, $346521$, $245631$. Completing any prefix cannot decrease correctness.
* Exchange the second and third voters. Both orders have active votes two and three on every positive-mass history. Compare their expected absolute normalized posteriors at majority, dividing the difference by $1-z>0$. The factor converting the undivided difference to correctness is $M/2$.

See [exchange derivation](secants.md) and [coverage](coverage.md). The proof uses computer-assisted interval arithmetic and exact polynomial inequalities. It does not require the exchange to improve the order at points covered by the first test.
