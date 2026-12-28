# A weak fourth voter after the strongest

**Full theorem.** Every optimum with the strongest voter third puts an ability strictly above half the strongest fourth. The [copier argument](copier.md) extends the following result to all ties. Replay that part alone with `sh n7/seven_thirdlow/run.sh copier`.

**Seven informative voters.** If a maximizing order uses all seven voters informatively and puts the strongest third, its fourth voter has ability strictly greater than half the strongest ability. This holds for tied maximizers too. A voter is informative if there exists a positive-probability live history at which that ballot uses its signal.

**Proof.** Divide abilities and posterior magnitudes by $M=a_7$. Write the order as $(x,y,1,w,c,d,e)$ and put $t=M^2$. For $-h<v<h$ set
$$
 K(v,h)=\frac{h+v}{2+tv(h-v)},\qquad
 P(v,h)=\frac{(h+v)(2+tv(h-v))}{4h}.
$$
An active vote at magnitude $v\ge0$ confirms with probability $P(v,h)$, dissents otherwise and leaves magnitude $K(v,h)$ or $K(-v,h)$. At $v\ge h$ it copies. Suppose $w\le1/2$.

1. The [position theorem](../third_halves/README.md) gives $\max(x,y,c,d)>2/3$, since [last-pair sorting](../suffix/README.md) forces $d>e$. The [spacing result](../suffix_all/README.md) requires $15e<7c+8d$ if $c<e<d$.
2. Informativeness forces $y>x/2$. After two votes the largest magnitude is $U=K(x/2,y)\le3/4$. The third necessarily observes. Dissent following agreement minimizes the new magnitude at $s=K(-U,1)\ge(1-U)/2\ge1/8$. Hence $w>s$. Confirmation leaves at least $1/2$, so $w$ then copies. On unanimity it decides the election.
3. Use score $(\rho-1/2)/M$. To bound the remaining gain after vote three, condition on agreement or a split and on both signs at vote three. After confirmation on a split, voter four copies and leaves a lead of two. After third dissent the favorite's lead is $-1$ following agreement and $+1$ following a split. Add the live fourth gain and apply the [last-three bounds](suffix.md) after both signs at vote four. On each third dissent also use the [unrestricted gain](../early_two/README.md), evaluated at the smallest possible input magnitude and scale with upper ability endpoints for $w,c,d,e$. Take the smaller upper estimate. All conditioning here evaluates one fixed order.
4. Test the [insertion comparisons](gains.md) against this bound, adding gains after the strongest for each rival by the same lead rule. For a decreasing final triple the verifier can also compare with $w,x,y,1,c,d,e$ by a squared-moment argument.
5. Directly compare the incumbent with prefixes $345621$, $346521$, $245631$ in zero-based rank notation. As in the [stopped-score proof](../six_positions/bounds.md), these give lower bounds since the final gain is nonnegative. For an upper bound on the incumbent, allow all votes at the upper abilities and lower scale and deduct a lower bound on the unasked gains on unanimity at four. Use the original abilities and scale for that deduction. The probability through the fourth vote is just the probability of the two confirmations after vote one.

The [interval proof](coverage.md) verifies a strictly better fixed order on each box. This contradiction excludes even a tie. All interval and inherited polynomial checks are computational dependencies.

**Representatives.** In the presence of a copier the [six-word reduction](../six_positions/seven.md) supplies representatives ending in rank 0. If the strongest is third in such a winning six-list its fourth voter already exceeds $1/2$ by the [six-vote result](../six_wtail/README.md). A slot expansion is still necessary for all ties.
