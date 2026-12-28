# Convexity for two successively stronger votes

[Earlier calculation](../six_thirdw/convexity.md) and [independent verifier](ordered_moment.py). Work in physical units. Let $B=b^2\le C=c^2<1$ and $s=\sqrt{X/B}$ where $X$ is the squared input. For $0\le s<1$, evaluate the two signs at $u=s,-s$. Set
$$
 h=2+Bu(1-u),\quad a=h^2,\quad j=B(1+u)^2.
$$
The probability is $(1+u)h/4$. The new squared magnitude is $j/a\le B$. Thus the next vote uses the active moment formula, with numerator
$[jD+(Ca-j)(a-j)^2]/a$ and denominator $D=(2a-j)^2-Caj$. This denominator is positive by $j/a\le B\le C<1$.

Write the combined expectation as $P/(4Q)$ with $Q=D(s)D(-s)$. Both polynomials are even. Substitute $B=Cz$ first, differentiate in the signed variable $s$, then convert to $r=s^2$. For $L=P'Q-PQ'$,
$$
 \partial_r^2 E=\frac{s(L'Q-2LQ')-LQ}{16s^3Q^3}.
$$
The numerator divides exactly by $s^3$. The quotient is even, so the singularity at zero is removable. On the unit cube $(r,z,C)$ the scaled Bernstein tensor has size $22\times25\times27$. Exact integer matrix multiplication gives **11,970 positive and 2,880 zero entries**. In each coordinate the matrix entry for degree $n$, output index $j$, input $k\le j$ is $\binom{n-k}{j-k}$. The positive binomial factors suppressed by this convention preserve signs.

Jensen at the second ballot bounds this expectation below by $F_c(F_b(X))$ with equality at zero. Its initial slope is thus at least $m_bm_c$ by the [single-vote result](moment.md). At $X=B$ the two-ballot map joins $F_c$ from above, since $F_b(X)\ge X$ and $F_c$ is increasing. This preserves convexity, including copying. Normalizing by $M$ rescales both arguments and values by $M^2$ and leaves the derivative bound unchanged.

Separately, compute
$$
 \frac{F_1(r^2/4)-F_r(1/4)}{1-r^2}-3/64
$$
in units of the stronger voter with $r\in[1/2,1]$. Cancellation, $r=(1+x)/2$ and the same matrix conversion yield two strictly positive $7\times5$ arrays for numerator and denominator. This gives the opening improvement $3(x^2-y^2)_+/256$ in the [weak-fourth comparison](third_low.md). Both sign calculations are computer-assisted.
