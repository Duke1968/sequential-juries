# Varying only the fourth ability changes the strongest voter's position

**Theorem.** For each $1<C<C_0\approx1.28420331$ one can fix the six abilities other than $a_4$, with $a_7/a_6=C$, and find a closed interval inside $(a_3,a_5)$ on which the set of optimal positions for $a_7$ takes exactly the three values
$$
\{4\},\qquad \{3,4\},\qquad \{3\}.
$$
The two singleton sets occur at the left and right endpoints respectively. We claim no uniqueness of the transition.

**Upper endpoint.** Choose $p=a_6$ by the [third-place construction](boundary.md). Write $t=p^2$, $h=a_5/p$, $x=a_4/p$. Take $h<1$ sufficiently close to one and $x_R=2h-1$. At $x_R$ the construction forces third for all sufficiently small bottom triples.

**Lower endpoint.** Consider just the four strongest votes without stopping. By [rotation](../four_rotation/README.md) the only possible maximizing orders are $3456,3465,3564,4563$ in zero-based ranks. As $x\downarrow0$, the first three converge in value to the three-observation orders $(h,1,C),(h,C,1),(1,C,h)$ in units of $p$. Indeed the two signed priors after the opener tend to zero.

At $h=1$ the latter two coincide. All final votes are active since $(C+1/2)/2<1$. Write $M_b$ for the expected squared normalized bias after ability $b$ from prior $v=1/2$. For $u=tv^2$, $D=(2-u)^2-t^2v^2b^2$, the two outcomes give
$$
 M_b=v^2+\frac{(b^2-v^2)(1-u)^2}{D},\qquad
 \frac{\partial M_b}{\partial(b^2)}=\frac{4(1-u)^3}{D^2}\le\frac14.
$$
Indeed $D\ge(4-u)(1-u)$ since $tb^2\le1$, and $(4-u)^2-16(1-u)=u(8+u)$. Integrating from $v$ gives $M_1\le7/16$. Thus the advantage of $(1,1,C)$ over $(1,C,1)$ multiplied by $4/p$ satisfies
$$
 C-1+M_1/C-M_C\ \ge\ (C-1)\left(1-\frac7{16C}-\frac{C+1}4\right)>0
$$
since $4C(3-C)>7$ for $1<C<2$. The strict comparisons persist for $h$ close enough to one and then $x_L>0$ small enough.

To beat $4563$, fix that $h$. The posterior magnitude after $(h,1,C)$ has a positive minimum because the input to $C$ is at most one. For smaller $x_L$, the last voter in $4563$ always copies. Moving this voter to the front strictly improves the value by [strict increase with prior magnitude](../opening/README.md). Thus $3456$ alone maximizes the four-observation value. Since its last voter is strongest it never copies. The [small-tail theorem](../weak_search/boundary.md) forces fourth at $x_L$.

**One bottom triple works throughout.** Let $B_*$ be the maximal unstopped four-vote advantage over chance in physical units. On $[x_L,x_R]$ the gap from $B_*$ to the best of the 20 orders outside the rotation list has a positive minimum $\delta$ by continuity and compactness. Choose the bottom triple small enough for both endpoints, with $a_3<px_L$ and
$$
 \eta=(a_1+a_2+a_3)/4 < \min\{\delta,(a_7-a_6)^2/(32a_7)\}.
$$
The [deletion bound](../four_rotation/tails.md) keeps the relative order of the four strongest on the list, ruling out positions one and two. It bounds the unrestricted advantage by $B_*+\eta$. If $a_7$ acts fifth or later, unanimity of the first four has probability at least $1/8$. On that event stopping forfeits at least $(a_7-a_6)^2/(4a_7)$ from the strongest vote alone, since every earlier magnitude is at most $a_6$. Playing the maximizing quadruple first attains at least $B_*$. Thus only third and fourth can win.

The two maxima by position are continuous finite maxima. At copying thresholds the disappearing branch has zero probability. The difference changes sign, proving the tie.

[Exact checks](vary_fourth.py) test both endpoints at four ratios. The proof uses no interval certificates.
