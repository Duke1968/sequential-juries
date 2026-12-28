# Transferring the strict inequality

Use the [stated profile](README.md) and normalized [score](model.md). We first work without fillers and at zero scale in the update, preserving the true quota. Raise one unit ability to $1+\eta$, leaving all other unit voters tied.

## 1. A quantitative perturbation

In any type order every incoming magnitude at a high voter is strictly below one before the perturbation. More precisely, during the first $i$ ballots the distance to one is at least $2^{-i}$, by the affine update and copying. Moving one unit ability by $t\in[0,\eta]$ changes each later posterior on a fixed path by at most $t$ as long as earlier signs still occur. This follows by writing the signed update for a prescribed sign as the affine active formula clipped to copying, with the zero-probability branch extended continuously. Explicitly,
$$
x'_e=(x+eh+\operatorname{sgn}(x)(|x|-h)_+)/2.
$$
Thus unit ballots stay active. In the winning type word all ballots after the perturbation are unit voters up to terminal $Z$. Every branch mean is affine in $t$ with slope at most one in absolute value. Its sign at a majority is fixed since the decisive unit ballot is active. The terminal $Z$ payoff has first derivative bounded by one and derivative Lipschitz constant four.

Let $E=2^{n+6}n^2\eta^2$. In the winning word, changing the high voter at $Q+j$ changes the score by $\eta g_j$ with error at most $E$. Indeed each path probability is a product of at most $n$ factors of magnitude at most one. Their first and second derivatives in $t$ have magnitudes at most two, from $(1+ex/h)/2$. The product rule, including the terminal payoff, bounds the second derivative on each smooth piece by $32n^2$. First derivatives are continuous across $Z$ thresholds. Sum the Taylor errors over at most $2^n$ terminal paths.

For an arbitrary other word, the score changes by at most $2^{120}n\eta$. Couple identical signs until the first discrepancy. At ability $h\ge2^{-52}$ the clipped positive probability changes by at most $2^{105}\eta$ from shifting the mean by $\eta$ or the raised ability by $\eta$. The mean difference on matched paths is at most $\eta$, and the scores are bounded by two. This bound applies equally to the witness.

By [placement](placement.md) and [derivative comparison](minority.md), every reduced order with the raised voter by $Q$ loses to the witness. If the types differ the unperturbed gap is above $2^{-14}\lambda^H\epsilon^2$. If they agree the perturbed gap is above $2^{-12}\eta-2E$.

## 2. Fillers and positive scale

Now use the actual abilities. In any order ignore filler votes **only in the tally**, continuing until $Q$ nonfiller votes agree or the full list ends. Keep every posterior update. This is a later stopping time, so it gives an upper bound. In the witness, all fillers are last. If quota has not been met after all nonfillers, the true and relaxed terminal magnitudes differ by at most $2n^2\eta^2$, since each filler moves the normalized mean by at most twice its normalized ability.

Compare this relaxed process to the raised, reduced order above. Couple nonfiller signs by common uniforms until they differ. Each actual nonfiller ability in normalized units differs from its reduced value by at most $n\eta^2$. On $|x|,h\le2$, changing the scale term from zero to $\eta^2$ changes an active probability or active output by at most $32\eta^2$ directly from the ballot formulas. The extended zero-scale update above is 1-Lipschitz separately in each variable. Thus on matched paths the mean discrepancy is at most $8n^2\eta^2$ for $n\ge2{,}001$, including fillers. The clipped zero-scale probability is separately $2^{104}$-Lipschitz for nonfillers, by differentiating on the active region and using continuity at the cutoffs. The probability of any discrepancy is at most $2^{110}n^3\eta^2$. With scores bounded by two, a bound for each comparison, including the witness's final fillers, is
$$
E'=2^{115}n^3\eta^2 .
$$

Deleting fillers can only move the strongest voter earlier. Thus every actual order with that voter by $Q$ is covered. Since $H<n$, $\lambda>1/2$, $\epsilon=2^{-48}$ and $\eta=2^{-n^2}$,
$$
2^{-14}\lambda^H\epsilon^2-2^{121}n\eta-2E'>2^{-14}\eta,
\qquad 2^{-12}\eta-2E-2E'>2^{-14}\eta .
$$
These follow immediately using $n\le2^n$. Finally multiply the normalized gap by $\eta/2$ to obtain the [claimed reliability bound](README.md). All abilities are positive, distinct and below one, and every comparison uses a fixed witness.
