# Independent audit of the likelihood and gain calculations

Let the two likelihoods of a positive-mass history be $P/D,Q/D$ and let the current voter have ability $a/b$. The choice is positive precisely when
$$
 b(P-Q)+a(P+Q)s>0.
$$
A null signal at equality does not change any score. At $|b(Q-P)|\ge a(P+Q)$ the ballot copies with probability one. Otherwise write the cut $v/r=b(Q-P)/(a(P+Q))$. Direct integration gives the two probabilities of a positive vote under the respective states,
$$
 \frac{(r-v)(2br\pm a(r+v))}{4br^2}.
$$
For a negative vote use $(r+v)(2br\mp a(r-v))$ with the same denominator. The [independent checker](likelihood.py) multiplies integer likelihoods, verifies mass conservation, and stops when either count reaches four. It charges the *opposite* state's mass then. Subtracting half the total charge from one gives reliability under equal priors. It branches on both first votes.

## Analytical cross-check

Let $h=(P-Q)/(P+Q)$, $z=a/b$. For a signal-using voter the conditional density of $s$ is $(1+hzs)/2$. The conditional mean of the absolute posterior bias after the vote is
$$
 \frac12\int_{-1}^1 |h+zs|\,ds=\frac{z^2+h^2}{2z}.
$$
The sign of the posterior is constant within each voting region, which justifies the absolute value inside the integral. For a copier the mean is $|h|$. A deciding vote makes its alternative the posterior favorite, so correctness telescopes from $1/2$ by adding $(z-|h|)_+^2/(4z)$ weighted by each live history. State reflection allows conditioning on the first vote being positive. Its contribution is $z/4$.

For the representation in [exact.py](../core/exact.py), substitute $h=n/d$, history mass $md/\ell$, and vote $i=\pm1$. Put
$$
 U=ad+ibn,\quad V=2bd^2+in(ad-ibn).
$$
From the integrated likelihoods, the probability of this vote is $UV/(4abd^3)$, and its new bias is $iUd/V$. The child has mass $mUV/(4abd^2\ell)$, as encoded by numerator multiplier $mU$, bias denominator $V$ and mass denominator $4abd^2\ell$. The live contribution before branching is $m(ad-b|n|)^2/(4abd\ell)$ in the active case. With $|h|\ge z$ the unchanged state, zero contribution, and increment of the favored tally agree at the threshold. All positive denominators follow from $z>0$ and both state likelihoods being positive on a live branch.

The [fixed-point lower score](../core/exact.py) drops strictly less than one integer unit per floored gain. Fixing the sign of the first ballot, the greatest numbers of live histories before ballots one to seven are $1,1,2,4,7,10,10$. After four votes discard unanimity. After five allow two or three positive votes. After six require three positive votes. Hence $H\le 2^k\rho<H+35$ even in tie cases. Removing orders with $H+35$ at most the largest lower score cannot discard a winner.

## Scope

Run `python3 -B n7/audit/likelihood.py` from the project root. It checks the implementation and eight strict witnesses on specified rational inputs. Only the identities, floor bound and witness comparisons are established here. Full-domain order exclusion requires separate proofs.
