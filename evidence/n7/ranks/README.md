# The fourth voter must also outrank a copying seventh

**Theorem.** Every [canonical optimum](../opening/README.md) with six informative positions has fourth, fifth and sixth abilities all strictly larger than its seventh. Thus if the seventh voter is not the weakest, **every** weaker voter belongs to the first three.

The [five-position comparison](../five/six.md) proves the assertion for fifth and sixth. We prove the following stronger exclusion for fourth. Fix the first three voters in any order. Suppose $0<h<a<\min(b,c)<1$. If $h$ is informative in the suffix $hbca$ and its final voter $a$ always copies on live histories, then
$$
 \rho(hbca)<\max\{\rho(bcah),\rho(abch)\}.
$$
Here $\rho$ includes the common prefix. No assumption orders $b,c$. The proof compares against a mixture with **one fixed weight** over all histories, so a single fixed order strictly improves.

Use physical units, with signed posterior bias toward a designated side. Write
$$
 D(v,t)=2+v(t-v),\qquad K(v,t)=\frac{t+v}{D(v,t)},\qquad
 p(v,t)=\frac{(t+v)D(v,t)}{4t},\qquad g(t,v)=\frac{(t-v)_+^2}{4t}.
$$
Here $p,K$ apply for $|v|<t$, and $g$ takes a nonnegative magnitude. At equality and beyond, the favorite is copied. Use only positive-mass histories.

## One weight

After three votes one side leads. The posterior can favor the trailer only if the first two votes agreed and the third dissented. Write $u$ for this adverse magnitude if the history exists, and $u=0$ otherwise. Every incoming magnitude is at least $u$. Indeed the largest magnitude after two votes occurs after agreement and the least possible magnitude after an informative third voter occurs on dissent from that largest magnitude, since $K(-v,t)$ decreases in $v$. If dissent there is possible the third voter is informative everywhere. Otherwise there is no adverse history.

Informativeness of $h$ implies $u<h$. Put
$$
 \lambda=\frac{a(h^2-u^2)}{h(a^2-u^2)}\in(0,h/a].
$$
The proposed comparison assigns weight $\lambda$ to $abch$ and $1-\lambda$ to $bcah$.

## Split triples

After a 2–1 tally let $q$ denote signed bias toward the leader, and $v=|q|$. Take the expected correctness after observing $b,c$ as baseline. Both votes are observed in $bcah$, so its value is at least the baseline. In a suffix beginning $t,b,c$ where $t=h$ or $a$, the excess through vote six is
$$
 F_v(t)-G_q(t).
$$
Here $F$ is the unstopped gain from inserting $t$ before $b,c$ and $G$ the loss from suppressing $c$ if $t,b$ both vote for the leader. This excess is exact for $hbca$ since $a$ adds nothing, and a lower bound for $abch$.

**Information gain.** We have
$$
 F_v(h)\le\lambda F_v(a),
$$
strictly for $v<h$. For $v\ge h$ this follows from $F_v(h)=0$ and Jensen. For $v<h$ the secant identity from the [insertion comparison](../five/README.md) gives
$$
 \frac{F_v(h)}{F_v(a)}
 <\frac{a(h^2-v^2)}{h(a^2-v^2)}
 \le\lambda.
$$
Indeed the two secant slopes there strictly separate when passing from $h$ to $a$. The continuation $T_b T_c(|\cdot|/2)$ is strictly convex on $[-a,a]$. By the [supporting-line proof](../opening/README.md), the lower support at every $0\le v\le a<b$ has strictly positive second derivative because the slope at the favorable posterior $K(v,b)>0$ is positive. This gives strict convexity on $[0,a]$, and the even strictly increasing extension gives it on $[-a,a]$. The last inequality uses $v\ge u$.

**Suppression cost.** We claim
$$
 G_q(h)\ge\lambda G_q(a).
