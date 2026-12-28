# Exact mixed-length tie

For the [earlier witness](../five_last/mixed.md) take $(1,h,59,93,97,99,187)/2000$. The [new check](mixed_length.py) proves that at the specified algebraic root the full maximizing set is
$$
\{3456\,\sigma:\sigma\in S_{\{0,1,2\}}\}\ \cup\ \{2456310\}.
$$
It uses neither the four-order nor the eight-order sufficiency theorem.

**Equality.** Propagate signed posterior endpoints through $K(s,b)=(b+s)/(2+s(b-s))$, increasing in both arguments on $|s|<b$. The negative outcome sends $s$ to $-K(-s,b)$. Test the whole interval $45\le h\le50$. In $3456210$ and $3456120$ only ranks 2 through 6 can be active. In $2456310$ and $2356410$ only rank 0 always copies, so the sixth ballot is the only possible source of variation. If it learns, either it decides or a tied count leaves its posterior favorite to the final copier.

Fix the first sign positive by symmetry. Let $A,B$ be the two state likelihoods of a live prefix, $m=A+B$, $v=(A-B)/m$. Its active sixth-voter contribution to $h\rho$ is exactly
$$
m(h^2/8000+h/2+500v^2).
$$
Frozen branches and earlier stops contribute linear terms. For the two varying rows the difference from the baseline is $Ah+B+C/h$ with $A>C/45^2\ge0$ (here $A,B,C$ are polynomial coefficients). The program checks the four quoted endpoint margins, strict increase and opposite signs at $45.844102358631$ and $45.844102358632$ for $2456310$. The other varying row stays strictly below. This proves uniqueness of the indicated root.

**Exhaustion.** Bisect the exact quadratic bracket 48 more times. On that subinterval use signed integers on a $2^{-160}$ grid with arbitrary precision. Enclose the two positive vote probabilities $(b+v)(2\pm(b-v))/(4b)$ outward, use complements for negative votes and intersect the likelihood-derived posterior interval with the direct $K$ enclosure. Every live ballot is classified, with a hard failure on any ambiguous comparison. Counting the first sign once with unit state weights includes symmetry and cancels the equal-prior factor.

Erase deterministic copies from each signed decision tree. Prune a subtree only when every descendant chooses the same sign. The prefix code with rank digits for binary nodes and signed leaves is unambiguous. Matching trees imply equal likelihood scores because a deleted copy changes neither posterior nor branch mass. The seven displayed words have the two trees identified by the exact equality above. The other 5,033 upper bounds are below the constant baseline by at least $13{,}864{,}130/10^{12}$. This last step uses exhaustive integer enclosures.

**Implementation.** The first scan could not resolve a near-copying branch using likelihood division alone. The refined check retains every order. With representatives supplied explicitly, [copy recovery](../core/copy_slots.py) returned all seven orders at both rational bracket endpoints. This tests the recovery step with supplied ties. It does not claim an irrational input to the rational selector.
