# Certificate for the nine-voter counterexample

[Verifier](verify.py). Represent a live history by posterior bias $n/d$ and unconditional mass $wd/l$. Start at $(0,1,1,1)$. At ability $a/b$, the voter chooses $+$ when $s>-bn/(ad)$. A threshold endpoint has zero probability.

If $b|n|\ge ad$, copy the bias sign and preserve the four integers. Otherwise for $e=\pm1$ put $u=ad+ebn$ and $D=2bd^2+en(ad-ebn)$. Integrating $(1\pm as/b)/2$ gives

$$
\Pr(e\mid h)=\frac{uD}{4abd^3},\quad
v_e=\frac{eud}{D},\quad
(n',d',w',l')=(eud,D,wu,4abd^2l).
$$

When sign $r$ attains five votes, its correct joint mass is $w(d+rn)/(2l)$ in the current state. Round each terminal mass down in units $10^{-18}$ and sum the integers to $H$. At most $2\sum_{i=0}^4\binom{4+i}4=252$ leaves occur. Hence
$$
H\le10^{18}\rho<H+252.
$$

The enumeration agrees word-for-word with permutations of ranks 1 through 8 followed by 0, using zero-based digits. Among the 40,319 words excluding 356784210, the largest $H+252$ is $780942748997215880$. Independent rational integration gives

$$
\lfloor 10^{18}\rho(356784210)\rfloor=780942789312455385,
\qquad
\lfloor 10^{18}\rho(356784021)\rfloor=780942864086276911.
$$

Thus the second word beats every admissible weakest-last order. The unrestricted run tests every permutation, including both initial signs. Neither comparison assumes any structural conjecture.

**Persistence.** Every order's reliability is continuous in the interior. For positive history mass the clipped signal threshold is continuous. At zero mass every child mass tends to zero. Induct over the finite vote tree. Since only finitely many orders compete, strict separation persists throughout an open neighborhood of this profile.
