# A necessary tie when the fifth voter is weaker than the sixth

Use the [rank theorem's notation](README.md) and suppose $c<d$. The first four votes must admit a tied tally of positive mass with absolute physical bias $u$ satisfying
$$
 u<c,\qquad (3-4d^2)u^2\le d^2,\qquad
 h<a\le K(-K(u,c),d),\qquad K(v,b)=\frac{v+b}{2+v(b-v)}.
$$

**Proof.** Compare the order of $c,d$ through six ballots. The omitted seventh ballot contributes zero and may help after a swap. The [two-vote lemma](../suffix/README.md) favors descending order on 3–1, strictly if $c$ is informative. On a tie with $u\ge c$ descending order weakly wins since $c$ copies first.

On a tie with $u<c$ put $r=u/d$, $s=c/d$, $t=d^2$ and $K_t(v,w)=(w+v)/(2+tv(w-v))$. Suppose $(3-4t)r^2>1$. Then $r>1/\sqrt3$ and $t<1/2$. If $s\ge K_t(r,1)$, the [two-observation identity](../twofold/README.md#two-observations-after-a-tied-tally) bounds ascending minus descending after multiplication by $4s/[d(1-s)]$ by
$$
 s-r^2-\frac{(1-tr^2)^2}{(2-tr^2)^2}(1+s+s^2-r^2)<0.
$$
Indeed $(s-r^2)/(1+s+s^2-r^2)$ increases through $s=1$, where clearing the inequality gives $3r^2-1-2tr^2(1+r^2)+2t^2r^4\ge (3-4t)r^2-1>0$.

When $r<s<K_t(r,1)$ the descending pair's second ballot copies on confirmation. Put $w=K_t(-r,1)$. Then $w\le(1-r)/(2-2t)<1/(4-4t)<r^2$. After subtracting the gain from the stronger vote alone, the ratio of the remaining ascending gain to the remaining descending gain has logarithmic derivative
$$
 \frac{2t^2r^2s}{(2-tr^2)^2-t^2r^2s^2}
 +\frac1s+\frac{2(r^2-sw)}{(s^2-r^2)(s-w)}>0 .
$$
The strict comparison at the join therefore applies throughout.

If no tie passes both initial tests, swapping strictly improves somewhere because $c$ is informative. On a passing tie, $c$ can confirm and $d$ can dissent since $K(u,c)<c<d$. The tally is then 3–3 and $a$ must copy, proving the final bound.