$$
If $q\ge0$, this is the [unanimity calculation](../five/README.md) from an initial bias $q$ along the two confirmations $t,b$. Explicitly the mass times magnitude after $t$, divided by $t$, is $q/t$ on copying and $(1+q/t)^2/4$ otherwise. The next confirmation from magnitude $s$ multiplies that quantity by $(b+s)^2/(4bs)$ for $s<b$ or by $1$ otherwise. Both factors are nonincreasing in $t$, since the confirmation magnitude is nondecreasing. Multiply by the nonincreasing ratio $g(c,r)/r$ at the final confirmation magnitude $r$. Thus $G_q(t)/t$ is nonincreasing and $h/a\ge\lambda$.

In the remaining case $q=-u$, voter $t$ must dissent and voter $b$ must confirm. For $h\le t\le a$ put $s=K(-u,t)$, so $0<s\le t/2<1/2$ and $s<b$. Then
$$
 G_{-u}(t)=p(-u,t)\Phi(s),\qquad
 \Phi(s)=p(s,b)\,g(c,K(s,b)).
$$
We show that
$$
 \frac{4t\,G_{-u}(t)}{t^2-u^2}
 =\frac{bD(-u,t)+t-u}{t+u}\cdot\frac{\Phi(s)}{b+s}
$$
is nonincreasing. The first factor has derivative $2(u-b)/(t+u)^2<0$. For the second put $D=D(s,b)$ and $E=cD-b-s$. Then $\Phi(s)/(b+s)=E_+^2/(16bcD)$. On $E>0$ its derivative in $s$ is
$$
 \frac{E}{16bcD^2}\big[(b-2s)(cD+b+s)-2D\big]<0.
$$
Indeed $b-2s\le1$ and $0<cD+b+s<D+3/2<2D$ since $D\ge2$. Elsewhere the derivative is zero, including at $E=0$. Since $s$ increases with $t$, this proves the suppression claim.

Combining both bounds proves mixture dominance on split triples, strictly if $h$ is informative there.

## Unanimous triples

On a 3–0 history $bcah$ weakly improves on $hbca$ by [sorting against a leader one vote from victory](../suffix/README.md). Move $h$ successively past $b,c,a$. The first crossing is strict if $h$ is informative, since the trailer bias lies in $(-h,0)$.

Order $abch$ also weakly improves. Measure gains over choosing the current leader. For $hbca$ the exact gain is the probability of unanimous trailer support through $h,b,c$ times its resulting bias toward the trailer. Indeed a dissent ends the verdict, and on unanimous support the last voter copies. For $abch$ the corresponding quantity through $a,b,c$ is a lower bound. Starting at a negative trailer bias, increasing the first ability from $h$ to $a$ weakly increases both the probability of supporting the trailer and its resulting magnitude on that event. On subsequent confirmations both support probability and resulting magnitude are nondecreasing in the prior, including copying. This proves the comparison.

Thus the mixture dominates on every history and improves strictly on a positive-mass history. The [exact tests](check.py) are independent of this analytical proof.

## A further restriction on a weak third voter

Write $x,y,h,b,c,d,a$ for the abilities in order, with $k=6$ in a canonical optimum. Extend $K(v,t)=v$ for $v\ge t$. If $h<a$ and $U=K(x/2,y)\ge a$, then necessarily
$$
 d>\max\{2a,K(b/2,c)\}.
$$
In particular, when $a\ge 1/2$ a weaker third voter requires $U<a$.

By the theorem $b,c,d>a$. If the first two agree, both $h$ and $a$ copy at the third position. Swapping them preserves value on this history, because $a$ copied at every original live seventh position. On disagreement the magnitude is less than $h$ by informativeness. After this 1–1 split, observing $t,b,c,d$ with $t=h$ or $a$ can suppress only $d$, and only when $t,b,c$ agree. The magnitude then is at least $K(b/2,c)$ by monotonicity of confirmations. Thus if $d\le K(b/2,c)$, there is no suppression cost in either order. By [unstopped monotonicity](../opening/README.md), raising $h$ to $a$ improves strictly there. The new seventh gain is nonnegative. This proves $d>K(b/2,c)$.

