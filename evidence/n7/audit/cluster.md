# Selection near equal abilities

[Claim](../regimes/cluster.md) · [Original implementation](../regimes/cluster.py) · [Independent certificate](cluster.py)

The [selector](../core/select_order.py#L508) uses this shortcut only for $a_1/M\ge249/250$ or $a_1/M\ge99/100$ with $t=M^2\ge1/4$. Every permutation lies in the corresponding product box, even along a transposition segment. Varying an ability in this segment keeps the **unit** $M$ fixed.

The independent implementation uses signed margin $m$ toward the last ballot. Each sign $i$ updates $m$ to $1+im$. Stop at $k+|m|=8$. An active voter with ability $b$ facing $v$ has $P_i,K_i$ as in [the posterior audit](centered.md). Both implementations reject a reachable copying threshold. Differentiating by slot gives
$$
 \partial_b V=P_{+,b}(F-G)+(1-tv^2)(K_+F'+K_-G')/(2b),
$$
with $F,G$ the child values and primes the derivatives with respect to their incoming magnitude. For the input derivative the continuation coefficients are $i(1+iv/b)[1-tK_i(b-2iv)]/4$. Scale derivatives propagate by differentiating these identities at fixed abilities. The two implementations use unbounded integers at 60 and 80 fractional bits, respectively.

| Minimum ratio | Closed scale slices | Certified minimum of seven slot gaps |
|---|---:|---:|
| $249/250$ | 256 | $\ge947590/10^9$ |
| $99/100$ | 192 | $\ge255548/10^9$ |

Strictly improving swaps force slot importance $4>3>2>\{1,5\}>6>7$. The only two linear extensions give $3456210,2456310$. On the narrow box the scale derivative of the first minus fifth marginal exceeds $1/250$. The difference is negative at $1/3$ and positive at $3/4$. Integrating along the swap proves exactly one crossing, with both orders optimal at equality. No uniqueness inference uses floating-point scores.
