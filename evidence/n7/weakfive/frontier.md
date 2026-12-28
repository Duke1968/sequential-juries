# Sharp guarantee of six suffix ties at fixed leading ratios

**Theorem.** Use $p=a_6$ as the unit of measurement and write $C=a_7/p\ge2$, $h=a_5/p\in(0,1)$. At fixed ratios $C,h$, the following are equivalent.

1. For every admissible scale $p$ and every choice of the four smaller abilities, the optimal orders are precisely $3456$ followed by all six permutations of $012$.
2. $8C\ge4+19h$, equivalently $8a_7\ge4a_6+19a_5$.

The proof is analytical. Below the line some profiles can still have six ties. The quantifier is over all profiles at the given ratios.

## Sufficiency

Use the notation of the [two-thirds proof](README.md), now with the actual $h$ and $t=p^2$. The notation $u,F$ refers to the magnitude and its second moment immediately before $C$. In particular the contribution after $C$ is bounded using dissent magnitude $k=K(-u,C)$ and weight $W\le4k$. We will first handle $h\ge2/3$. The [early](../late/early.md) and [late](../late/README.md) comparisons leave only positions three and four for $C$.

If the unit voter acts before $C$, then the magnitude is bounded by $1/2+h/4$ after two ballots and $1/2+3h/8$ after three. Indeed $K(v,w)\le(v+w)/2$ for an informative confirmation, $K(-v,w)\le w/2$ on dissent and copying retains the magnitude. Placing the unit voter latest gives the largest of these upper bounds. Thus
$$
 k\ge(C-u)/2\ge h
$$
and there is no suffix gain. For $C$ third, prepend a remaining voter to the first two for a strict increase of the moment by [Jensen and positive slopes](../third/README.md). For $C$ fourth the only moment-maximizing opening is $345$ by [moment sorting](../moment/README.md) and [observation monotonicity](../opening/README.md). Every suffix then copies until a decision.

It remains to exclude the unit voter **after** $C$. Write $j=2,3$ for the number of votes before $C$. All have ability at most $h$, so $u\le3h/4$ for $j=2$ and $u\le7h/8$ for $j=3$. Then $k>h$. Ignore stopping to upper-bound the tail contribution $R$ in the scaled objective $F+R$. Before the unit voter every remaining ballot copies. If $k\ge1$ there is no gain. Otherwise the unit voter contributes $(1-k)^2/4$ before multiplication by $W$. Only its dissent can give more information, with probability at most $(1-k)/2$. By the [remaining-vote bound](../late/early.md), $l$ further votes can gain at most $h[1/2-(3/4)^{l-1}/4]$. This follows by increasing all $l$ abilities to $h$, using the second-moment bound for the first $l-1$ and maximizing the gain over the incoming magnitude at zero.

**Case $j=2$.** Here $k\ge1/4+13h/16$, with at most three further votes. Therefore, when $k<1$,
$$
 R\le k(1-k)(1-k+23h/32)
 \le (3/4-13h/16)\,11/16 .
$$
Instead move the unit voter just before $C$. By the [one-vote moment formula](../moment/README.md) the increase is at least
$$
 (1-9h^2/16)(1-9th^2/16)^2/4 > (1-9h^2/16)/5 .
$$
Use $h/C\le8/23$ and $t<1/C^2$. The last expression exceeds the upper bound for $R$ by concavity and substitution of $h=2/3,1$.

**Case $j=3$.** Set $b=(1+3h)/4$ and $q=7h/8$. Since $K(-u,C)$ decreases in $u$,
$$
 k\ge\frac{C-q}{2-tq(C+q)}
 \ge b[1+tq(C+q)/2].
$$
The second inequality uses the proposed line. Thus $k\ge b\ge3/4>1/2$. For $k<1$ we have
$$
 \frac{k(1-k)}{b(1-b)}
 \le 1-\frac{(2b-1)(k-b)}{b(1-b)}
 \le 1-t(3h/4)^2 .
$$
Indeed $(2b-1)/(1-b)\ge2$ and $q>3h/4$. There are at most two further votes. Since $1-b+5h/8\le2/3$,
$$
 \begin{aligned}
 R &\le k(1-k)(1-k+5h/8)\\
 &\le [1-t(3h/4)^2]\, b(1-h)/2\\
 &< [1-t(3h/4)^2](1-h^2)/4 .
 \end{aligned}
$$
The strict step uses $2b<1+h$. As in the [two-thirds proof](README.md), sort the original three voters and raise the third ability to one. The increase of the moment is at least the last expression. This also beats zero gain when $k\ge1$.

For $h\le2/3$ the [two-thirds theorem](README.md) already forces $3456$. The same magnitude bound $u\le1/2+3h/8$ gives $k\ge h$ throughout, completing sufficiency.

## Necessity

Suppose $8C<4+19h$. Keep $C,h$ fixed, take $p\downarrow0$, and let the four lower abilities divided by $p$ increase to $h$ in strict order, for instance $h-4p,h-3p,h-2p,h-p$. After the unanimous opening $345$ the normalized magnitude tends to $1/2+3h/8$. On dissent by $C$ the magnitude tends to
$$
 (C-1/2-3h/8)/2<h.
$$
For sufficiently small positive $p$ it lies below all three remaining abilities. Use the [last-pair comparison](../suffix/README.md) so there is no possible cancellation across histories. Start the suffix with rank 0. On its confirmation the magnitude tends to the average of the preceding limit and $h$, still below $h$. The tally is now 3–2. Putting rank 2 before rank 1 strictly improves on this history and never loses on any other history by the last-pair theorem. Thus $3456021$ strictly beats $3456012$. The six completions cannot all be optimal.

At $C=2$ the largest $h$ guaranteeing six ties is $12/19$. As $h$ tends to one the required ratio tends to $23/8$, recovering the [unconditional sharp threshold](../late/quarter.md). The [checks](frontier.py) test exact equalities and strict failures below the line.

