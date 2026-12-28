# An isolated tie at fixed ratio 6/5

Fix
$$(a_1,\ldots,a_7)=(10^{-13},2\cdot10^{-13},3\cdot10^{-13},x,0.0999999,0.1,0.12).$$
Let $N=86761229011890510760$ and $I=[N,N+1]10^{-21}$. Exactly one $x\in I$ gives **12 winners**. At that point either 3456 or 3564 precedes any permutation of 012. To its left in $I$ only 3456 wins, to its right only 3564, each with six endings.

For a prefix $(x,b,c,d)$ let $v=x/2$ and use physical units. Put $K(v,b)=(b+v)/(2+v(b-v))$, $P=(b+v)(2+v(b-v))/(4b)$. Its advantage is
$$\frac{d^2+P H_c(K(v,b)^2)+(1-P)H_c(K(-v,b)^2)}{4d}.$$
The [moment formula](moment.md) applies since even the largest confirmation path stays active, checked at the right endpoint. The difference has degree 32 numerator and denominator. [Exact shifts](fourth_tie.py) around the left endpoint bound each polynomial's variation by summing absolute nonconstant terms at the interval width. Endpoint signs differ and the derivative is below $-1/1000$.

At the left endpoint both scores exceed the other 22 by $6\cdot10^{-10}$ or more. Changing one ability costs at most $5|\Delta x|/4$. Indeed the continuation is $1/2$-Lipschitz, posterior speed at most two and probability speed at most $1/(2x)$ multiplying an oscillation at most $x/2$. Copying extends continuously.

The [deletion bound](../four_rotation/tails.md) costs at most $1.5\cdot10^{-13}$. Each last ability exceeds its unanimous input by over $1/1000$, so delaying it loses strictly more. The final magnitude exceeds $1/2000$. Every trailing voter copies.
