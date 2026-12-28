# Opening secant

Use expected absolute posterior bias in units of $M$. Write $\delta=1-r$, $T=tx^2$. After two ballots use magnitudes in units of $x$, with agreement probability, agreement magnitude and split magnitude denoted $(Q,V,f)$ for $(1,r)$ and $(P,U,a)$ for $(r,1)$. Dots denote new minus old divided by $\delta$.

Through ballot four, before any possible missed gain, the [six-vote opening bound](../six_fourinc/README.md#opening-exchange-in-row-three) applies verbatim. Let $H$ be the expected squared magnitude after $z$ from squared input in units of $M$, with $s=H'_+(x^2V^2)$, $g=H'_+(x^2f^2)$. The lower bound is
$$
 \frac{x^2}{2}\left[s\frac{1+r}{16}
 \left(1-\frac{T(1+(1-T)r^2)}4\right)
 -(s-g)(1-Q)\dot f(a+f)\right].
$$
This uses the [pair moment inequality](../six_fourinc/moment.md), supporting lines for $H$ and the strongest voter's conditional output $(1+v^2)/2$ from input $v$.

For the rest use [weighted path differences](../seven_first/paths.md). Start the agreement branch with magnitudes $xV,xU$, probabilities $Q,P$ and margin 2. The split uses $xf,xa$, probabilities $1-Q,1-P$ and margin 0. Initial mass-to-magnitude bounds after a split are
$$
 \frac{(2-T(r+1/2)/2)^2}{4rx},\qquad
 \frac{(2-Tr(1+r/2)/2)^2}{4x}.
$$
Propagate through $z,1$, adding gains only for $c,d,e$. The correction for a fourth voter copying above ability vanishes since that voter is strongest. Stop each branch at quota four. Positive total lower bound proves the exchange.
