# The active middle exchange through six observations

Use the [six-observation objective](README.md) with $x<y$, $z<y$, $y,z\ge13/20$ and $z>K(x/2,y)$. Set
$$
 v=x/(2y),\quad w=z/y,\quad T=ty^2.
$$
Then $0<v<1/2$, $.65\le w<1$. We compare the original middle pair $1,w$ to $w,1$ in units of $y$ and use $K,P$ with parameter $T$. Both votes are informative on both paths in either order.

The [moment comparison](../topfive/middle.md) with a sharpened [coefficient check](verify.py) gives three facts.

* Moving $1$ to third increases each of the four final magnitudes when matching the same second vote and same relative third vote.
* The increase in the second moment in units of $y^2$ is strictly greater than $.06(1-1.5T)(1-w^2)$. The coefficient test replaces $1/24$ in the reference by $.06(1-1.5T)$ and clears the denominator.
* On either sign of vote two the loss of joint probability for that sign followed by confirmation lies in $[0,\Delta]$, where $\Delta=(1-w^2)/(8w)$. The lower bound is [two-confirmation sorting](../suffix/README.md). The total probability of the favorable second vote increases by $v(1-w)[2-T(v^2+w)]/(4w)\le4v\Delta/(1+w)$.

First increase the magnitudes keeping the old probabilities. Use the [tail bounds](tails.md). Only split followed by confirmation can lose, since third dissent has magnitude at most $1/2$. This possible loss occurs only if $t>1/5$. It is at most $(y-z)/256$ in the original normalized units. Indeed on this branch the magnitude rises by at most $(y-z)/2$. The change in the second vote reduces the incoming bias, and the derivative of the confirming magnitude in the third ability is at most $1/2$. Multiply by the slope bound $1/64$ and the original split probability at most $1/2$.

Now change the probabilities. Denote the new magnitudes in units of $y$ by $a,b,e,d_0$ for agreement-confirmation, split-confirmation, split-dissent and agreement-dissent respectively. Write $L_i(q)=H_i(yq)/y^2$. The possible loss divided by $y^2$ is bounded by
$$
 \Delta\left[L_0(a)+\max\{L_2(b),L_2(e)\}
 +\left(\frac{4v}{1+w}-1\right)_+ L_2(e)\right].
$$
Indeed on agreement use the confirmation mass loss times $L_0(a)$, dropping the increased mass of agreement-dissent. On split use the confirmation mass loss times $L_2(b)-L_2(e)$ plus the total split mass loss times $L_2(e)$. This derivation needs no monotonicity of $H_2$.

We have $a\le A=(2+w+v)/4$, $b\le B=1/2+8(w-v)/29$ and $e\le1/2$. These follow from the confirmation bound $(b+v)/2$ for a voter of ability $b$ and $2-Tv(w+v)\ge29/16$ on second-vote dissent. Using $y\ge13/(20w)$, the loss is thus at most $(1-w^2)(1-2t)$ times
$$
 \frac{5A^2}{128w}\left(1-\frac{13A}{40w}\right)
 +\frac{125}{2496}\left[B+\frac12\left(\frac{4v}{1+w}-1\right)_+\right]<.06.
$$
For the strict bound the [integer checks](verify.py) separately use zero and the affine-fractional term in place of the positive part, on $[0,1/2]\times[13/20,1]$.

The remaining moment margin in the original normalized units exceeds $.03t(y^2-z^2)$ since $T\le t$. If $t>1/5$ this covers $(y-z)/256$ as $y+z\ge1.3$, completing the comparison.

## Coefficient reproduction

All integer checks here and in [the tail bounds](tails.md) use the substitution from the [five-observation certificate](../topfive/middle.md). For a polynomial of degree $n$ in an argument in $[a/d,b/d]$, replace the argument by $(a+bq)/(d(1+q))$ and clear $d^n(1+q)^n$. Check all coefficients positive, including the leading terms for upper endpoints. Denominators before clearing are products of positive posterior denominators and positive abilities, with the factors $1-w$ and $T$ cancelled exactly as in the reference. The two weight checks have 240 coefficients each, the stronger moment check 9,504, the two tail derivative checks 15 and 50, and the two loss checks 16 and 20.
