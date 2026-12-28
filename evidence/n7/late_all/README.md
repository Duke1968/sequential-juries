# Excluding the last two positions with two leading abilities

**Theorem.** If $a_5\le2a_7/5$, the strongest voter cannot be sixth or seventh in a maximizing order. The conclusion holds as $a_7/a_6$ tends to one. For $1<a_7/a_6<6/5$ the proof below is analytical. Larger ratios already have a [separate exclusion](../late_lower/README.md).

By the [last-pair comparison](../suffix/README.md), it suffices to exclude sixth. Use units of $a_7$, so the largest abilities are
$$
 1,\quad q=a_6/a_7>5/6,\quad h=a_5/a_7\le H=2/5,\quad b=a_4/a_7.
$$
Put $t=a_7^2$, $W=4(\rho-1/2)/a_7-1$. The five voters below $q$ are called weak. All comparisons are between fixed orders.

## Score bounds

For ability $d$ and signed input $u$ towards a ballot, use
$$
 D=2+tu(d-u),\qquad K(u,d)=(d+u)/D,\qquad P(u,d)=(d+u)D/(4d)
$$
on active branches. At magnitude $v\ge d$ the voter copies. By the [gain identity](../late_close/README.md#1-conditional-score), a live observation adds $(d-v)_+^2/d$ to expected $W$. The immediate score at magnitude $v$ is $2v-1$. Thus the strongest voter acting at $v$ yields $v^2$ in expectation. Stopping just before that vote instead costs $(1-v)^2$.

Write $F_d(s)$ for expected squared magnitude after a voter $d$ at squared input $s$. For $s\le d^2$,
$$
 F_d(s)=s+\frac{(d^2-s)(1-ts)^2}{4(1-ts)-t^2s(d^2-s)} .
$$
It equals $s$ above that range. The [moment formula](../moment/README.md) gives convexity and initial slope $(3-td^2+t^2d^4/4)/4$. Also $0\le F_d(s)-s\le(d^2-s)_+/4$ by the formula. Hence $j$ weak observations at input magnitude $v\le H$ increase the second moment by at most $(1-(3/4)^j)H^2$.

We can formally continue the ballots preceding the strongest past a majority. On an already stopped branch these additional squared moments only increase in expectation. Thus one can use their expectation as an upper estimate while deducting at least $(1-v)^2$ at the stopping magnitude. Later gains count only on branches still live.

If the strongest acts at magnitude $v\le H$, the next weak ballot contributes at most
$$
 \Psi=\frac{3}{400}
$$
in expectation, counting all signs whether or not stopped. Indeed confirmation leaves at least $1/2$. Dissent has probability at most $u=(1-v)/2$ and leaves at least $u$. The gain is bounded by $u(H-u)_+^2/H$, largest at $u=3/10$ on this range. With arbitrary input before the strongest the same argument gives $4h^2/27$ by maximizing $u(h-u)_+^2/h$.

## The second strongest among the first three

In fact this case only needs the other three voters in the last four positions to have abilities at most $H$. Replace the last four ballots by descending order. Through the new fourth ballot alone the conditional score is $v^2$ at incoming magnitude $v$. Write
$$
 G=7H^2/16+\Psi=31/400<\min\{(1-H)^2/4,\,7/64\}.
$$
At $v\le H$, the old order can exceed $v^2$ by at most $G$, before deducting costs of stopping. At $v\ge H$ the old next two weak ballots both copy if reached.

* On a 2–1 tally favoring the leader in posterior probability, the old weak votes both support that leader with probability at least $1/4$. For $v\le H$ they then stop at a cost of at least $(1-H)^2$. For $v\ge H$ they stop for certain. The new order wins strictly.
* On a 2–1 tally favoring the trailer, the old advantage is at most $G$ for $v\le H$. For $v\ge H$ the trailer gets both weak votes. The old order can then gain only from the strongest and the last weak ballot. The new order always reaches its first two suffix voters because even the strongest cannot settle the vote immediately. Its first weak voter is at least as able as the old last voter, so the old advantage is nonpositive.
* On unanimity with magnitude $A\le H$, the fourth ballot stops with probability at least $1/2$, so the new advantage is at least $(1-H)^2/2-G>G$. If $A\ge H$, the old vote stops immediately and the new advantage is at least $(1-A)^2$.

Only agreement followed by dissent can favor the trailer after three. Compare this history with unanimity. If the agreement magnitude is $v_2$ and the third ability is $z>v_2$, their probability ratio is at most
$$
 \frac{z-v_2}{z+v_2}\le\min\{1,(1-A)/A\},\qquad A=K(v_2,z),
$$
since $z\le1$ and $z+v_2\ge2A$. If the third voter copies, the ratio is zero. For $H\le A\le7/8$, $A(1-A)\ge7/64>G$, so the unanimous advantage more than pays for the possible trailer loss. The bound $A\le7/8$ follows successively from $1/2,3/4,7/8$ on confirmations or copies. Unanimity has positive probability.

## The second strongest fourth

Sort the last three voters into descending order. Unanimous triples give a stop or 3–1 after $q$, so the [suffix comparison](../suffix/README.md) precludes a loss there. At every other triple, $q$ confirms with probability at least $1/2$ and then leaves magnitude at least $q/2>H$.

If the incoming posterior favors the trailer, confirmation gives a tie on which the first weak suffix voter would copy. Dissent gives 3–1. Both cases favor the sorted suffix weakly by the same comparison.

If the incoming posterior favors the leader, confirmation gives 3–1 with magnitude at most $(1+H)/2$. The old weak voter copies and stops. Placing the strongest fifth gains at least $(1-H)^2/4$. Dissent gives a tie at magnitude $v$. For $v\ge H$ the copying comparison applies again. For $v\le H$ the old advantage is at most $H^2/4+\Psi<(1-H)^2/4$ by the score bounds with one weak vote before the strongest. This proves strict improvement after each leader-favored 2–1 triple.

An opening split therefore suffices for strictness. If a split is impossible, voter two always copies voter one. After sorting, move that copying voter to the end. Removing a deterministic ballot preserves the information along all previously live histories and cannot make a majority occur earlier among the retained ballots. The gain identity gives weak improvement. On the positive-probability unanimous first four of the sorted order, removing the copy leaves a unanimous triple and exposes the strongest voter at a magnitude below one. Hence improvement is strict.

## The second strongest fifth

Compare to ADO through four, with normalized prefix $b,h,q,1$. For $0\le s\le H^2$,
$$
 \frac{q^2}{4}+\lambda s\le F_q(s)\le\frac{q^2}{4}+\mu s,\qquad
 \lambda=\frac34-\frac t4+\frac{t^2}{16},\qquad \mu=\frac34-\frac t{12}.
$$
The lower estimate uses the initial slope. For the upper, the amount subtracted from $q^2/4+3s/4$ is
$$
 \frac{ts(q^2-s)(4-3ts-tq^2)}{4[4(1-ts)-t^2s(q^2-s)]}\ge\frac{ts}{12},
$$
since $(25/36-H^2)(3-3H^2)/16>1/12$.

Write $z=b^2/h^2$. ADO after two ballots has second moment
$$
 F_h(b^2/4)\ge h^2(1/4+71z/400)
$$
by the initial slope. The old four weak votes leave a second moment at most
$$
 h^2[1-\tfrac34(1-z/4)^3].
$$
Indeed $F_d(s)-s\le(d^2/4)(1-s/h^2)$ for $0\le d\le h$, $0\le s\le h^2$. Each ballot therefore multiplies the expected deficit from $h^2$ by at least $1-d^2/(4h^2)$, and at most one exceeds ability $b$.

Consequently, ignoring stopping and the final voter, the old score minus ADO through four is bounded above by
$$
 h^2\left[\mu\{1-\tfrac34(1-z/4)^3\}-\lambda(1/4+71z/400)\right].
$$
The bracket increases in $z$, since $(2/3)(9/16)(3/4)^2>(3/4)(71/400)$. At $z=1$ it becomes
$$
 \frac{4917}{25600}+\frac{3833}{76800}t-\frac{171}{6400}t^2<\frac7{32}
$$
by completing the square.

The first four ballots are unanimous with probability at least $1/8$. On that event the actual score at $v\le H$ falls short of the calculation continuing through $q,1$ by
$$
 F_q(v^2)-(2v-1)\ge(1-H)^2+(25/36-H^2)(1-H^2)/4.
$$
Here the increment bound follows by dropping the negative term in its denominator. The remaining weak vote can add at most $4h^2/27$ conditionally outside unanimity. Thus ADO wins strictly because
$$
 H^2(7/32+\tfrac78\cdot4/27)
 <\tfrac18[(1-H)^2+(25/36-H^2)(1-H^2)/4].
$$

## The second strongest seventh

The first five weak ballots give at most $(1-(3/4)^5)H^2$ in expected squared magnitude. Unanimity through four costs at least $(1-H)^2$ on an event of probability at least $1/8$. Otherwise, to add any gain after the strongest, exactly one of the two signs must give a tie. A dissent leaves a possible expected gain at most $4q^2/27$ as before. For confirmation let $k=K(v,1)\ge1/(2-v)$, $v\le H$. The same bound follows from
$$
 \frac{P(v,1)(q-k)_+^2}{q^3}
 \le \frac{(1+v)^2(1-k)^2}{4k}
 \le \frac{(1-v^2)^2}{4(2-v)}<\frac4{27}.
$$
Indeed $(q-k)_+^2/q^3$ increases for $q\le1\le3k$, and $27v^2-16v+5>0$. The old score is therefore strictly below the ADO lower bound $q^2/4$, since
$$
 (1-(3/4)^5)H^2-(1-H)^2/8
 <(1/4-\tfrac78\cdot4/27)(5/6)^2 .
$$
This completes all placements of the second strongest voter.

The [independent diagnostic](check.py) verifies the scalar inequalities by rational arithmetic and tests 270 sixth-position orders plus their seventh-position partners by two exact recursions. Run `python3 -B n7/late_all/check.py`. The new small-ratio argument uses no interval certificate.
