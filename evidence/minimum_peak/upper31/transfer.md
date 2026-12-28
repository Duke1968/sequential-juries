# Stability of the 31-voter counterexample

Keep the [notation and profile](README.md). The [integer certificate](certificate.md) compares every type word in the reduced problem.

**Raising one high.** At the target type word the distance to any clipping threshold before a vote, and to zero at any reached terminal, is at least $1/B=2^{-30}$. On a fixed path, altering one unit ability by $0\le t\le\eta$ changes all later means by at most $t$. All branch decisions used to define activity are therefore unchanged. Path probabilities are products of at most 21 factors, with terminal magnitude as one additional factor. Each factor is at most two, each first and second derivative at most 64 by the active formulas and $h\ge5/64$. There are at most $2^{21}$ paths. The product rule bounds the total second derivative by $2^{21}22^2 64^2 2^{22}<2^{66}$. Thus Taylor errors are below $2^{66}\eta^2$ per order. Raising the high in position 17 gains more than $2^{-13}\eta-2^{67}\eta^2$ relative to raising any high by position 16.

For any type word, coupling matched signs bounds the absolute score change from this increase by $2^{16}\eta$. The clipped active probability is separately 16-Lipschitz in $x,h$ on $h\ge5/64$. On a matched branch the posterior is separately 1-Lipschitz, using the continuous extension
$$
(x+sh+\operatorname{sgn}(x)(|x|-h)_+)/2
$$
for sign $s$ at zero scale. Thus the probability of any mismatch is at most $21\cdot32\eta$ and matched terminal magnitudes differ by at most $\eta$. These estimates include equality at a clipping boundary. The score is bounded by two. The gap over other type words remains above $10^{-10}-2^{17}\eta$.

**Real abilities and fillers.** Keep all posterior updates, but postpone stopping to a quota among the 20 nonfillers, or exhaustion of all 31 ballots. This gives an upper bound on each competitor by the submartingale property of absolute posterior. In the witness all fillers are last. Its true score is at least its score stopped at the nonfiller quota or exhaustion of the 20 nonfillers, again by the submartingale inequality. On deletion of fillers an early strongest voter remains early.

In the original model, integration at cut $-x/h$ gives active sign probability and updated normalized posterior
$$
p_s=(1+sx/h)L_s/4,\quad x'_s=(x+sh)/L_s,\quad L_s=2+\eta^2x(sh-x).
$$
Active outputs lie in $[-h,h]$ since $L_s\ge 1+s x/h$ for the output of sign $s$ (equivalently $(h-sx)(1+\eta^2 s x h)\ge0$). Hence $|x|,h\le2$. In this region the scale term changes either update by at most $32\eta^2$ from zero scale. Inactive voters copy exactly. A filler changes the mean by at most $24\eta^2$. The additional nonfiller perturbations are at most $15\eta^2$ each. Coupling nonfiller signs as above, the running discrepancy of matched means is at most $2^{12}\eta^2$ and the probability of any mismatch is at most $21(32+16(2^{12}+15))\eta^2$. Thus the score error on either side is below $2^{24}\eta^2$, including the possible filler ballots.

Consequently the witness beats every early order by more than $2^{-14}\eta$ in normalized score. Multiplying by $\eta/2$ yields the stated strict reliability gap.
