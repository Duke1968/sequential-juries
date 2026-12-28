# From six types to 27 distinct voters

Use the [profile and score](README.md). The [integer checks](certificate.md) establish the gap between type words and the derivative gap within the winning word.

## Mark one unit voter

Work first at zero scale. Increase the ability of $S$ from 1 to $1+t$, $0\le t\le\eta$. The exact tree verifies strict separation from every threshold and terminal zero on the winning word at $t=0$. Its posterior magnitudes and abilities are multiples of $2^{-37}$, giving at least this clearance. On matched paths every subsequent mean shifts by at most $t$. The tested branches therefore remain fixed.

A path contributes the product of at most 27 ballot probabilities and one terminal magnitude. Each factor is at most two. Its first and second derivatives in $t$ are bounded by 16. The changed ballot has unchanged incoming mean and denominator $1+t$, and all subsequent means are affine with slope at most one. All normalized abilities exceed $1/8$. There are at most $2^{27}$ terminal paths, so the second derivative of the total score is bounded by
$$2^{27}28^2\,16^2\,2^{28}<2^{74}.$$
Thus marking position 15 instead of any of 7–14 gains more than $2^{-12}\eta-2^{75}\eta^2$.

For arbitrary words couple ballots with a common uniform variable until the signs first differ. At zero scale the clipped positive probability is separately 4-Lipschitz in $x,h$ on $h\ge1/8$. On a matched sign the posterior update is separately 1-Lipschitz via the continuous extension
$$
(x+sh+\operatorname{sgn}(x)(|x|-h)_+)/2.
$$
The extension agrees on positive-probability branches. The mean discrepancy stays at most $\eta$, and the probability of any mismatch is at most $27\cdot8\eta$. Scores are bounded by two. Each word's score changes by less than $2^{10}\eta$. The gap over other type words therefore remains above $9\cdot10^{-9}-2^{11}\eta$.

## Restore the other voters and the signal scale

In the true model integration at signal cut $-x/h$ gives on active histories
$$
L_s=2+\eta^2x(sh-x),\qquad p_s=(1+sx/h)L_s/4,\qquad x_s'=(x+sh)/L_s.
$$
Each positive-mass vote has the sign of its updated posterior. At equality the exceptional signal is null. For active ballots $h L_s-(h+sx)=(h-sx)(1+\eta^2s x h)\ge0$, so $|x_s'|\le h$. Copies preserve $x$. All inputs and abilities thus have magnitude at most two.

The scale correction changes either active probability or posterior by less than $32\eta^2$ at fixed inputs. The remaining ability perturbations are at most $12\eta^2$ per voter. Under the same coupling the discrepancy of matched posteriors stays below $27(32+12)\eta^2<2^{11}\eta^2$. The probability of any mismatch is bounded by
$$27[32+4(2^{11}+12)]\eta^2.$$
Thus the change of normalized score for either order is below $2^{21}\eta^2$. Matched signs give identical stopping times, and mismatched paths require only the uniform payoff bound.

Both gaps after these errors exceed $2^{-14}\eta$. Multiplication by $\eta/2$ proves the strict reliability gap above $2^{-271}$.
