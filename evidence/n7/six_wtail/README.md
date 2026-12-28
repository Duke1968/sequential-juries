# The strongest third requires a strong fourth

**Theorem.** Divide six distinct abilities by their maximum $M$ and put $t=M^2$. In a [quota-four maximizing order](../six_positions/README.md) $(x,y,1,w,c,d)$,
$$
 x<y,\qquad y>2/3,\qquad w>\max(1/2,c,d),\qquad c<7/8.
$$
The proof includes tied maximizers and uses integer interval checks.

**Proof.** The [weak-opening exclusion](../six_weakop/README.md) and [opening exchange](../six_third_inc/README.md) give the first two inequalities. If $w\le1/2$, the [fourth-ballot result](../six_thirdw/README.md) makes $w$ a copier. The [five-vote comparison](copy.md) excludes this.

* If $w,c\ge7/8$, [exchanging three and four](high.md) strictly improves conditional on either opening outcome.
* If $w\le7/8$ and either $c\ge w$ or $d\ge w\ge c$, [direct comparison](direct.md) strictly improves. The same holds for $c\le7/8\le w\le d$.

This leaves at most twenty rank words, obtained by choosing the two increasing openers, placing the largest remaining nonmaximum fourth and ordering the two others freely.

**Diagnostics.** At $(40,48,51,66,99,100)/1000$, $156342$ beats $156432$ by over $0.00013771$, while $245631$ uniquely wins. At $(80,81,97,98,99,100)/500$, $243651$ beats $246351$, which beats $345621$ by over $0.000079376$. [Independent tests](check.py) also compare state likelihoods and posterior recursion on 192 profiles. [Copying tests](copy.py) cover 60 further profiles.

Run `sh n7/six_wtail/run.sh`. An optional final digit restricts the direct part to one chart.
