# Ballot normalization

Use the [profile and notation](README.md). The equiprobable states are $\pm1$. Signals are conditionally independent with densities $(1\pm a s)/2$ on $[-1,1]$. Under a fixed order each public binary vote names the posterior favorite. Let $\eta x$ denote the public posterior mean of the state, initially zero. A voter's true ability is $\eta h$.

At $|x|<h$, integrate at signal cut $-x/h$ and use Bayes' rule. Ballot $e\in\{-1,1\}$ has probability and updated normalized posterior
$$
D_e=2+\eta^2 x(eh-x),\quad
p_e=\frac{(h+ex)D_e}{4h},\quad x_e=\frac{x+eh}{D_e}.
$$
If $|x|\ge h$ the voter copies the current sign and the posterior stays fixed. At equality, the contrary ballot has probability zero. Each positive-mass vote agrees with the sign of its updated mean. The mean is a martingale. Its magnitude cannot exceed the largest normalized ability observed, since the positive update increases from zero to $h$ over $[-h,h]$ and the negative update follows by reflection.

At majority the decisive vote agrees with the updated posterior, so the normalized score is
$$
W=\frac{2\rho-1}{\eta}=\mathbb E |x_{\rm stop}|.
$$
Extending observation past a stopping time cannot decrease this expectation, by conditional Jensen.

## Auxiliary problem

Delete the fillers, keep the original quota $Q$, and stop at quota or exhaustion, scoring the final absolute mean. Set $\eta^2=0$ **in the update formulas** and initially use high abilities all equal to one. This defines an auxiliary martingale independently of any zero-ability tie convention. Write $K_h$ for its one-vote expectation operator. For an active ballot
$$
p_e=(1+ex/h)/2,\qquad x_e=(x+eh)/2.
$$
The gain in expected magnitude is $(h-|x|)_+^2/(2h)$. The gain in second moment is $(h^2-x^2)_+/4$. Both formulas include copying.

[Next, place the smaller voters.](placement.md)
