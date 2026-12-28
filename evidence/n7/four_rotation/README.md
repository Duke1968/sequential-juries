# Four possible optimal orders for four observations

Use the [unstopped observation value](../opening/README.md) $B$, measured as probability of choosing correctly from the four votes minus $1/2$. Abilities are physical. Let $b$ be the strongest of the **first three**. The fourth voter may be stronger. Write
$$
 A=(x,b,h,z),\qquad 0<x,h<b<1,\quad 0<z<1,\qquad
 U=K(x/2,b),\quad u=K(-x/2,b),\quad K(v,b)=\frac{b+v}{2+v(b-v)}.
$$

**Rotation theorem.** If $h,z\le U$, put $H=\max(h,z)$, $Z=\min(h,z)$. Otherwise put $H=h$, $Z=z$. Then
$$
 B(\min(x,H),\max(x,H),b,Z)>B(A).
$$
**Four-observation consequence.** By the [opening-pair comparison](../opening/four.md), every maximizing order starts with an increasing pair. The theorem forces the third voter to exceed both, since otherwise the second would be the strongest of the first three. Therefore among any four distinct abilities the only possible maximizing orders put an increasing triple first. For the four strongest voters in the seven-voter model these are precisely
$$
 3456,\qquad3465,\qquad3564,\qquad4563
$$
in zero-based ranks. Each [optimal representative with four informative positions](../opening/README.md) must start with such a tuple and has a decreasing copying suffix $210$. This argument does not constrain optimal representatives with more than four informative positions.

**Moment consequence.** For any three distinct abilities in $(0,1)$, observing the three votes in increasing order uniquely maximizes the expected squared posterior bias $\mathbb E J^2$ among all six orders. Append any fourth ability $z$ larger than all three. The benchmark is then $z/4+\mathbb E J^2/(4z)$, since $J<z$ on every history. Both the opening-pair comparison and the rotation keep $z$ last in this application, so they imply the assertion for the fixed fourth voter.

## 1. Transfer through the unanimous posterior

We use the following rotation results from the five-voter hand proof. We invoke those results only for $z\le C<b$ with $C$ defined below. Arguments there are normalized by dividing each ability by $b$ and setting $t=b^2$.

* For $h\le U$ and any $0<w<\min(h,z)$, [K](../../abbreviated/low/README.md) strictly improves $(x,b,h,z,w)$ by putting $\max(h,z)$ beside $x$ in increasing order, $b$ third and $\min(h,z),w$ last. At $h=z$ use the first case of K with equal ratios, where its positive slack persists.
* For $h>U$ and any such $w$, moving $h$ into the increasing opening pair with $x$ and placing $b$ third strictly improves $(x,b,h,z,w)$. For $x\le h$ this is [AJ](../../abbreviated/rotation/assembly.md). For $x>h$ use [AC](../../abbreviated/active/split.md) through $z=K(u,h)$, and [AH](../../abbreviated/active/unrestricted.md) above it followed by AJ. In that case $K(h/2,b)<U<h<x$.

Let $C$ be the largest posterior magnitude after $(x,b,h)$. It occurs at unanimity. Indeed the first two magnitudes are $U>u$. For an incoming magnitude $v$, the largest possible next magnitude is $K(v,h)$ if $v<h$ and $v$ otherwise, increasing in $v$. Thus $C=U$ for $h\le U$ and $C=K(U,h)$ otherwise.

For $z\le C$ the original five-voter value equals $B(A)$ for every sufficiently small positive $w$. To see this, a unanimous first three already fix the majority but the fourth voter would copy anyway. On histories still live after four votes the fifth voter copies if $w$ is sufficiently small. Every positive-mass history after a vote has strictly positive posterior magnitude, and there are only finitely many histories in the two orders. Choose $w$ below all those magnitudes after four votes in both orders, also below $x,h,z$. The improved five-voter value is at most its four-observation benchmark, since any suppressed fourth observation contributes a nonnegative gain. The strict five-voter comparison therefore gives the claimed strict rotation.

## 2. Extending the comparison when $h>U$

Here the proposed change to the first three voters is independent of $z$. At $z=C$ it has been proved in Section 1. For any fixed first three voters with random posterior magnitude $J$, the corresponding four-observation value satisfies
$$
 4z B=z^2+\mathbb E J^2-\mathbb E(J-z)_+^2 .
$$
In the original order the subtracted term vanishes for $z\ge C$. Hence $4z$ times the new minus old difference is nondecreasing there, proving this case. This extension permits $z\ge b$ and uses no ordering of the largest magnitudes in the two orders.

## 3. Copying followed by an informative fourth vote, $h\le U<z$

Let $G(v)=T_b T_z f_0(v)$ be the value of observing $b,z$ starting from signed bias $v$, where $f_0(v)=|v|/2$. Subtract the common benchmark $G(x/2)$ from both orders. We claim the new gain exceeds the old.

**Old gain.** After $x,b$ the agreement magnitude $U$ forces $h$ to copy. Disagreement has probability
$$
 Q=\frac{(1-p)[2-tp(1+p)]}{4},\qquad p=\frac{x}{2b},\quad t=b^2 .
$$
On disagreement the prior is $u$. If $h>u$, every magnitude after $h$ is below $z$, so the gain equals $Q/(4z)$ times the increase in second moment. By direct substitution that increase is
$$
 \frac{(h^2-u^2)(1-u^2)^2}{(2-u^2)^2-h^2u^2}\le \frac{h^2-u^2}4
$$
since the denominator minus $4(1-u^2)^2$ is $u^2(4-3u^2-h^2)\ge0$. If $h\le u$ the gain is zero. Thus the old gain is at most $h^2D/(64z)$, where
$$
 D=4Q(1-u^2/h^2)_+\le \frac{8p(1-p)}{(1+p)^2}\le1.
$$
Indeed $u/h\ge u/U\ge(1-p)/(1+p)$, $Q<(1-p)/2$, and the final slack has numerator $(1-3p)^2$. In particular $D<1$ and $D<4x/b$.

**New gain.** The sorted pair $a=\min(x,h)$, $y=\max(x,h)$ has mean posterior magnitude $y/2+a^2/(8y)$. By convexity and the [two-vote slope bound](../opening/four.md) with $H(x/2)=z$, the new gain is at least
$$
 G'(x/2)\left[\frac y2+\frac{a^2}{8y}-\frac x2\right]
 \ge\frac{h^2}{64z}
 \begin{cases}
 1,&h\le x,\\
 X(2-X)^2,&X=x/h<1.
 \end{cases}
$$
The first case suffices by $D<1$. For $2/5\le X<1$, $X(2-X)^2\ge1$ by factoring the difference. Otherwise $h\le U\le b/2+x/4$ gives $h\le5b/9$, whence $X(2-X)^2\ge(8/5)^2x/h>4x/b>D$. This proves strict improvement in all cases.

## Checks and scope

[verify.py](verify.py) uses rational arithmetic to test all 5,720 orders with the second voter strongest among the first three from four distinct points in $\{1/14,\ldots,13/14\}$ and 440 cases involving the thresholds or their neighboring regimes. These checks are separate from the proof. Section 1 depends on the analytic five-voter rotation lemmas, not their numerical tests. Sections 2 and 3 are direct comparisons for the four-observation problem.

[Small-tail theorem](tails.md) gives seven-voter realizations of all four prefixes.