Suppose $d\le2a$. On **any** 2–2 history the fifth vote produces a 3–2 tally favoring the posterior favorite. If $d$ could dissent, the resulting 3–3 magnitude would be below $d/2\le a$, contrary to copying by $a$. Hence $d$ copies after either possible fifth vote. To reach a tie, let $h$ confirm on the initial split, then let $b$ dissent, possible since $b>h$. This leaves magnitude $0<v<b/2$. If $c$ copies then $d\le v<b/2$. Otherwise let $c$ dissent to obtain $d\le K(-v,c)<c/2$. In either case
$$
 d<\max(b,c)/2\le K(b/2,c),
$$
already excluded. This proves the restriction including both equality thresholds.

## A regime forcing all six strongest voters

Write the order as $x,y,z,b,c,d,a$ and let $U$ denote the magnitude on the unanimous initial triple. Suppose a canonical optimum has $k=6$ but omits a voter stronger than some informative voter. Then either $d>c/2$ or **all** the following conditions hold:
$$
 U<b,\qquad s=K(-U,b)<c,\qquad d>K(-s,c),\qquad d>2a.
$$
In particular $d\le\min(c/2,2a)$ forces precisely the six strongest voters into the informative block.

Suppose $d\le c/2$. Choose $h<a$ among $x,y,z$, possible by the fourth-position theorem. If $U<b$, the magnitude $s$ is minimal among all histories after four votes. Thus $s<c$ by informativeness of $c$.

**Suppression test.** Assume either $U\ge b$ or $U<b$ with $d\le K(-s,c)$. Increase $h$ to $a$. This weakly increases $U$ and weakly decreases $s$ while dissent remains possible. For either choice of the varying ability, the only potentially costly stop before the sixth vote is a unanimous first four. Indeed, on a 3–1 tally only a fifth vote for the leader suppresses $d$. If the posterior favors the leader, this leaves magnitude at least $c/2$. Otherwise the history must be unanimity followed by a fourth dissent, and the fifth vote for the leader leaves magnitude at least $K(-s,c)$. In both cases $d$ adds nothing.

The [insertion proof](../five/README.md) now applies with the following explicit changes. Let $D$ be the unstopped expected half absolute bias from the other five informative voters. Playing them first attains at least $D$, since only $d$ might be suppressed and then the preceding unanimous confirmations give magnitude at least $c/2$. Write $V(t)$ for the stopped value through six, with $h$ replaced by $t=h,a$. As before
$$
 V(t)-D=F(t)-G(t),\qquad
 G(t)=W(t)H(R(t)),\qquad H(r)=(T_c T_d f_0)(r)-r/2,
$$
where $W,R$ are the probability and magnitude at four unanimous votes. The unstopped insertion gain $F(t)$ has $F(t)/t$ nondecreasing, and $F(h)>0$. The nonnegative function $H$ is convex and vanishes at $1$, hence is nonincreasing. Thus $G(t)/t=(WR/t)H(R)/R$ is nonincreasing, strictly decreasing if initially positive. Indeed $WR/t$ strictly decreases for insertion after position one, while insertion at position one strictly increases $R$, exactly as in the insertion proof. Optimality implies $V(h)\ge D$ since $a$ copies. Consequently $V(a)>V(h)$ even at equality, a contradiction.

**Excluding $d\le2a$.** We are left with $U<b$, $s<c$, $d>K(-s,c)$. If $d\le2a$, the preceding third-position proof shows $d$ copies on every descendant of a 2–2 tie. Thus informativeness of $d$ requires a 3–1 tally followed by a vote for the trailer. Since $d\le c/2$, this fifth vote must be a dissent. Write $W_0<c$ for the fourth-vote bias toward the leader there.

There exists a 2–2 history with magnitude $L\le W_0$. Indeed let the first two split and the third confirm the posterior favorite, producing a 2–1 tally with aligned magnitude $V$. A fourth dissent gives $L=K(-V,b)<b/2$. If the fourth vote producing $W_0$ confirmed, then $W_0\ge b/2$. Otherwise it dissented into the lead from an adverse 2–1 history, whose magnitude is at most $V$ by the initial triple comparison above. Again $L\le W_0$.

Consequently $s\le L<c$. At this tie a fifth dissent is possible and $d$ must copy after it. Thus $d\le K(-L,c)\le K(-s,c)$, contradicting the suppression test.
