# Varying only the fourth ability

Fix $1<C<C_0$. Take $p$ from the [strict third-place construction](third_boundary.md). In units of $p$ the top four are $x,h,1,C$. The right endpoint $x_R=2h-1$ works for every sufficiently large $h<1$.

At $x=0,h=1$, rotations 3456 and 3465 reduce to $(1,1,C)$ and $(1,C,1)$, with 3564 equal to the latter. Use the [moment](moment.md) $H_b(s)$ at $s=1/4$, $t=p^2$. Since $D_b=(2-ts)^2-t^2sb^2\ge(4-ts)(1-ts)$,
$$
H_b-H_r=\frac{4(b^2-r^2)(1-ts)^3}{D_bD_r}\le (b^2-r^2)/4\quad(b\ge r).
$$
Thus $H_1\le7/16$. In units $p/4$, the first order wins by at least
$$(C-1)[1-7/(16C)-(1+C)/4]\ge(C-1)/(16C).$$
All final voters are active since $C<3/2$.

Choose $h$ near one, then $x_L>0$ small. The strict gaps persist. In 4563 the last voter copies since $x_L<(C-1)/2$. In 3456 Jensen gives
$\mathbb EH_1(Y)\ge H_1(H_h(x_L^2/4))>H_1(h^2/4)$
for squared magnitude $Y$ after $x_L,h$. Thus prepending strictly improves 4563.

[Rotation](five_open.md) excludes the other twenty quadruples with uniform slack on this compact segment. By [deletion](../four_rotation/tails.md), choose the bottom triple so $\eta=\sum_{i=1}^3a_i/4$ is below that slack, the left endpoint gap and $p(C-1)^2/(32C)$, also meeting the right endpoint conditions. A later strongest loses the latter bound on first-four unanimity. Continuity forces a tie. [Ten exact scans](vary_fourth.py) check four ratios and an additional bracket.
