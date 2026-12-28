# No optimal order puts the strongest voter second

**Theorem.** On $0<a_1<\cdots<a_7<1$, every order with the strongest second admits a strict improvement. This includes any proposed tie.

**Proof.** Normalize by $M=a_7$, put $t=M^2$ and suppose $(x,1,z,w,c,d,e)$ is optimal. The [six-vote transfer](../six_second/README.md#transfer-to-seven-and-ties) forces all seven voters to be informative. By the [last-pair theorem](../suffix/README.md), $d>e$. If $c<e<d$ the [spacing inequality](../suffix_all/README.md) requires $15e<7c+8d$.

Write $K(v,h)=(h+v)/(2+tv(h-v))$ and $U=K(x/2,1)$. Successive strict exclusions give

| Required inequalities | Reason |
|---|---|
| $z>U+1/16,\ w>K(-U,z),\ \max(z,w)>5/6$ | [Posterior cuts](../seven_deep/README.md) and [successor bounds](../seven_deep/middle.md) |
| $x>1/4,\ \min(x,z,w)<5/6$ | [Adjacent exchange](../seven_adjacent/README.md) |
| $z>5/6$ | [Third-voter comparison](../seven_middlez/README.md) |
| $w>5/8$ | [Insertion after three agreements](../seven_midlows/README.md) |

On this remaining region compare $(x,z,1,w,c,d,e)$ with the original order. Both votes two and three use information on every positive-mass path, since $x/2<z$ and $U<z$. Let $D$ be the increase in expected absolute normalized posterior at the majority decision, divided by $1-z$. The change in correctness is $M(1-z)D/2$. The [secant proof](../seven_adjacent/secants.md) encloses $D$ without division by a small interval containing zero. The [fourth-voter moment bound](../seven_moment/README.md) applies throughout $w\ge5/8$. The continuation uses the [path recurrences](../seven_first/paths.md) including copying.

When the exchange bound is inconclusive we also test [fixed prefixes](../seven_deep/README.md) $3456,345621,346521,245631$ in zero-based rank notation. Their lower bounds hold for completions, since the remaining expected gains are nonnegative. The [finite coverage proof](coverage.md) verifies $D>0$ or a strict direct improvement on every remaining box. This contradiction completes the exclusion. The improving order may vary with the abilities.

This is a computer-assisted proof. The interval traversals and earlier polynomial checks are essential to this derivation.
