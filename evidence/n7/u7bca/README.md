# Reversing a descending opening with the strongest fourth

Write $(x,rx,z,1,c,d,e)$ in units of the largest ability $M$. If
$$
  3/4\le x\le7/8,\quad 1/2\le r<1,\quad z\ge3/4,\quad
  d\ge5/8,\quad 0<e\le c\le d,
$$
then exchanging the first two ballots strictly increases correctness.

Consequently a fully informative optimal order $(x,y,z,1,c,d,e)$ with
$x,z\ge3/4$ and $e<c<d$ must have $x<y$. Indeed $y\le x/2$ makes
ballot two a copier. The [previous certificate](../seven_fourinc/README.md)
covers $d\le5/8$ and $x\ge7/8$ separately.

## Exchange through four

Use expected absolute posterior bias divided by $M$, equal at stopping to
$2(\rho-1/2)/M$. Set $t=M^2$, $\delta=1-r$, and denote new minus old
divided by $\delta$ with a dot. In the [opening notation](../seven_fourinc/exchange.md)
write $Q,P$ for old and new agreement probabilities and
$$
 X=x^2 V^2,\quad Y=x^2 U^2,\quad Z=x^2 f^2,\quad W=x^2 a^2,
 \qquad L=(Q-P)/\delta\ge0 .
$$
These squared magnitudes cover agreement and split respectively. Both
openings have magnitude at most $3x/4<z$. For each agreement this follows
by dropping the nonnegative term added to 2 in the denominator. Each split
leaves magnitude at most half of the second ability.

Let $H$ be the expected squared magnitude after $z$ from squared input
$B$, with $s=H'(X)$, $g=H'(Z)$. Throughout the active segment in question,
[the moment formula](../moment/README.md) gives, for $k=t(z^2-B)/(1-tB)\in[0,1]$,
$$
 H''(B)=2t\frac{k^3+16-8k+4tB(1-k)}{(4-ktB)^3}\ge9t/32 .
$$
The numerator inside the fraction is at least 9, since $k^3-8k$ decreases.
Apply quadratic supporting lines to
$$
 \frac{P[H(Y)-H(X)]+(1-Q)[H(W)-H(Z)]}{\delta}
   +L[H(W)-H(X)].
$$
Write $A=(Y-X)/\delta$, $D=(W-Z)/\delta$ and take the
[opening moment lower bound](../six_fourinc/moment.md) $F$ at scale $tx^2$,
so $P A+(1-Q)D+L(W-X)\ge x^2 F$. The fourth ballot leaves expected magnitude
$(1+B')/2$ from squared input $B'$. Hence the through-four improvement
divided by $\delta$ is at least
$$
 G=\tfrac12\{sx^2 F-(s-g)(1-Q)D\}
 +\frac{9t}{128}\{\delta[P A^2+(1-Q)D^2]+L(X-W)_+^2\}.
$$

## Remaining gain

After three votes magnitude is at most $1/2+3x/8$. Even dissent by the
strongest leaves at least $1/4-3x/16>1/16$. If $c<1/16$ raise it to $1/16$
in both orders without changing either vote or posterior. This permits
positive denominators at every internal node.

From each opening branch compute a triple $(J,J',\dot J)$ of conditional
gains from ballots five to seven. Traverse from ballot three with margin
2 or 0 towards the posterior favorite. At quota four stop with zero gain.
A confirmation increases margin $m$ to $m+1$ and a dissent changes it to
$1-m$. Add $(h-v)_+^2/(2h)$ for each live ballot of ability $h$ from five
onwards at magnitude $v$. Use the [clipped secants](../six_front/README.md#2-propagating-weighted-secants)
for this gain, child magnitudes and confirmation probability $p$.
This includes threshold crossings and a zero-probability dissent at equality.

For confirmation and dissent continuation triples $A,B$, the contribution
to the parent divided difference equals both
$$
  p\dot A+(1-p)\dot B+\dot p(A'-B'),\qquad
  p'\dot A+(1-p')\dot B+\dot p(A-B).
$$
Intersect their intervals. At the root take $p=Q,\ p'=P,\ \dot p=-L$
and $A,B$ for agreement and split. Adding $G$ proves the exchange if the
resulting lower endpoint is positive.

## Reproduction

Run `sh n7/u7bca/run.sh` at the project root. Append 6 or 7 to replay
one closed $z$ panel $[j/8,(j+1)/8]$. A [diagnostic](check.py) compares
252 enclosures to rational joint likelihoods, including 56 constructed
fifth-vote threshold equalities.

The [interval proof](verify.cpp) uses the inherited outward-rounded grid
$2^{-24}$ with signed overflow traps, fatal limits and no floating-point
acceptance tests. Start $c\in[1/16,1]$, $e,t\in[0,1]$ and all other
coordinates in the stated closed ranges, including $r=1$ only to enclose
limits. Intersect with $e\le c\le d$. Bisect a longest weighted side of
$(x,r,z,c,d,e,t)$ with weights $(6,9,5,7,7,1,4)$, sharing the midpoint.

| $j$ | Nonempty visits | Maximum depth |
|---|---:|---:|
| 6 | 10,741,677 | 30 |
| 7 | 14,466,897 | 30 |
